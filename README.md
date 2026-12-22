# Lekt — 100% Offline PDF/UA-1, PDF/UA-2 & WCAG 2.2 Accessibility Checker & Visual Remediator

[![Website](https://img.shields.io/badge/Website-lektpdf.com-059669)](https://lektpdf.com/)
[![Latest Release](https://img.shields.io/badge/Release-v2.0.0-102a4c)](https://github.com/JackieJLZW/lekt/releases/latest)
[![Platforms](https://img.shields.io/badge/Platforms-macOS%20Apple%20Silicon%20%26%20Intel%20%7C%20Windows%20x64-1d4ed8)](https://lektpdf.com/#download)
[![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-v1.9.10%20Live-0078d4)](https://lektpdf.com/download/windows-store)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24771827.svg)](https://doi.org/10.5281/zenodo.24771827)
[![DOI Screen-Reader Study](https://zenodo.org/badge/DOI/10.5281/zenodo.25226406.svg)](https://doi.org/10.5281/zenodo.25226406)
[![Offline](https://img.shields.io/badge/Processing-100%25%20Offline%20%7C%200%20Telemetry-065f46)](https://lektpdf.com/privacy)

**Lekt** is a native **macOS (Apple Silicon, pure `arm64`)** and **Windows x64** desktop workstation for checking and remediating **ISO 14289-1 (PDF/UA-1)**, **ISO 14289-2 (PDF/UA-2)**, and **WCAG 2.2** PDF accessibility—powered locally by **veraPDF 1.30.4**, **Apache PDFBox 3.0.8**, **BSD-3 PDFium**, **Native Vector Auto-Tagging (0 OCR)**, and native OS offline OCR (**Apple Vision** / **Windows WinRT OCR**).

> **Note:** This is the official public documentation, release notes, checksum verification, and issue-tracking repository for Lekt by **Hangzhou Jianlan Zhiwei Technology Co., Ltd.** Report bugs, PDF/UA edge cases, or feature requests in [Issues](https://github.com/JackieJLZW/lekt/issues).

---

## Why Lekt?

- **Free Watermarked Proof PDF Export (Verify 0 Errors in PAC 2024 Before Paying):** Never take any vendor's self-reported `"0 Errors"` badge on faith. Run Lekt's full offline remediation on your own PDF and export a real remediated Proof PDF (`Cmd/Ctrl+Shift+P`) whose verification curves are strictly wrapped inside ISO 14289 `/Artifact`—then drop it directly into **PAC 2024**, **Adobe Acrobat Full Check**, **veraPDF**, or **NVDA/JAWS** to confirm `0` errors yourself before purchasing.
- **Native PAC Alternative for Mac (Zero Windows VMs):** Run authoritative Matterhorn / veraPDF 1.30.4 validation, Clause `7.1-3` untagged red-box canvas highlights, and PAC-style linear **Screen Reader Preview** natively on macOS 13+ Apple Silicon (M1–M4, pure `arm64`, zero Rosetta 2) as well as Windows 10/11 x64.
- **Native Vector Auto-Tag (Zero OCR Typos):** Untagged digital Word, PowerPoint, LaTeX, or InDesign PDF? Lekt wraps existing vector glyphs, lists (`<L>`/`<LI>`), headings (`<H1>`–`<H3>`), `<Link>`, and `<Form>` widgets directly in-stream (automatically silencing running headers/footers as `/Artifact`) with zero raster OCR typos and 0px visual diff.
- **100% Offline & Air-Gapped Safe:** Zero PDF files, extracted text, images, or usage telemetry ever leave your device. Built for **FERPA**, **HIPAA**, **ADA Title II**, **EU EAA**, legal, and municipal workflows.
- **0px Visual Diff + Damaged XRef Recovery:** Every remediation enforces a 150 DPI 0-pixel visual diff gate, and files with broken Acrobat hybrid XRef tables or trailing bytes after `%%EOF` open cleanly in Parser Recovery Mode for 1-click XRef normalization.
- **Guided 3-Step Studio, Interactive Draw Zones, Table Stitcher, Structure Transplant & Academic MathML 3.0 (`v2.0.0`):** Streamlined Guided 3-Step Workspace (Auto-Fix → Review → Export & Prove), direct canvas Draw Table/Figure/Formula tools, live Before/After Screen-Reader Audition, Multi-Page Table Stitcher with Fail-Closed distinct-`<TH>` protection, Re-Export Structure Transplant for revised InDesign/Word PDFs, ISO 32000-1 §9.10.2 Font Health & Unicode Guard, Cross-Reader Quirk Linter (`FM-02`/`FM-05` Acrobat `/BBox` clamp), Brand-Safe OKLCH Contrast Calibration, Academic `.tex`/`.typ`/`.qmd` Presentation MathML 3.0 Injector (verified on real macOS VoiceOver & Windows Edge + NVDA), Editorial Alt-Text CSV Round-Trip, Department 5-Bucket Batch Triage, and Zero-Op Auto-Fix dirty-state guard (`97/97` engine tests, `435/435` official veraPDF corpus, `550`-PDF stress suite at `0px` visual diff).
- **Intel Mac (`x64`) Support & Branded Clean Delivery Reports (`v1.9.8`–`v1.9.10`):** Standalone Apple Developer ID Notarized Intel Mac (`x64`) installer alongside pure Apple Silicon (`arm64`), Editable Branded Clean Delivery Client Report Studio (custom logo, editable QC Review wording, 0-error PDF/UA-1 & WCAG 2.2 report output), 1,000+ page InDesign sparse `ParentTree` compaction, and live Batch Queue sync.
- **Batch Folder macOS Bundle & TCC Scanner Hardening (`v1.9.7`):** Skips macOS package bundles (`.photoslibrary`, `.musiclibrary`, `.app`, etc.), hidden system folders, symlinks, and `~/Library` before traversing directories—eliminating unintended Photo Library prompts while preserving normal document folders (`74/74` engine tests + `36/36` Rust tests passing).
- **100% Offline Formula & Math PDF/UA Remediation (`v1.9.6`):** Tier 1 offline LaTeX-to-Presentation MathML `/AF` + natural English/German spoken `/Alt` compiler (verified in macOS Apple Preview as native structured `AXMathEquation` trees at `0` veraPDF PDF/UA-1 errors; Adobe Acrobat/JAWS/NVDA-in-Acrobat read `<Formula /Alt>` while Chromium/Edge's built-in viewer currently falls back to underlying glyphs), Tier 2 drag-box **Tag Formula on Page** directly on the PDF canvas, TeX math font Unicode repair, clickable `https://lektpdf.com/errors/...` links in exported HTML compliance reports, and silent `/Artifact` `LEKTPDF.COM` attribution on watermarked Proof samples.
- **Real-Device VoiceOver & NVDA Verified Export Fixes (`v1.9.5`):** Verified on real macOS Preview + VoiceOver and Windows Edge + NVDA across 7 PDFs (21 pages, `0` veraPDF PDF/UA-1 errors, `0px` diff)—fixes multi-level table header announcements directly in Standard export for both readers, upgrades Native Vector Auto-Tag for hanging-indent & nested list navigation without breaking on wrapped lines, inserts font-calibrated navigable inter-word spacing without shifting glyph positions, and restores inline `<Link>` annotation attribution inside parent paragraphs (`63/63` engine tests passing).
- **Exact Duplicate Figure Grouping & Fast Live-Progress Preflight (`v1.9.4`):** Fail-closed cryptographic graphics-state fingerprinting groups repeated slide logos, headers, and vector badges so you set `/Alt` or mark `/Artifact` once per unique visual asset (with per-page overrides), paired with single-load batch PDFium cropping, bounded preflight OCR, live percentage progress, merged inline `<Span>` Screen Reader Preview, uncluttered hover-revealed Zone pills, overflow-safe split panes, and single-flight native OS dialog protection.
- **Zero-Contradiction Badges & 4,987-PDF Real-World Fuzz Hardening (`v1.9.2`–`v1.9.3`):** Separates red machine-checkable PDF/UA errors from amber human-review advisories across all rails and panels, eliminates false header warnings on single-axis merged tables, and adds deterministic `0px`-diff auto-fixes across 4,987 real-world PDF/UA-1 and PDF/UA-2 files (`/CIDToGIDMap`, `/EmbeddedFiles /Desc`, general `<Annot>` OBJR & `/Contents`, PDF/UA-2 single `<Document>` root, `<Note>`→`<FENote>`, `<H>`→`<H1..H6>`, Optional Content, and Widget Artifact unlinking).
- **Hybrid & Selective Offline OS OCR (2-Column & BCP-47 / CJK Hardened in `v1.9.1`):** Auto-tag scanned/image-only pages using Apple Vision (macOS `zh-Hans`/`zh-Hant`) or Windows WinRT OCR with automatic 2-column academic layout detection, bare `zh` / underscore (`zh_CN`, `en_US`) / legacy (`zh-CHS`, `zh-CHT`) `/Lang` resolution, and clean Windows CJK spacing compaction—preserving vector tables and forms on digital pages.
- **Reader-Targeted Screen-Reader Exports & Multi-Level Table Headers (`v1.9.0`):** Export clean or Proof PDFs tuned for **Standard**, **Mac Preview / VoiceOver** (`_VoiceOver`), or **Windows Edge / NVDA** (`_NVDA_Edge`) with logical RTL speech fidelity, optional marked-line paragraph splitting, and guided multi-level table header linking — all verified at `0px` visual diff.
- **Visual Remediation & Keyboard-Supported Desktop UI:** Deep nested reading order (`Part › Sect › Div`) with drag-and-drop or keyboard (`Alt+↑/↓`) reorder, multi-select batch semantic re-tagging (`P` ↔ `H1`–`H6`), lossless `<L>` list & cross-page `<P>` merge, `<Div>` container unwrap, named unlimited Undo/Redo, 1-click `7.1-3` Untagged → `/Artifact`, Table `<TH>`/`<TD>` + `Scope` + `RowSpan`/`ColSpan` + `/Headers` ID grid inspector, Unwrap layout tables, Form `<Form>`/`/TU` editor, Batch Figure Alt-Text drawer, and 500-PDF Folder Batch Auditor (row selection, By-Clause filtering, Keep-Original-Name separate-folder exports, and CSV/JSON/HTML compliance reports). Keyboard support covers core workflows; some PDF canvas actions are pointer-oriented (see the [VPAT 2.5 ACR](./docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf) for details).

---

## Official Downloads (`v2.0.0` Direct Live · Microsoft Store `v1.9.10` Live / Updating to `v2.0.0`)

> **Recommended Install Channels:** **Windows 10/11 users** should install **`v1.9.10` from the Microsoft Store** ([XP8BTZ1QSKF5HH](https://lektpdf.com/download/windows-store)) by default for **zero SmartScreen warnings** and IT-friendly certified Win32 deployment (`v2.0.0` submitted via Partner Center certification; Certum OV signed direct `v2.0.0` `.exe` installer remains available below for immediate `v2.0.0` features or air-gapped PCs). **macOS users (Apple Silicon & Intel)** should download Apple Developer ID Notarized **Direct `v2.0.0`** below (Mac App Store `6839490671`, `v1.9.7`, is awaiting initial Apple review).

| Platform | Installer / Channel | Signing & Integrity Verification | Download |
| --- | --- | --- | --- |
| **Windows 10/11 (Recommended)** | **Microsoft Store** `XP8BTZ1QSKF5HH` (`v1.9.10` Live · `v2.0.0` submitted) | Official Microsoft Store Certified Win32 · Zero SmartScreen | [Get from Microsoft Store](https://lektpdf.com/download/windows-store) |
| **macOS 13+ (Apple Silicon M1–M4 · Recommended)** | `Lekt_2.0.0_aarch64.dmg` (61 MB) | Pure `arm64` · Apple Developer ID Notarized + Stapled | [Download macOS DMG (arm64)](https://lektpdf.com/download/macos) |
| **macOS 13+ (Intel Mac `x64`)** | `Lekt_2.0.0_x64.dmg` (63 MB) | Pure `x86_64` · Apple Developer ID Notarized + Stapled | [Download macOS DMG (Intel x64)](https://lektpdf.com/download/macos-intel) |
| **Windows 10/11 x64 (Direct EXE)** | `Lekt_2.0.0_x64-setup.exe` (57 MB) | Certum OV Authenticode + RFC 3161 · Latest `v2.0.0` | [Download Windows EXE](https://lektpdf.com/download/windows) |
| **Third-Party Proof Pack** | `Lekt_PAC_Acrobat_Verification_Pack.zip` | Real Before/After PDFs verified in PAC 2024, Acrobat & veraPDF | [Download Proof Pack](https://lektpdf.com/proof/Lekt_PAC_Acrobat_Verification_Pack.zip) |
| **Checksums** | `SHA256SUMS.txt` | Published SHA-256 hashes for all v2.0.0 artifacts | [View SHA256SUMS.txt](https://lektpdf.com/download/SHA256SUMS.txt) |
| **Homebrew Cask (macOS)** | `jackiejlzw/lekt/lekt` | Official tap (`brew install --cask jackiejlzw/lekt/lekt`) | [View Homebrew Tap](https://github.com/JackieJLZW/homebrew-lekt) |

<p>
  <a href="https://lektpdf.com/download/windows-store">
    <img src="https://lektpdf.com/ms-store-badge-en-us-dark.svg" alt="Download Lekt from Microsoft Store" height="44" />
  </a>
</p>

### Verify Download Checksums (`v2.0.0`)

```text
d9148a6d20c8e8f3598dab8c1475a571c462ee5fc34c9664e5ea4292e2065132  Lekt_2.0.0_aarch64.dmg
07ec5831656d2ded7dc677c91e4a8ee561d5ff64694a84a4870f0ff86461bfed  Lekt_2.0.0_aarch64.app.tar.gz
9819ef5831ee99f273a6ffe99098285ca7f50210deea597cbfd7b31378a9c962  Lekt_2.0.0_x64.dmg
00b64f6813df2e7e0a5c636c371b42d1d48ba80c1c82a3d74def99fbad3aa8ec  Lekt_2.0.0_x64.app.tar.gz
1f41ab3948e428747b4f464ccecbc28d7d1670923ac1dd8101906369d6e5493a  Lekt_2.0.0_x64-setup.exe
49e63be864e73bc7db1fcdfebf3bb7eeb3c9710125a20f23cb7c6ce82978b6fb  Lekt_2.0.0_x64_en-US.msi
```

---

## Feature & Tool Comparison

| Capability | Lekt v2.0.0 | PAC (2024/2026) | Adobe Acrobat Pro | PDFix Pro | CommonLook PDF |
| --- | --- | --- | --- | --- | --- |
| **macOS Apple Silicon Native** | Yes (pure `arm64`) | No (Windows only) | Yes | Yes | No (Windows only) |
| **Windows x64 Native** | Yes | Yes | Yes | Yes | Yes |
| **100% Offline (0 Telemetry)** | Yes | Yes | Partial (cloud sign-in) | Yes | Yes |
| **Machine-Checkable PDF/UA-1, UA-2 & WCAG 2.2** | Yes (`veraPDF 1.30.4` + XRef recovery) | Yes (Matterhorn machine rules) | Partial subset | Yes | Yes |
| **Screen Reader Preview & `7.1-3` Untagged Boxes** | Yes (Free forever) | Preview only | No linear view | Yes | Yes |
| **Native Vector Auto-Tag (0 Raster OCR)** | Yes (Personal Pro) | No | Cloud / heuristic autotag | Yes | Add-on |
| **1-Click Auto-Fix + `/Artifact` (0px Diff)** | Yes (Personal Pro) | Check only | Manual tag tree | Yes | Yes |
| **Hybrid & Selective Offline OS OCR (2-Column)** | Yes (Apple Vision / WinRT) | No | Yes | Add-on | Add-on |
| **Folder Batch (500 PDFs) + Reports** | Yes (Team & Batch) | Single file | Action Wizard | Yes | Enterprise add-on |
| **Pricing** | **Free Checker**; $89 one-time Pro / $199/yr Team (3 seats) | Free | ~$240/yr | ~$599+/yr | ~$1,199+/yr |

> **Automated vs. Human Verification Scope:** Like PAC and veraPDF, Lekt's automated validation evaluates **machine-checkable** ISO 14289-1 (PDF/UA-1), ISO 14289-2 (PDF/UA-2), and WCAG 2.2 rules. Passing automated checks with 0 errors does not replace human accessibility review—heading hierarchy semantics, table header announcements, alt-text accuracy, and multi-column reading order still require human review using Lekt's **Screen Reader Preview**, **Reading Order**, **Tables**, and **Alt-Text** panels (and assistive technology testing).

---

## Institutional Procurement & Trust Pack (PDF/UA-1 & WCAG 2.2 Verified)

- **[VPAT 2.5 Accessibility Conformance Report (ACR PDF)](./docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf)** ([Direct web copy](https://lektpdf.com/docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf)) — WCAG 2.2 + Revised Section 508 self-evaluation, validated with Lekt v1.9.4 (`veraPDF 1.30.4`) to **0 PDF/UA-1 and 0 WCAG 2.2 machine errors**.
- **[Offline Security & Data Flow Brief (PDF)](./docs/Lekt_v1.9.4_Offline_Security_Data_Flow_Brief.pdf)** ([Direct web copy](https://lektpdf.com/docs/Lekt_v1.9.4_Offline_Security_Data_Flow_Brief.pdf)) — 2-page offline architecture, data-flow & network-boundary brief documenting zero cloud uploads, local activation, updates, code-signing/VirusTotal verification, and Dodo Payments Merchant-of-Record procurement summary to support institutional IT and HECVAT scoping (assessment scope is determined by the procuring institution).

## Video Walkthroughs (YouTube 1080p + Human-Reviewed Captions)

- [30-Second Lekt Workflow Overview (Offline veraPDF Audit, 0px Fix, Table Inspector & Screen Reader Preview)](https://youtu.be/zKNSuMDv4HI)
- [Running PDF/UA & PAC Checks Natively on macOS Apple Silicon (Zero Windows VM)](https://youtu.be/9HOUe9w_dgw)
- [Fixing PAC "Path object not tagged" (ISO 14289-1 Clause 7.1-3) at 0px Visual Diff](https://youtu.be/6DJ2-6c6zlQ)
- [Fixing PAC "Font not embedded" (ISO 14289-1 Clause 7.21.4.1-1) Dead Standard-14 Stubs](https://youtu.be/jvA7kIoDxbE)

---

## Documentation, Research & Guides

- [Passing PDF/UA-1 Is Not Enough: 2026 Cross-Reader Screen-Reader Audit (VoiceOver vs. NVDA · 12-PDF Open Corpus)](https://lektpdf.com/research/2026-pdf-ua-screen-reader-audit) — [Technical Report, Telemetry & 12-PDF Open Corpus](./research/2026-screen-reader-pdf-ua-study/) · [Zenodo DOI `10.5281/zenodo.25226406`](https://doi.org/10.5281/zenodo.25226406)
- [2026 U.S. Higher-Ed & Government PDF Accessibility Study v2.0 (461 Live PDFs · 48 Jurisdictions · PDF/UA-1, UA-2 & WCAG 2.2)](https://lektpdf.com/research/2026-us-edu-gov-pdf-accessibility-study) — [Open-Source Reproducibility Kit & Datasets](./research/2026-us-edu-gov-pdf-study/) · [Zenodo DOI `10.5281/zenodo.24771827`](https://doi.org/10.5281/zenodo.24771827)
- [2026 DACH Public PDF Accessibility Study v1.0 (321 Live DE/AT/CH PDFs · 75 Institutions · 27 Regions)](https://lektpdf.com/de/research/2026-dach-pdf-barrierefreiheit-studie) — [Zenodo DOI `10.5281/zenodo.25037478`](https://doi.org/10.5281/zenodo.25037478)
- [PDF/UA, Matterhorn & WCAG 2.2 Error Code Encyclopedia (Top 25 Clauses)](https://lektpdf.com/errors/)
- [PDF/UA & ADA Title II Remediation Guides & Tool Comparisons (Word, InDesign, LaTeX, Canva, OCR, Acrobat/CommonLook)](https://lektpdf.com/guides/)
- [Lekt Deutsch — BFSG, BITV 2.0 & EU EAA Offline PDF/UA-Prüfer (DACH)](https://lektpdf.com/de/)
- [PAC Alternative for Mac (Native Apple Silicon Guide)](https://lektpdf.com/pac-alternative-for-mac)
- [How to Fix the 7 Most Common PAC & veraPDF PDF/UA Errors](https://lektpdf.com/verapdf-pac-error-fixes)
- [ADA Title II & FERPA Offline PDF Remediation Comparison](https://lektpdf.com/ada-title-ii-offline-pdf-remediation)
- [ISO 14289-1 (PDF/UA-1) Error Reference](./docs/pdf-ua-error-reference.md)
- [Changelog](./CHANGELOG.md)
- [Security & Offline Architecture](./SECURITY.md)
- [Privacy Policy](https://lektpdf.com/privacy)

---

## Support & Contact

- **Direct Developer Support (Bug reports, install issues & edge-case PDFs):** Email `support@lektpdf.com` (attach a redacted 1–2 page sample and the failing PAC/veraPDF clause if helpful) for same-day developer triage & fast signed updates, or open an issue in [GitHub Issues](https://github.com/JackieJLZW/lekt/issues).
- **Institutional / Purchase Order Quotes & Volume Seats:** `support@lektpdf.com`
- **Website & Self-Service Seat Portal:** [https://lektpdf.com/](https://lektpdf.com/)
