#!/usr/bin/env python3
"""
Asset B v2.0 — 50-State U.S. Higher-Ed & Government Public PDF Accessibility Study
===================================================================================
Polite, robots.txt-compliant multi-domain scanner running on Google Colab A100 with:
  1. Official open-source veraPDF 1.30.4 persistent daemon (`verapdf-wcag-runner.jar`)
     evaluating ALL THREE standards per PDF:
       - ISO 14289-1 (PDF/UA-1)
       - ISO 14289-2 (PDF/UA-2 + ISO 32005)
       - WCAG 2.2 Machine-Checkable (including real pixel-rendered 1.4.3-1 Color Contrast,
         1.4.4-1 Font Size, and 1.4.10-1 Figure /BBox via org.verapdf:wcag-validation)
  2. GPU-accelerated DocLayout-YOLO (DocStructBench) layout detection on untagged PDFs.
  3. Strict ethical & privacy guardrails:
       - Obeys robots.txt per host, serial >=3.5s delay per domain, custom contact User-Agent
       - Strict PII / auth / portal / archive deny-list; skips any WAF/CAPTCHA challenge
       - Deletes every downloaded PDF immediately after local analysis (zero redistribution)
       - Separates sanitized public aggregate JSON/CSV from private raw_audit_checkpoint_v2.jsonl
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import queue
import re
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

import requests

USER_AGENT = (
    "LektAccessibilityResearchBot/2.0 "
    "(+https://lektpdf.com/research/; contact: support@lektpdf.com; polite 50-state public PDF/UA & WCAG 2.2 study)"
)

DENY_PATH_RE = re.compile(
    r"(login|signin|sign-in|sso|shibboleth|/cas/|oauth|canvas|blackboard|moodle|brightspace|"
    r"ferpa|hipaa|student[-_]?record|transcript|patient|ssn|payroll|personnel|invoice|tax|"
    r"confidential|draft|/archive/|/archives/|/private/|/internal/|/intranet/|/wp-admin)",
    re.IGNORECASE,
)

CHALLENGE_MARKERS = (
    "cf-browser-verification",
    "challenge-platform",
    "g-recaptcha",
    "hcaptcha",
    "verify you are human",
    "attention required! | cloudflare",
)

SEED_PATHS = [
    "/accessibility",
    "/registrar",
    "/financial-aid",
    "/academics",
    "/policies",
    "/budget",
    "/forms",
    "/admissions",
    "/about",
    "/",
]

PUBLIC_HUB_HINT_RE = re.compile(
    r"(accessib|registrar|form|policy|policies|budget|financ|catalog|calendar|report|handbook|manual|document|ada|title-ii|508|governance|board)",
    re.IGNORECASE,
)

# Authoritative XML-verified Tier-1 deterministic auto-fixable rule IDs (aligned with Lekt v1.8.1)
TIER1_AUTO_RULES = {
    "ISO_14289_1:5-1",
    "ISO_14289_1:5-2",
    "ISO_14289_1:5-3",
    "ISO_14289_1:5-4",
    "ISO_14289_1:5-5",
    "ISO_14289_1:6.2-1",
    "ISO_14289_1:7.1-3",
    "ISO_14289_1:7.1-5",
    "ISO_14289_1:7.1-6",
    "ISO_14289_1:7.1-7",
    "ISO_14289_1:7.1-8",
    "ISO_14289_1:7.1-9",
    "ISO_14289_1:7.1-10",
    "ISO_14289_1:7.1-11",
    "ISO_14289_1:7.2-2",
    "ISO_14289_1:7.2-21",
    "ISO_14289_1:7.2-22",
    "ISO_14289_1:7.2-34",
    "ISO_14289_1:7.4.2-1",
    "ISO_14289_1:7.9-1",
    "ISO_14289_1:7.10-1",
    "ISO_14289_1:7.18.1-3",
    "ISO_14289_1:7.18.3-1",
    "ISO_14289_1:7.18.4-1",
    "ISO_14289_1:7.18.5-1",
    "ISO_14289_1:7.18.5-2",
    "ISO_14289_1:7.21.4.2-2",
}

HREF_RE = re.compile(r'href\s*=\s*["\']([^"\'#]+)["\']', re.IGNORECASE)


def classify_category(url: str) -> str:
    u = url.lower()
    if any(k in u for k in ("catalog", "syllabus", "course", "academ", "curriculum", "registrar", "calendar")):
        return "Academic Catalogs & Calendars"
    if any(k in u for k in ("budget", "financ", "tuition", "aid", "audit", "fiscal", "annual-report")):
        return "Financial Aid & Budgets"
    if any(k in u for k in ("policy", "policies", "handbook", "bylaw", "governance", "compliance", "ada", "title")):
        return "Policies & Handbooks"
    if any(k in u for k in ("form", "application", "checklist", "petition", "request", "waiver")):
        return "Public Forms & Applications"
    return "General Public / Brochures"


# =============================================================================
# PERSISTENT OPEN-SOURCE VERAPDF WCAG 2.2 DAEMON WORKER POOL
# =============================================================================

class VeraPdfWorker:
    def __init__(self, jar_path: Path, java_bin: str = "java", xmx: str = "2g"):
        self.jar_path = jar_path
        self.java_bin = java_bin
        self.xmx = xmx
        self.proc: Optional[subprocess.Popen] = None
        self._start()

    def _start(self) -> None:
        self.close()
        env = dict(os.environ)
        env["JAVA_TOOL_OPTIONS"] = "-Xlog:os+container=off"
        self.proc = subprocess.Popen(
            [self.java_bin, f"-Xmx{self.xmx}", "-jar", str(self.jar_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            bufsize=1,
            env=env,
        )
        # Warmup ping
        resp = self._roundtrip({"ping": True}, timeout=30)
        if not resp or not resp.get("pong"):
            raise RuntimeError(f"veraPDF daemon failed ping warmup: {resp}")

    def _roundtrip(self, payload: Dict[str, Any], timeout: int = 75) -> Optional[Dict[str, Any]]:
        if self.proc is None or self.proc.poll() is not None:
            self._start()
        assert self.proc and self.proc.stdin and self.proc.stdout
        line_out = json.dumps(payload) + "\n"
        self.proc.stdin.write(line_out)
        self.proc.stdin.flush()

        result_box: List[Optional[str]] = [None]
        def _reader() -> None:
            assert self.proc and self.proc.stdout
            while True:
                ln = self.proc.stdout.readline()
                if not ln:
                    break
                ln = ln.strip()
                idx = ln.find("{")
                if idx >= 0:
                    result_box[0] = ln[idx:]
                    break

        t = threading.Thread(target=_reader, daemon=True)
        t.start()
        t.join(timeout=timeout)
        if t.is_alive() or result_box[0] is None:
            # Hung on a pathological PDF -> kill & respawn cleanly
            self._start()
            return None
        try:
            return json.loads(result_box[0])
        except Exception:
            self._start()
            return None

    def validate(self, pdf_path: Path, flavours: List[str], timeout: int = 75) -> Dict[str, Any]:
        resp = self._roundtrip({"pdf": str(pdf_path), "flavours": flavours}, timeout=timeout)
        if resp is None:
            return {
                "status": "timeout",
                **{fl: {"status": "timeout", "failed_rules": [], "failed_checks": 0} for fl in flavours},
            }
        return resp

    def close(self) -> None:
        if self.proc is not None:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=3)
            except Exception:
                try:
                    self.proc.kill()
                except Exception:
                    pass
            self.proc = None


class VeraPdfPool:
    def __init__(self, jar_path: Path, pool_size: int = 4, java_bin: str = "java", xmx: str = "2g"):
        self._q: queue.Queue[VeraPdfWorker] = queue.Queue()
        self._workers: List[VeraPdfWorker] = []
        print(f"[veraPDF Pool] Starting {pool_size} persistent WCAG 2.2 + PDF/UA-1/2 JVM workers ({jar_path.name})...")
        for i in range(pool_size):
            w = VeraPdfWorker(jar_path, java_bin=java_bin, xmx=xmx)
            self._workers.append(w)
            self._q.put(w)
        print(f"[veraPDF Pool] {pool_size}/{pool_size} workers ready!")

    def validate(self, pdf_path: Path, flavours: List[str], timeout: int = 75) -> Dict[str, Any]:
        w = self._q.get()
        try:
            return w.validate(pdf_path, flavours, timeout=timeout)
        finally:
            self._q.put(w)

    def close(self) -> None:
        for w in self._workers:
            w.close()


def _make_tagged_contrast_fixture(path: Path, rgb_cmd: str) -> None:
    stream = f"/P << /MCID 0 >> BDC BT /F1 12 Tf {rgb_cmd} 72 720 Td (Accessible Contrast Verification Test Sample) Tj ET EMC\n".encode("ascii")
    objs = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R /MarkInfo << /Marked true >> /StructTreeRoot 6 0 R /Lang (en-US) >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /StructParents 0 /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >> endobj\n",
        b"4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        f"5 0 obj << /Length {len(stream)} >> stream\n".encode("ascii") + stream + b"endstream endobj\n",
        b"6 0 obj << /Type /StructTreeRoot /K [7 0 R] /ParentTree << /Nums [0 [7 0 R]] >> >> endobj\n",
        b"7 0 obj << /Type /StructElem /S /P /P 6 0 R /Pg 3 0 R /K 0 >> endobj\n",
    ]
    buf = bytearray(b"%PDF-1.7\n")
    offs = [0]
    for o in objs:
        offs.append(len(buf))
        buf.extend(o)
    xref = len(buf)
    buf.extend(f"xref\n0 {len(offs)}\n0000000000 65535 f \n".encode("ascii"))
    for off in offs[1:]:
        buf.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    buf.extend(f"trailer << /Size {len(offs)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    path.write_bytes(bytes(buf))


def run_fail_fast_wcag_self_test(pool: VeraPdfPool, yolo: Optional["YoloLayoutInspector"] = None) -> None:
    """Adversarial self-test proving pypdf, pypdfium2, YOLO, and WCAG_2_2:1.4.3-1 all work before crawling."""
    with tempfile.TemporaryDirectory() as td:
        hi = Path(td) / "hi.pdf"
        lo = Path(td) / "lo.pdf"
        _make_tagged_contrast_fixture(hi, "0 0 0 rg")
        _make_tagged_contrast_fixture(lo, "0.85 0.85 0.85 rg")

        # 1. Verify pypdf basic inspection works cleanly!
        p_cnt, p_tag = inspect_pdf_basic(lo)
        assert p_cnt == 1 and p_tag is True, f"inspect_pdf_basic failed: pages={p_cnt}, tagged={p_tag}"

        # 2. Verify pypdfium2 + DocLayout-YOLO rendering pipeline works cleanly if enabled!
        if yolo is not None and yolo.enabled:
            y_test = yolo.inspect_pdf(lo, max_pages=1)
            assert y_test is not None and y_test["sampled_pages"] == 1, f"YOLO/pypdfium2 self-test failed: {y_test}"

        # 3. Verify positive + negative veraPDF UA-1, UA-2 & WCAG 2.2 contrast!
        r_hi = pool.validate(hi, ["ua1", "ua2", "wcag22"])
        r_lo = pool.validate(lo, ["ua1", "ua2", "wcag22"])

        for label, r in (("high_contrast", r_hi), ("low_contrast", r_lo)):
            for fl in ("ua1", "ua2", "wcag22"):
                assert r.get(fl, {}).get("status") == "ok", f"Self-test {label} {fl} failed: {r.get(fl)}"
        hi_wcag = {x["rule_id"] for x in r_hi["wcag22"]["failed_rules"]}
        lo_wcag = {x["rule_id"] for x in r_lo["wcag22"]["failed_rules"]}
        assert "WCAG_2_2:1.4.3-1" not in hi_wcag, f"Unexpected 1.4.3-1 on black text: {hi_wcag}"
        assert "WCAG_2_2:1.4.3-1" in lo_wcag, f"FAILED TO DETECT WCAG_2_2:1.4.3-1 on light gray text! Got: {lo_wcag}"
        print(
            f"[SELF-TEST PASS] pypdf + pypdfium2 + veraPDF 1.30.4 verified: UA-1={r_lo['ua1']['total_rules_checked']} rules, "
            f"UA-2={r_lo['ua2']['total_rules_checked']} rules, "
            f"WCAG 2.2={r_lo['wcag22']['total_rules_checked']} rules (1.4.3-1 contrast positive+negative PASS!)"
        )


# =============================================================================
# GPU DOCLAYOUT-YOLO INSPECTOR (SINGLE GPU LOCK)
# =============================================================================

class YoloLayoutInspector:
    def __init__(self, enabled: bool = True):
        self.enabled = False
        self.model = None
        self.lock = threading.Lock()
        if not enabled:
            return
        try:
            import torch
            from doclayout_yolo import YOLOv10
            from huggingface_hub import hf_hub_download

            model_path = hf_hub_download(
                repo_id="juliozhao/DocLayout-YOLO-DocStructBench",
                filename="doclayout_yolo_docstructbench_imgsz1024.pt",
            )
            self.device = "cuda:0" if torch.cuda.is_available() else "cpu"
            self.model = YOLOv10(model_path)
            self.enabled = True
            print(f"[DocLayout-YOLO] Ready on {self.device}")
        except Exception as exc:
            print(f"[DocLayout-YOLO] Disabled (unavailable: {exc})")

    def inspect_pdf(self, pdf_path: Path, max_pages: int = 5) -> Optional[Dict[str, Any]]:
        if not self.enabled or self.model is None:
            return None
        try:
            import pypdfium2 as pdfium  # type: ignore

            doc = pdfium.PdfDocument(str(pdf_path))
            n_pages = len(doc)
            if n_pages == 0:
                doc.close()
                return None
            step = max(1, n_pages // max_pages)
            page_indices = list(range(0, n_pages, step))[:max_pages]
            imgs = []
            try:
                for idx in page_indices:
                    imgs.append(doc[idx].render(scale=135 / 72).to_pil())
            finally:
                doc.close()

            counts: Counter = Counter()
            with self.lock:
                for img in imgs:
                    res = self.model.predict(img, imgsz=1024, conf=0.25, device=self.device, verbose=False)
                    if res and len(res) > 0:
                        names = res[0].names
                        for cls_id in res[0].boxes.cls.tolist():
                            counts[str(names[int(cls_id)]).lower()] += 1
            return {
                "sampled_pages": len(page_indices),
                "has_tables": counts.get("table", 0) > 0,
                "has_figures": (counts.get("figure", 0) + counts.get("picture", 0)) > 0,
                "has_headers_footers": (counts.get("abandon", 0) + counts.get("page-header", 0) + counts.get("page-footer", 0) + counts.get("header", 0) + counts.get("footer", 0)) > 0,
                "has_formulas": (counts.get("isolate_formula", 0) + counts.get("formula", 0)) > 0,
                "raw_counts": dict(counts),
            }
        except Exception as exc:
            print(f"  [YOLO WARN] {exc}")
            return None


# =============================================================================
# POLITE PER-DOMAIN CRAWLER
# =============================================================================

class PoliteDomainFetcher:
    def __init__(self, delay_sec: float = 3.5, timeout_sec: int = 18):
        self.delay_sec = delay_sec
        self.timeout_sec = timeout_sec
        self._last_req: Dict[str, float] = {}
        self._robots: Dict[str, Optional[RobotFileParser]] = {}
        self._locks: Dict[str, threading.Lock] = {}
        self._meta_lock = threading.Lock()
        self._tls = threading.local()

    def _session(self) -> requests.Session:
        s = getattr(self._tls, "session", None)
        if s is None:
            s = requests.Session()
            s.headers.update({"User-Agent": USER_AGENT, "Accept": "*/*"})
            self._tls.session = s
        return s

    def _host_lock(self, host: str) -> threading.Lock:
        with self._meta_lock:
            if host not in self._locks:
                self._locks[host] = threading.Lock()
            return self._locks[host]

    def _wait_polite(self, host: str) -> None:
        now = time.monotonic()
        last = self._last_req.get(host, 0.0)
        wait = self.delay_sec - (now - last)
        if wait > 0:
            time.sleep(wait)
        self._last_req[host] = time.monotonic()

    def _can_fetch(self, url: str) -> bool:
        parsed = urlparse(url)
        host = parsed.netloc.lower()
        if DENY_PATH_RE.search(parsed.path or ""):
            return False
        if host not in self._robots:
            rp = RobotFileParser()
            robots_url = f"{parsed.scheme}://{host}/robots.txt"
            try:
                self._wait_polite(host)
                resp = self._session().get(robots_url, timeout=10, allow_redirects=True)
                if resp.status_code == 200 and len(resp.text) < 512_000:
                    rp.parse(resp.text.splitlines())
                    self._robots[host] = rp
                else:
                    self._robots[host] = None
            except Exception:
                self._robots[host] = None
        rp = self._robots.get(host)
        if rp is None:
            return True
        try:
            return rp.can_fetch(USER_AGENT, url) and rp.can_fetch("*", url)
        except Exception:
            return True

    def get(self, url: str, stream: bool = False) -> Optional[requests.Response]:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            return None
        host = parsed.netloc.lower()
        with self._host_lock(host):
            if not self._can_fetch(url):
                return None
            self._wait_polite(host)
            try:
                resp = self._session().get(url, timeout=self.timeout_sec, allow_redirects=True, stream=stream)
                if resp.status_code != 200:
                    resp.close()
                    return None
                return resp
            except Exception:
                return None


def same_org_domain(url: str, root_domain: str) -> bool:
    host = urlparse(url).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return host == root_domain or host.endswith("." + root_domain)


def discover_public_pdfs(fetcher: PoliteDomainFetcher, domain: str, max_pdfs: int = 4) -> List[str]:
    pdfs: List[str] = []
    seen_pdfs: Set[str] = set()
    hub_candidates: List[str] = []
    seen_pages: Set[str] = set()

    def scan_html(page_url: str, html: str, collect_hubs: bool) -> None:
        low = html[:8000].lower()
        if any(m in low for m in CHALLENGE_MARKERS):
            return
        for raw_href in HREF_RE.findall(html):
            href = raw_href.strip()
            if not href or href.startswith(("mailto:", "tel:", "javascript:")):
                continue
            abs_url = urljoin(page_url, href).split("#")[0]
            if not same_org_domain(abs_url, domain):
                continue
            if DENY_PATH_RE.search(abs_url):
                continue
            p_low = urlparse(abs_url).path.lower()
            if p_low.endswith(".pdf"):
                if abs_url not in seen_pdfs:
                    seen_pdfs.add(abs_url)
                    pdfs.append(abs_url)
            elif collect_hubs and PUBLIC_HUB_HINT_RE.search(abs_url) and abs_url not in seen_pages:
                if not any(p_low.endswith(ext) for ext in (".jpg", ".png", ".gif", ".svg", ".css", ".js", ".zip", ".mp4", ".docx", ".xlsx")):
                    hub_candidates.append(abs_url)

    base_hosts = [f"https://www.{domain}", f"https://{domain}"]
    working_base = None
    for base in base_hosts:
        resp = fetcher.get(base + "/")
        if resp is not None:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "html" in ctype:
                working_base = f"{urlparse(resp.url).scheme}://{urlparse(resp.url).netloc}"
                seen_pages.add(resp.url)
                scan_html(resp.url, resp.text[:400_000], collect_hubs=True)
            resp.close()
            if working_base:
                break
    if not working_base:
        return []

    # Probe curated public hubs
    for sp in SEED_PATHS:
        if len(pdfs) >= max_pdfs * 2:
            break
        u = working_base + sp
        if u in seen_pages:
            continue
        seen_pages.add(u)
        resp = fetcher.get(u)
        if resp is not None:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "html" in ctype:
                scan_html(resp.url, resp.text[:400_000], collect_hubs=True)
            resp.close()

    # Follow up to 4 discovered public hub pages if still short
    for hu in hub_candidates[:4]:
        if len(pdfs) >= max_pdfs * 2:
            break
        if hu in seen_pages:
            continue
        seen_pages.add(hu)
        resp = fetcher.get(hu)
        if resp is not None:
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if "html" in ctype:
                scan_html(resp.url, resp.text[:400_000], collect_hubs=False)
            resp.close()

    # Sitemap.xml fallback if still short
    if len(pdfs) < max_pdfs:
        sm_resp = fetcher.get(working_base + "/sitemap.xml")
        if sm_resp is not None:
            try:
                for loc in re.findall(r"<loc>\s*([^<]+?)\s*</loc>", sm_resp.text[:500_000], re.I):
                    if loc.lower().endswith(".pdf") and same_org_domain(loc, domain) and not DENY_PATH_RE.search(loc):
                        if loc not in seen_pdfs:
                            seen_pdfs.add(loc)
                            pdfs.append(loc)
                            if len(pdfs) >= max_pdfs * 2:
                                break
            finally:
                sm_resp.close()

    return pdfs[: max_pdfs * 2]


def inspect_pdf_basic(pdf_path: Path) -> Tuple[int, bool]:
    from pypdf import PdfReader  # type: ignore

    reader = PdfReader(str(pdf_path), strict=False)
    if reader.is_encrypted:
        return -1, False
    pages = len(reader.pages)
    root = reader.trailer.get("/Root")
    try:
        if hasattr(root, "get_object"):
            root = root.get_object()
        has_struct = bool(root and "/StructTreeRoot" in root)
    except Exception:
        has_struct = False
    return pages, has_struct


def audit_institution(
    row: Dict[str, str],
    fetcher: PoliteDomainFetcher,
    pool: VeraPdfPool,
    yolo: YoloLayoutInspector,
    existing_urls: Set[str],
    max_pdfs: int,
    max_bytes: int,
    max_pages: int,
) -> List[Dict[str, Any]]:
    domain = row["domain"]
    candidates = discover_public_pdfs(fetcher, domain, max_pdfs=max_pdfs)
    results: List[Dict[str, Any]] = []

    for pdf_url in candidates:
        if len(results) >= max_pdfs:
            break
        if pdf_url in existing_urls:
            continue

        resp = fetcher.get(pdf_url, stream=True)
        if resp is None:
            continue

        tmp_path: Optional[Path] = None
        try:
            cl = resp.headers.get("Content-Length")
            if cl and cl.isdigit() and int(cl) > max_bytes:
                continue
            ctype = (resp.headers.get("Content-Type") or "").lower()
            if ctype and ("pdf" not in ctype and "octet-stream" not in ctype):
                continue

            h = hashlib.sha256()
            total_b = 0
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
                tmp_path = Path(tf.name)
                first_chunk = True
                for chunk in resp.iter_content(chunk_size=65536):
                    if not chunk:
                        continue
                    if first_chunk:
                        if not chunk.lstrip().startswith(b"%PDF-"):
                            total_b = -1
                            break
                        first_chunk = False
                    total_b += len(chunk)
                    if total_b > max_bytes:
                        total_b = -1
                        break
                    h.update(chunk)
                    tf.write(chunk)
            if total_b <= 100:
                continue

            pages, has_struct = inspect_pdf_basic(tmp_path)
            if pages <= 0 or pages > max_pages:
                continue

            vera = pool.validate(tmp_path, ["ua1", "ua2", "wcag22"], timeout=75)
            if vera.get("ua1", {}).get("status") != "ok":
                continue

            yolo_res = yolo.inspect_pdf(tmp_path, max_pages=5) if not has_struct else None

            rec = {
                "institution": row["institution"],
                "domain": domain,
                "state": row["state"],
                "sector": row["sector"],
                "carnegie_or_type": row["carnegie_or_type"],
                "source_url": pdf_url,
                "sha256": h.hexdigest(),
                "bytes": total_b,
                "pages": pages,
                "has_struct_tree": has_struct,
                "category": classify_category(pdf_url),
                "verapdf_ua1": vera.get("ua1"),
                "verapdf_ua2": vera.get("ua2"),
                "verapdf_wcag22": vera.get("wcag22"),
                "yolo_layout": yolo_res,
                "audited_at": datetime.now(timezone.utc).isoformat(),
            }
            results.append(rec)
        except Exception:
            continue
        finally:
            try:
                resp.close()
            except Exception:
                pass
            if tmp_path is not None and tmp_path.exists():
                try:
                    tmp_path.unlink()
                except Exception:
                    pass
    return results


# =============================================================================
# AGGREGATION & PUBLIC/PRIVATE SEPARATION
# =============================================================================

def aggregate_outputs(records: List[Dict[str, Any]], out_dir: Path) -> None:
    public_dir = out_dir / "public_data"
    private_dir = out_dir / "private_data"
    public_dir.mkdir(parents=True, exist_ok=True)
    private_dir.mkdir(parents=True, exist_ok=True)

    valid = [r for r in records if (r.get("verapdf_ua1") or {}).get("status") == "ok"]
    n_pdfs = len(valid)
    total_pages = sum(int(r.get("pages", 0) or 0) for r in valid)
    inst_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    state_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    sector_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    cat_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    ua1_pass = 0
    ua2_ok = 0
    ua2_pass = 0
    wcag_ok = 0
    wcag_pass = 0
    tagged_cnt = 0

    # Real WCAG 2.2 semantic checks (SATextChunk / SAFigure)
    tagged_wcag_ok = 0
    wcag_contrast_pdfs = 0
    wcag_contrast_checks = 0
    wcag_fontsize_pdfs = 0
    wcag_bbox_pdfs = 0

    ua1_total_checks = 0
    ua1_tier1_checks = 0
    ua1_rule_pdfs: Counter = Counter()
    ua1_rule_checks: Counter = Counter()
    wcag_rule_pdfs: Counter = Counter()
    wcag_rule_checks: Counter = Counter()
    ua2_rule_pdfs: Counter = Counter()
    ua2_rule_checks: Counter = Counter()

    yolo_audited = 0
    yolo_tables = 0
    yolo_headers = 0
    yolo_figures = 0
    yolo_formulas = 0

    for r in valid:
        inst_map[r["domain"]].append(r)
        state_map[r["state"]].append(r)
        sector_map[r["sector"]].append(r)
        cat_map[r.get("category", "General Public / Brochures")].append(r)

        has_tag = bool(r.get("has_struct_tree"))
        if has_tag:
            tagged_cnt += 1

        ua1 = r["verapdf_ua1"]
        if ua1.get("compliant"):
            ua1_pass += 1
        for fr in ua1.get("failed_rules") or []:
            rid = fr["rule_id"]
            cnt = int(fr.get("failed_checks", 0) or 0)
            ua1_total_checks += cnt
            if rid in TIER1_AUTO_RULES:
                ua1_tier1_checks += cnt
            ua1_rule_pdfs[rid] += 1
            ua1_rule_checks[rid] += cnt

        ua2 = r.get("verapdf_ua2") or {}
        if ua2.get("status") == "ok":
            ua2_ok += 1
            if ua2.get("compliant"):
                ua2_pass += 1
            for fr in ua2.get("failed_rules") or []:
                rid = fr["rule_id"]
                cnt = int(fr.get("failed_checks", 0) or 0)
                ua2_rule_pdfs[rid] += 1
                ua2_rule_checks[rid] += cnt

        wcag = r.get("verapdf_wcag22") or {}
        if wcag.get("status") == "ok":
            wcag_ok += 1
            if has_tag:
                tagged_wcag_ok += 1
            if wcag.get("compliant"):
                wcag_pass += 1
            for fr in wcag.get("failed_rules") or []:
                rid = fr["rule_id"]
                cnt = int(fr.get("failed_checks", 0) or 0)
                wcag_rule_pdfs[rid] += 1
                wcag_rule_checks[rid] += cnt
                if rid == "WCAG_2_2:1.4.3-1":
                    wcag_contrast_pdfs += 1
                    wcag_contrast_checks += cnt
                elif rid == "WCAG_2_2:1.4.4-1":
                    wcag_fontsize_pdfs += 1
                elif rid == "WCAG_2_2:1.4.10-1":
                    wcag_bbox_pdfs += 1

        yl = r.get("yolo_layout")
        if yl:
            yolo_audited += 1
            if yl.get("has_tables"):
                yolo_tables += 1
            if yl.get("has_headers_footers"):
                yolo_headers += 1
            if yl.get("has_figures"):
                yolo_figures += 1
            if yl.get("has_formulas"):
                yolo_formulas += 1

    def pct(num: int, den: int) -> float:
        return round((num / den * 100.0), 1) if den > 0 else 0.0

    # Per-state summary
    by_state = []
    for st, s_recs in sorted(state_map.items()):
        s_insts = {x["domain"] for x in s_recs}
        s_ua1_pass = sum(1 for x in s_recs if (x.get("verapdf_ua1") or {}).get("compliant"))
        s_tagged = sum(1 for x in s_recs if x.get("has_struct_tree"))
        s_tagged_wcag = sum(1 for x in s_recs if x.get("has_struct_tree") and (x.get("verapdf_wcag22") or {}).get("status") == "ok")
        s_contrast = sum(
            1 for x in s_recs
            if any(fr["rule_id"] == "WCAG_2_2:1.4.3-1" for fr in ((x.get("verapdf_wcag22") or {}).get("failed_rules") or []))
        )
        by_state.append({
            "state": st,
            "institutions": len(s_insts),
            "pdfs": len(s_recs),
            "pages": sum(int(x.get("pages", 0) or 0) for x in s_recs),
            "ua1_pass_count": s_ua1_pass,
            "ua1_fail_pct": pct(len(s_recs) - s_ua1_pass, len(s_recs)),
            "tagged_pct": pct(s_tagged, len(s_recs)),
            "wcag_contrast_fail_pdfs": s_contrast,
            "wcag_contrast_fail_pct_of_tagged": pct(s_contrast, s_tagged_wcag),
        })

    # Neutral alphabetical public institution index (ZERO PDF URLs, ZERO public shaming ranks!)
    inst_index = []
    private_triage_rows = []
    for domain, irecs in sorted(inst_map.items(), key=lambda kv: kv[1][0]["institution"].lower()):
        first = irecs[0]
        i_fails = 0
        i_tier1 = 0
        i_pass = 0
        i_tagged = 0
        i_contrast = 0
        i_rules: Counter = Counter()
        for x in irecs:
            if x.get("has_struct_tree"):
                i_tagged += 1
            u1 = x["verapdf_ua1"]
            if u1.get("compliant"):
                i_pass += 1
            for fr in u1.get("failed_rules") or []:
                c = int(fr.get("failed_checks", 0) or 0)
                i_fails += c
                if fr["rule_id"] in TIER1_AUTO_RULES:
                    i_tier1 += c
                i_rules[fr["rule_id"]] += c
            wc = x.get("verapdf_wcag22") or {}
            if any(fr["rule_id"] == "WCAG_2_2:1.4.3-1" for fr in (wc.get("failed_rules") or [])):
                i_contrast += 1

        top3 = [rid for rid, _ in i_rules.most_common(3)]
        inst_index.append({
            "institution": first["institution"],
            "domain": domain,
            "state": first["state"],
            "sector": first["sector"],
            "carnegie_or_type": first.get("carnegie_or_type", ""),
            "sample_pdfs": len(irecs),
            "total_pages": sum(int(x.get("pages", 0) or 0) for x in irecs),
            "tagged_pdfs": i_tagged,
            "ua1_compliant_pdfs": i_pass,
            "wcag_contrast_issue_pdfs": i_contrast,
            "tier1_autofix_pct": pct(i_tier1, i_fails) if i_fails > 0 else 100.0,
            "top_failure_rules": top3,
        })
        private_triage_rows.append({
            "institution": first["institution"],
            "domain": domain,
            "state": first["state"],
            "sector": first["sector"],
            "sample_pdfs": len(irecs),
            "total_failed_checks": i_fails,
            "tier1_autofix_checks": i_tier1,
            "has_untagged": i_tagged < len(irecs),
            "wcag_contrast_issue_pdfs": i_contrast,
            "top_rules": ";".join(top3),
        })

    top15_ua1 = [
        {
            "rule_id": rid,
            "failing_pdfs": ua1_rule_pdfs[rid],
            "failing_pdfs_pct": pct(ua1_rule_pdfs[rid], n_pdfs),
            "total_failed_checks": ua1_rule_checks[rid],
            "tier": "Tier-1 Auto-Fix" if rid in TIER1_AUTO_RULES else "Tier-2 Visual / Source",
        }
        for rid, _ in ua1_rule_pdfs.most_common(15)
    ]

    top10_wcag_exclusive = [
        {
            "rule_id": rid,
            "failing_pdfs": wcag_rule_pdfs[rid],
            "failing_pdfs_pct_all": pct(wcag_rule_pdfs[rid], wcag_ok),
            "failing_pdfs_pct_tagged": pct(wcag_rule_pdfs[rid], tagged_wcag_ok),
            "total_failed_checks": wcag_rule_checks[rid],
        }
        for rid, _ in wcag_rule_pdfs.most_common(15)
        if rid.startswith("WCAG_2_2:")
    ]

    top10_ua2 = [
        {
            "rule_id": rid,
            "failing_pdfs": ua2_rule_pdfs[rid],
            "failing_pdfs_pct": pct(ua2_rule_pdfs[rid], ua2_ok),
            "total_failed_checks": ua2_rule_checks[rid],
        }
        for rid, _ in ua2_rule_pdfs.most_common(10)
    ]

    sector_summary = {}
    for sec, srecs in sector_map.items():
        s_insts = {x["domain"] for x in srecs}
        s_pass = sum(1 for x in srecs if x["verapdf_ua1"].get("compliant"))
        s_tag = sum(1 for x in srecs if x.get("has_struct_tree"))
        s_tag_wcag = sum(1 for x in srecs if x.get("has_struct_tree") and (x.get("verapdf_wcag22") or {}).get("status") == "ok")
        s_con = sum(
            1 for x in srecs
            if any(fr["rule_id"] == "WCAG_2_2:1.4.3-1" for fr in ((x.get("verapdf_wcag22") or {}).get("failed_rules") or []))
        )
        sector_summary[sec] = {
            "institutions": len(s_insts),
            "pdfs": len(srecs),
            "ua1_pass_count": s_pass,
            "ua1_fail_pct": pct(len(srecs) - s_pass, len(srecs)),
            "tagged_pct": pct(s_tag, len(srecs)),
            "wcag_contrast_fail_pdfs": s_con,
            "wcag_contrast_fail_pct_of_tagged": pct(s_con, s_tag_wcag),
        }

    category_summary = {}
    for cat, crecs in sorted(cat_map.items()):
        c_pass = sum(1 for x in crecs if x["verapdf_ua1"].get("compliant"))
        c_tag = sum(1 for x in crecs if x.get("has_struct_tree"))
        c_tag_wcag = sum(1 for x in crecs if x.get("has_struct_tree") and (x.get("verapdf_wcag22") or {}).get("status") == "ok")
        c_con = sum(
            1 for x in crecs
            if any(fr["rule_id"] == "WCAG_2_2:1.4.3-1" for fr in ((x.get("verapdf_wcag22") or {}).get("failed_rules") or []))
        )
        category_summary[cat] = {
            "pdfs": len(crecs),
            "ua1_fail_pct": pct(len(crecs) - c_pass, len(crecs)),
            "tagged_pct": pct(c_tag, len(crecs)),
            "wcag_contrast_fail_pct_of_tagged": pct(c_con, c_tag_wcag),
        }

    agg = {
        "study_version": "2.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "validator_engine": "veraPDF 1.30.4 Greenfield + org.verapdf:wcag-validation (ISO 14289-1, ISO 14289-2 & WCAG 2.2 Machine-Checkable) + DocLayout-YOLO",
        "headline": {
            "total_pdfs": n_pdfs,
            "total_pages": total_pages,
            "total_institutions": len(inst_map),
            "total_states_plus_dc": len(state_map),
            "ua1_pass_count": ua1_pass,
            "ua1_pass_pct": pct(ua1_pass, n_pdfs),
            "ua1_fail_pct": pct(n_pdfs - ua1_pass, n_pdfs),
            "ua2_evaluated_pdfs": ua2_ok,
            "ua2_pass_count": ua2_pass,
            "ua2_fail_pct": pct(ua2_ok - ua2_pass, ua2_ok),
            "wcag22_evaluated_pdfs": wcag_ok,
            "wcag22_pass_count": wcag_pass,
            "wcag22_fail_pct": pct(wcag_ok - wcag_pass, wcag_ok),
            "tagged_pdfs": tagged_cnt,
            "tagged_pct": pct(tagged_cnt, n_pdfs),
            "untagged_pdfs": n_pdfs - tagged_cnt,
            "ua1_total_failed_checks": ua1_total_checks,
            "ua1_tier1_autofix_checks": ua1_tier1_checks,
            "ua1_tier1_autofix_pct": pct(ua1_tier1_checks, ua1_total_checks),
            "wcag22_semantic_findings": {
                "tagged_pdfs_evaluated_for_contrast": tagged_wcag_ok,
                "contrast_1_4_3_fail_pdfs": wcag_contrast_pdfs,
                "contrast_1_4_3_fail_pct_of_tagged": pct(wcag_contrast_pdfs, tagged_wcag_ok),
                "contrast_1_4_3_fail_pct_of_all": pct(wcag_contrast_pdfs, wcag_ok),
                "contrast_1_4_3_total_failed_chunks": wcag_contrast_checks,
                "fontsize_1_4_4_fail_pdfs": wcag_fontsize_pdfs,
                "figure_bbox_1_4_10_fail_pdfs": wcag_bbox_pdfs,
            },
            "yolo_untagged_findings": {
                "audited_untagged_pdfs": yolo_audited,
                "tables_count": yolo_tables,
                "tables_pct": pct(yolo_tables, yolo_audited),
                "headers_footers_count": yolo_headers,
                "headers_footers_pct": pct(yolo_headers, yolo_audited),
                "figures_count": yolo_figures,
                "figures_pct": pct(yolo_figures, yolo_audited),
                "formulas_count": yolo_formulas,
                "formulas_pct": pct(yolo_formulas, yolo_audited),
            },
        },
        "by_sector": sector_summary,
        "by_category": category_summary,
        "by_state": by_state,
        "top15_ua1_failures": top15_ua1,
        "wcag22_exclusive_failures": top10_wcag_exclusive,
        "top10_ua2_failures": top10_ua2,
    }

    (public_dir / "2026-aggregate-stats.json").write_text(json.dumps(agg, indent=2), encoding="utf-8")
    (public_dir / "2026-institutions-index.json").write_text(json.dumps(inst_index, indent=2), encoding="utf-8")

    # Write CSVs (top10 backward-compatible + top15 + 50-state summary)
    for fname, subset in (("top10-failures.csv", top15_ua1[:10]), ("top15-failures.csv", top15_ua1)):
        with (public_dir / fname).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["rule_id", "failing_pdfs", "failing_pdfs_pct", "total_failed_checks", "tier"])
            w.writeheader()
            w.writerows(subset)

    with (public_dir / "state-summary-2026.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["state", "institutions", "pdfs", "pages", "ua1_pass_count", "ua1_fail_pct", "tagged_pct", "wcag_contrast_fail_pdfs", "wcag_contrast_fail_pct_of_tagged"],
        )
        w.writeheader()
        w.writerows(by_state)

    with (private_dir / "internal_outreach_triage_v2.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["institution", "domain", "state", "sector", "sample_pdfs", "total_failed_checks", "tier1_autofix_checks", "has_untagged", "wcag_contrast_issue_pdfs", "top_rules"],
        )
        w.writeheader()
        w.writerows(private_triage_rows)

    print(
        f"\n[AGGREGATED] {n_pdfs} PDFs ({total_pages} pages) across {len(inst_map)} institutions & {len(state_map)} states+DC!\n"
        f"  PDF/UA-1 fail: {agg['headline']['ua1_fail_pct']}% | PDF/UA-2 fail: {agg['headline']['ua2_fail_pct']}% | "
        f"Tagged: {agg['headline']['tagged_pct']}% | Tier-1: {agg['headline']['ua1_tier1_autofix_pct']}%\n"
        f"  REAL WCAG 2.2 Color Contrast (1.4.3-1): {wcag_contrast_pdfs}/{tagged_wcag_ok} tagged PDFs "
        f"({agg['headline']['wcag22_semantic_findings']['contrast_1_4_3_fail_pct_of_tagged']}%, {wcag_contrast_checks} failed text chunks!)\n"
        f"  WCAG 2.2 Figure /BBox (1.4.10-1): {wcag_bbox_pdfs} PDFs | Font Size (1.4.4-1): {wcag_fontsize_pdfs} PDFs"
    )


def main() -> int:
    p = argparse.ArgumentParser(description="50-State U.S. Public PDF/UA-1, PDF/UA-2 & WCAG 2.2 Study Runner")
    p.add_argument("--seeds", required=True)
    p.add_argument("--jar", required=True, help="Path to open-source verapdf-wcag-runner.jar")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--max-pdfs-per-inst", type=int, default=4)
    p.add_argument("--target-pdfs", type=int, default=900)
    p.add_argument("--max-workers", type=int, default=14)
    p.add_argument("--jvm-pool", type=int, default=4)
    p.add_argument("--delay", type=float, default=3.5)
    p.add_argument("--max-bytes", type=int, default=15_000_000)
    p.add_argument("--max-pages", type=int, default=150)
    p.add_argument("--no-yolo", action="store_true")
    args = p.parse_args()

    out_dir = Path(args.out_dir)
    private_dir = out_dir / "private_data"
    private_dir.mkdir(parents=True, exist_ok=True)
    ckpt_path = private_dir / "raw_audit_checkpoint_v2.jsonl"

    # Load existing checkpoint records (resume support)
    records: List[Dict[str, Any]] = []
    existing_urls: Set[str] = set()
    domain_counts: Counter = Counter()
    if ckpt_path.exists():
        for line in ckpt_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                records.append(rec)
                existing_urls.add(rec["source_url"])
                domain_counts[rec["domain"]] += 1
        print(f"[RESUME] Loaded {len(records)} existing records from {ckpt_path}")

    with Path(args.seeds).open("r", encoding="utf-8") as f:
        seeds = list(csv.DictReader(f))
    pending_seeds = [s for s in seeds if domain_counts[s["domain"]] == 0]
    print(f"[SEEDS] {len(seeds)} total institutions ({len(pending_seeds)} pending)")

    pool = VeraPdfPool(Path(args.jar), pool_size=args.jvm_pool)
    try:
        yolo = YoloLayoutInspector(enabled=not args.no_yolo)
        run_fail_fast_wcag_self_test(pool, yolo=yolo)
        fetcher = PoliteDomainFetcher(delay_sec=args.delay)

        ckpt_lock = threading.Lock()
        t0 = time.monotonic()
        done_insts = 0

        with ckpt_path.open("a", encoding="utf-8") as ckpt_f:
            with ThreadPoolExecutor(max_workers=args.max_workers) as ex:
                fut_map = {
                    ex.submit(
                        audit_institution,
                        row,
                        fetcher,
                        pool,
                        yolo,
                        existing_urls,
                        args.max_pdfs_per_inst,
                        args.max_bytes,
                        args.max_pages,
                    ): row
                    for row in pending_seeds
                }
                for fut in as_completed(fut_map):
                    row = fut_map[fut]
                    done_insts += 1
                    try:
                        inst_recs = fut.result()
                    except Exception as exc:
                        print(f"  [ERR] {row['domain']}: {exc}")
                        continue
                    if inst_recs:
                        with ckpt_lock:
                            for rec in inst_recs:
                                records.append(rec)
                                existing_urls.add(rec["source_url"])
                                ckpt_f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                            ckpt_f.flush()
                            states_covered = len({r["state"] for r in records})
                            insts_covered = len({r["domain"] for r in records})
                            wcag_c = sum(
                                1 for r in records
                                if any(fr["rule_id"] == "WCAG_2_2:1.4.3-1" for fr in ((r.get("verapdf_wcag22") or {}).get("failed_rules") or []))
                            )
                            print(
                                f"  [+{len(inst_recs)}] {row['state']} {row['domain']:24s} | "
                                f"Total: {len(records):4d} PDFs / {insts_covered:3d} insts / {states_covered:2d} states+DC | "
                                f"WCAG 1.4.3-1 hits={wcag_c} | ({done_insts}/{len(pending_seeds)}, {(time.monotonic()-t0)/60:.1f}m)"
                            )
                    elif done_insts % 15 == 0:
                        print(f"  [heartbeat] processed {done_insts}/{len(pending_seeds)} domains ({len(records)} PDFs so far, {(time.monotonic()-t0)/60:.1f}m)")
                    # Only stop early if we hit BOTH target_pdfs AND >=50 states+DC!
                    if len(records) >= args.target_pdfs and len({r["state"] for r in records}) >= 50:
                        print(f"[TARGET REACHED] {len(records)} PDFs across {len({r['state'] for r in records})} states+DC! Cancelling remaining queue...")
                        for f_rem in fut_map:
                            f_rem.cancel()
                        break

        aggregate_outputs(records, out_dir)
        zip_path = out_dir / "asset_b_v2_results.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for folder in ("public_data", "private_data"):
                for fp in (out_dir / folder).rglob("*"):
                    if fp.is_file():
                        zf.write(fp, arcname=f"{folder}/{fp.name}")
        print(f"[COMPLETE] Packaged {zip_path} ({zip_path.stat().st_size / 1e6:.2f} MB) in {(time.monotonic()-t0)/60:.1f}m")
    finally:
        pool.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
