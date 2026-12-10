# Lekt — 100% Offline PDF/UA-1, PDF/UA-2 & WCAG 2.2 Accessibility Checker & Visual Remediator

[![Website](https://img.shields.io/badge/Website-lektpdf.com-059669)](https://lektpdf.com/)
[![Latest Release](https://img.shields.io/badge/Release-v1.9.4-102a4c)](https://github.com/JackieJLZW/lekt/releases/latest)
[![Platforms](https://img.shields.io/badge/Platforms-macOS%20Apple%20Silicon%20%7C%20Windows%20x64-1d4ed8)](https://lektpdf.com/#download)
[![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-v1.9.4%20Live-0078d4)](https://apps.microsoft.com/store/detail/XP8BTZ1QSKF5HH)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24771827.svg)](https://doi.org/10.5281/zenodo.24771827)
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
- **Exact Duplicate Figure Grouping & Fast Live-Progress Preflight (`v1.9.4`):** Fail-closed cryptographic graphics-state fingerprinting groups repeated slide logos, headers, and vector badges so you set `/Alt` or mark `/Artifact` once per unique visual asset (with per-page overrides), paired with single-load batch PDFium cropping, bounded preflight OCR, live percentage progress, merged inline `<Span>` Screen Reader Preview, uncluttered hover-revealed Zone pills, overflow-safe split panes, and single-flight native OS dialog protection.
- **Zero-Contradiction Badges & 4,987-PDF Real-World Fuzz Hardening (`v1.9.2`–`v1.9.3`):** Separates red machine-checkable PDF/UA errors from amber human-review advisories across all rails and panels, eliminates false header warnings on single-axis merged tables, and adds deterministic `0px`-diff auto-fixes across 4,987 real-world PDF/UA-1 and PDF/UA-2 files (`/CIDToGIDMap`, `/EmbeddedFiles /Desc`, general `<Annot>` OBJR & `/Contents`, PDF/UA-2 single `<Document>` root, `<Note>`→`<FENote>`, `<H>`→`<H1..H6>`, Optional Content, and Widget Artifact unlinking).
- **Hybrid & Selective Offline OS OCR (2-Column & BCP-47 / CJK Hardened in `v1.9.1`):** Auto-tag scanned/image-only pages using Apple Vision (macOS `zh-Hans`/`zh-Hant`) or Windows WinRT OCR with automatic 2-column academic layout detection, bare `zh` / underscore (`zh_CN`, `en_US`) / legacy (`zh-CHS`, `zh-CHT`) `/Lang` resolution, and clean Windows CJK spacing compaction—preserving vector tables and forms on digital pages.
- **Reader-Targeted Screen-Reader Exports & Multi-Level Table Headers (`v1.9.0`):** Export clean or Proof PDFs tuned for **Standard**, **Mac Preview / VoiceOver** (`_VoiceOver`), or **Windows Edge / NVDA** (`_NVDA_Edge`) with logical RTL speech fidelity, optional marked-line paragraph splitting, and guided multi-level table header linking — all verified at `0px` visual diff.
- **Visual Remediation & Keyboard-Supported Desktop UI:** Deep nested reading order (`Part › Sect › Div`) with drag-and-drop or keyboard (`Alt+↑/↓`) reorder, multi-select batch semantic re-tagging (`P` ↔ `H1`–`H6`), lossless `<L>` list & cross-page `<P>` merge, `<Div>` container unwrap, named unlimited Undo/Redo, 1-click `7.1-3` Untagged → `/Artifact`, Table `<TH>`/`<TD>` + `Scope` + `RowSpan`/`ColSpan` + `/Headers` ID grid inspector, Unwrap layout tables, Form `<Form>`/`/TU` editor, Batch Figure Alt-Text drawer, and 500-PDF Folder Batch Auditor (row selection, By-Clause filtering, Keep-Original-Name separate-folder exports, and CSV/JSON/HTML compliance reports). Keyboard support covers core workflows; some PDF canvas actions are pointer-oriented (see the [VPAT 2.5 ACR](./docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf) for details).

---

## Direct Signed Downloads (`v1.9.4` — Latest · Recommended)

> **Direct Website vs. App Stores:** Both **Direct Website `v1.9.4`** from [lektpdf.com](https://lektpdf.com/#download) (Apple Developer ID Notarized for macOS and Certum OV Signed for Windows with built-in auto-updates) and **Microsoft Store** ([XP8BTZ1QSKF5HH](https://apps.microsoft.com/store/detail/XP8BTZ1QSKF5HH)) are live at **`v1.9.4`** with the exact same certified engine. **Mac App Store** (`6839490671`, `v1.7.1`) is awaiting initial Apple review—macOS users should download Direct `v1.9.4` below.

| Platform | Installer | Signing & VirusTotal Verification | Direct Download |
| --- | --- | --- | --- |
| **macOS 13+ (Apple Silicon M1–M4)** | `Lekt_1.9.4_aarch64.dmg` (81.1 MB) | Pure `arm64` · Apple Developer ID Notarized · [VirusTotal: 0/55 Clean](https://www.virustotal.com/gui/file/c0a2c9bd0da8c612e6ede85336f88ce20ae789be6f840ce68e1e69a89f3cc8cf) | [Download macOS DMG](https://lektpdf.com/download/macos) |
| **Windows 10/11 x64 (Standard)** | `Lekt_1.9.4_x64-setup.exe` (56.4 MB) | Certum OV Authenticode + RFC 3161 · [VirusTotal: 0/57 Clean](https://www.virustotal.com/gui/file/5e3cb734ee06b3356713568e17fad1063cf98de58da6764aea70636241edabc4) | [Download Windows EXE](https://lektpdf.com/download/windows) |
| **Windows 10/11 x64 (Enterprise MSI)** | `Lekt_1.9.4_x64_en-US.msi` (61.3 MB) | Certum OV Authenticode + RFC 3161 · [VirusTotal: 0/52 Clean](https://www.virustotal.com/gui/file/658656c735b41b2282ab3ba2ebc79e7256a45bc04b4c176dad4800bbe8e694fd) | [Download Windows MSI](https://lektpdf.com/download/windows-msi) |
| **Third-Party Proof Pack** | `Lekt_PAC_Acrobat_Verification_Pack.zip` | Real Before/After PDFs verified in PAC 2024, Acrobat & veraPDF | [Download Proof Pack](https://lektpdf.com/proof/Lekt_PAC_Acrobat_Verification_Pack.zip) |
| **Microsoft Store (Windows 10/11)** | `XP8BTZ1QSKF5HH` (**`v1.9.4` live**) | Official Microsoft Store Certified Win32 MSI | [View in Microsoft Store](https://apps.microsoft.com/store/detail/XP8BTZ1QSKF5HH) |
| **Checksums** | `SHA256SUMS.txt` | Published SHA-256 hashes for all v1.9.4 artifacts | [View SHA256SUMS.txt](https://lektpdf.com/download/SHA256SUMS.txt) |
| **Homebrew Cask (macOS)** | `jackiejlzw/lekt/lekt` | Official tap (`brew install --cask jackiejlzw/lekt/lekt`) | [View Homebrew Tap](https://github.com/JackieJLZW/homebrew-lekt) |

<p>
  <a href="https://apps.microsoft.com/detail/xp8btz1qskf5hh?mode=direct">
    <img src="https://lektpdf.com/ms-store-badge-en-us-dark.svg" alt="Download Lekt from Microsoft Store" height="44" />
  </a>
</p>

### Verify Download Checksums (`v1.9.4`)

```text
c0a2c9bd0da8c612e6ede85336f88ce20ae789be6f840ce68e1e69a89f3cc8cf  Lekt_1.9.4_aarch64.dmg
e9ebae1eb684ab16f21ef5647d28664117f0255a4477d77e6d2f95729619235a  Lekt_1.9.4_aarch64.app.tar.gz
5e3cb734ee06b3356713568e17fad1063cf98de58da6764aea70636241edabc4  Lekt_1.9.4_x64-setup.exe
658656c735b41b2282ab3ba2ebc79e7256a45bc04b4c176dad4800bbe8e694fd  Lekt_1.9.4_x64_en-US.msi
```

---

## Feature & Tool Comparison

| Capability | Lekt v1.9.4 | PAC (2024/2026) | Adobe Acrobat Pro | PDFix Pro | CommonLook PDF |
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

- [2026 U.S. Higher-Ed & Government PDF Accessibility Study v2.0 (461 Live PDFs · 48 Jurisdictions · PDF/UA-1, UA-2 & WCAG 2.2)](https://lektpdf.com/research/2026-us-edu-gov-pdf-accessibility-study) — [Open-Source Reproducibility Kit & Datasets](./research/2026-us-edu-gov-pdf-study/) · [Zenodo DOI `10.5281/zenodo.24771827`](https://doi.org/10.5281/zenodo.24771827)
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
