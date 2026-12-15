# Passing PDF/UA-1 Is Not Enough: An Empirical Cross-Reader Audit of Machine-Valid Tagged PDFs Across macOS Preview + VoiceOver and Windows Edge / Chrome + NVDA (2026)

- **Version:** 1.0 (2026-12-15)
- **Author / Maintainer:** Jackie Ding (Lekt · Hangzhou Jianlan Zhiwei Technology Co., Ltd.)
- **License:** CC-BY-4.0 (Open Technical Report, Sanitized Telemetry & 12-PDF Reproducible Corpus)
- **Interactive Report:** https://lektpdf.com/research/2026-pdf-ua-screen-reader-audit
- **CERN Zenodo Archival DOI:** https://doi.org/10.5281/zenodo.25226406
- **Companion Large-Scale Audits:**
  - *2026 U.S. Higher-Ed & Government PDF Accessibility Study v2.0* (461 PDFs, 160 institutions, 48 jurisdictions) — DOI `https://doi.org/10.5281/zenodo.24771827`
  - *2026 DACH Public PDF Accessibility Study v1.0* (321 PDFs, 75 German/Austrian/Swiss institutions) — DOI `https://doi.org/10.5281/zenodo.25037478`

---

## Abstract

Automated PDF/UA-1 validators such as PAC and official open-source `veraPDF` are widely treated as the finish line for document accessibility remediation. To test how reliably a **0-error machine validation pass** translates into actual screen-reader usability, we conducted two real-hardware, dual-OS empirical audits (`2026-12-06` and `2026-12-10`–`12-11`) plus a cross-standard structural check (`2026-12-15`) pairing identical SHA-256 PDFs across:

1. **Official `veraPDF 1.30.4`** (`ISO 14289-1:2014` PDF/UA-1 `106` rules and `WCAG 2.2 Machine-Checkable`);
2. **macOS `27.2.1` + Apple Preview `11.0` + Apple VoiceOver `10`** (native AppleScript `content of last phrase` & cursor telemetry);
3. **Windows 11 Enterprise (`10.0.28000`) + Microsoft Edge `158.0.4370.61` & Google Chrome `158.0.8127.108` + NVDA `2026.3.2`** (`pre_speechQueued` speech-synthesis queue).

Across a purposive diagnostic batch of **7 machine-valid PDF/UA-1 documents (21 pages)**—every one passing `veraPDF 1.30.4` with **0 failed checks (`106/106` rules)**—**3 of 7 documents (`42.9%` of the purposive batch)** still failed critical screen-reader comprehension or navigation tasks prior to targeted fixes. In addition, controlled cross-reader experiments on **12 open-licensed minimal PDFs** (all passing **both** `PDF/UA-1` and `WCAG 2.2` with **0 errors**) documented stark, opposite-direction reader divergence: a valid multi-level table passed VoiceOver + Preview while causing **silent data misattribution in Edge + NVDA** (`420` read under `Revenue`, `98000` orphaned with no leaf column header) and **total table navigation loss in Chrome + NVDA** (`Not in a table cell`); and valid English+Hebrew bidirectional PDFs failed on opposite operating systems depending on glyph positioning vs. `/ReversedChars`. We synthesize **7 recurring failure modes (`FM-01`–`FM-07`)** invisible to `PDF/UA-1` checkers and release all **12 open CC-BY-4.0 minimal PDFs**, SHA-256 digests, and sanitized real-hardware speech telemetry for independent verification.

---

## 1. Motivation & Research Questions

In our companion transatlantic audits of **782 public PDFs** (461 U.S. + 321 DACH), **98.7%** of U.S. and **96.0%** of DACH documents failed automated `PDF/UA-1` validation. Yet remediation practitioners, universities, and government accessibility teams routinely ask the harder second question:

> *Once a document finally clears `PAC` or `veraPDF` with **0 errors**, can a blind listener using VoiceOver on macOS or NVDA on Windows actually read its tables, lists, headings, and text accurately?*

This study addresses three concrete empirical questions:

- **RQ1 (Cross-Reader Divergence):** Given an identical SHA-256 PDF that passes both `PDF/UA-1` and `WCAG 2.2` with `0` errors, do Apple Preview + VoiceOver, Windows Edge + NVDA, and Windows Chrome + NVDA interpret complex tables and bidirectional text consistently?
- **RQ2 (Machine-Pass Real-World Failure Modes):** Among real-world and remediated PDFs that already achieve `0` `veraPDF 1.30.4` `PDF/UA-1` errors, what concrete navigation and comprehension defects survive automated validation?
- **RQ3 (Remediation & Compatibility Boundaries):** Which defects can be resolved structurally at `0px` visual diff (150 DPI) so a single PDF works across readers, and which remain inherent viewer heuristics?

---

## 2. Methodology & Real-Hardware Instrumentation

### 2.1 Validation Baseline
Every open corpus PDF in this release (`12` files) was re-validated directly using official open-source **`veraPDF 1.30.4`** under both the `ISO 14289-1:2014` (`PDF/UA-1`, `106` rules) and `WCAG 2.2 Machine-Checkable` profiles. Every file achieved **`compliant: true` (`0` failed rules, `0` failed checks)** on both profiles.

### 2.2 Real-Hardware Assistive Technology Capture
- **macOS (`Apple Silicon`, macOS `27.2.1` `26B131`)**: Documents were focused in **Apple Preview `11.0` (`1147.1.10`)** and navigated with **Apple VoiceOver `10` (`993`)** via VoiceOver's official AppleScript dictionary (`content of last phrase` recorded separately from VoiceOver cursor location). Temporary VoiceOver and AppleScript permissions were restored to `off` after capture.
- **Windows (`AMD64`, Windows 11 Enterprise `10.0.28000`)**: Byte-identical SHA-256 PDFs were opened in **Microsoft Edge `158.0.4370.61`** (native PDF viewer) and **Google Chrome `158.0.8127.108`** with a signed portable build of **NVDA `2026.3.2`** (`reportTableHeaders = ROWS_AND_COLUMNS`, `reportCellCoordinates = true`). Telemetry captured NVDA's actual `pre_speechQueued` speech synthesis sequences triggered by standard browse-mode commands (`T`, `H`, `Shift+H`, `L`, `K`, `Ctrl+Alt+Arrows`, `NVDA+Ctrl+Alt+Arrows`).
- **Explicit Measurement Boundaries:**
  1. We recorded **actual text queued for speech synthesis and structural navigation responses**, not acoustic audio recordings or subjective native-speaker pronunciation scores.
  2. The 7-document / 21-page batch (`2026-12-10`–`12-11`) is a **purposive diagnostic sample**, NOT a random population sample; the `3/7` (`42.9%`) failure figure must not be extrapolated as a universal prevalence rate across all public PDFs.
  3. **Privacy & Copyright Hygiene:** Third-party real-world binaries (the anonymized U.S. higher-ed financial aid guide, anonymized college governance policy, and anonymized 2-page designer resume) are **not redistributed** in this archive. All personal names, contact emails, and phone numbers were stripped prior to publication.

---

## 3. Taxonomy of 7 Empirical Failure Modes Invisible to `PDF/UA-1` (`0`-Error) Checkers

| ID | Failure Mode | `veraPDF` PDF/UA-1 | macOS Preview + VoiceOver | Windows Edge + NVDA |
| :--- | :--- | :--- | :--- | :--- |
| **FM-01** | **Multi-Level Spanned Table Header Misattribution & Viewer Loss** | PASS (0 errors, 106/106 rules) | PASS on baseline (Q1 Group, Units 420; Q1 Group, Revenue 98000) | FAIL on baseline (420 misread as Revenue; 98000 orphaned at Edge of table) |
| **FM-02** | **Opposite Cross-Reader RTL / Bidirectional & /ReversedChars Divergence** | PASS (0 errors, 106/106 rules) | FAIL on positioned-glyph baseline (splits Hebrew across lines); PASS on Chromium /ReversedChars baseline | PARTIAL on positioned-glyph baseline (preserves Hebrew order); FAIL on Chromium /ReversedChars baseline (synthesizes reversed codepoints 'םלוע םולש') |
| **FM-03** | **Semantic Collapse of Real Tables & Lists into Flat <P> Paragraphs** | PASS (0 errors, 106/106 rules in original live university PDF) | FAIL (no navigable table on loan amounts $5,500/$6,500/$7,500; 'List not found' on 3 bulleted items) | FAIL (amounts and bullet items flattened into plain paragraphs; no table/list semantics) |
| **FM-04** | **Misordered Footer Heading (<H2>) & Stale Document Title Metadata** | PASS (0 errors, 106/106 rules in original live university PDF) | FAIL (page 2 announces page footer URL as Heading Level 2 BEFORE the page's section heading 'Federal Direct Loans') | FAIL (footer URL exposed as heading out of logical reading order; stale academic year in /Title) |
| **FM-05** | **Kerning-Based Word-Boundary Collapse in Screen-Reader Browse Buffers** | PASS (0 errors, 106/106 rules) | Partial resilience on same-line kerning, but vulnerable across wrapped/split spans | FAIL on early 0-error export (34 fused word pairs in NVDA browse buffer, e.g., '10xinnovation', 'comfortabledesigning', 'functionalteam', 'clienttrust') |
| **FM-06** | **Soft-Wrap List Exits & Unremediable Reader Bare-URL Link Heuristic** | PASS (0 errors, 106/106 rules) | FAIL on early export (exited list after wrapped line); PASS after fix (1 link stop at visible 'vote.gov') | FAIL on early export (missing list/heading targets); AFTER FIX: still double-stops on second bare URL ('vote.gov') via K-key even when ALL PDF link annotations & <Link> tags are stripped (controlled ablation 'noannotation') |
| **FM-07** | **PDF/UA-1 (0 Errors) Blind Spots vs. WCAG 2.2 Machine Rules & Parallel Heading Misnesting** | PASS (0 errors, 106/106 rules on both 5-page and 32-page Dutch government PDFs) | Not run on Dutch batch (structural reading-order tree inspection confirms H3/H4 parallel-clause misnesting) | Not run on Dutch batch (structural reading-order tree inspection confirms H3/H4 parallel-clause misnesting) |

---

## 4. Detailed Empirical Evidence

### 4.1 Pillar 1 — Multi-Level Spanned Table (`01-multilevel-table-baseline.pdf`)
- **Ground Truth:** Row `Sentinel-North-17` holds two values under grouped column header `Q1 Group`: `420` = **`Units`**, `98000` = **`Revenue`**.
- **Automated Validation:** `veraPDF 1.30.4` reports **`0` failed checks** on `PDF/UA-1` (`106` rules / `403` checks passed) and **`0` failed checks** on `WCAG 2.2` (`410` checks passed).
- **Real-Hardware Cross-Reader Telemetry (exact SHA-256 `688d6902ac94...`):**
  - **macOS Preview + VoiceOver (`PASS`):** Moving right across row 3 announces `Q1 Group, Units 420` and `Q1 Group, Revenue 98000`; explicit row-header queries return `Sentinel-North-17`.
  - **Windows Edge + NVDA (`FAIL — Silent Data Misattribution`):**
    - `Ctrl+Alt+Right` into `420` -> `["column 2", "420"]`
    - `Ctrl+Alt+Up` from `420` -> **`["row 2", "Revenue"]`** *(wrong column!)*
    - `NVDA+Ctrl+Alt+Up` (read column at `420`) -> **`["row 1", "Q 1 Group"], ["row 2", "Revenue"], ["row 3", "420"]`**
    - `Ctrl+Alt+Right` into `98000` -> `["column 3", "98000"]`
    - `Ctrl+Alt+Up` from `98000` -> **`["Edge of table"], ["98000"]`** *(leaf header lost!)*
  - **Windows Chrome + NVDA (`FAIL — Zero Table Navigation`):** `T` announces `["no next table"]`; all table-cell gestures announce `["Not in a table cell"]`. Even after locating `420` via text search, table navigation remains unavailable (reproduced on an independent Chromium control table without experimental `PdfTags`).
- **Verified Cross-Reader Fix (`02-multilevel-table-cross-reader-fixed.pdf`, `03-multilevel-table-windows-edge-targeted.pdf`):** Placing the group header on row 1 and full leaf column titles on row 2 while retaining visual pixels (`0px` visual diff at 150 DPI) and explicit ID associations achieved **PASS on both macOS Preview + VoiceOver** (`Units, Q1 Group` / `Revenue, Q1 Group`) **and Windows Edge + NVDA** (`420 -> Units`, `98000 -> Revenue`).

### 4.2 Pillar 1 — Opposite Cross-Reader Divergence on Bilingual English + Hebrew RTL (`04`–`09`)
- **Ground Truth:** Four logical lines: `Blue lantern opens.` -> `Silver river continues.` -> `שלום עולם` -> `Final amber code 7319.`
- **Automated Validation:** Both baseline files (`04-bidi-positioned-baseline.pdf`, `07-bidi-chromium-reversedchars-baseline.pdf`) pass `veraPDF 1.30.4` with **`0` failed checks** on both `PDF/UA-1` and `WCAG 2.2`.
- **Mirror-Image Failure Across OSes:**
  - On the **positioned-glyph baseline (`04`)**, **VoiceOver + Preview failed** (splitting Hebrew characters across lines with local character-order shifts), while **Edge + NVDA preserved Hebrew word order** (`שלום עולם`).
  - On the **Chromium `/ReversedChars` baseline (`07`)**, **VoiceOver + Preview passed** (clean line and Hebrew word navigation `שלום`, `עולם`), while **Edge + NVDA failed by dispatching reversed Hebrew codepoints (`םלוע םולש`) to the speech synthesizer**.
- **Verified Fix (`05`, `06`, `08`, `09`):** Reader-targeted paragraph separation and `/ReversedChars` normalization (`0px` visual diff) restored all 4 logical items in correct reading order on both macOS Preview + VoiceOver and Windows Edge + NVDA (with NVDA Screen Layout toggled off via `NVDA+V`).

### 4.3 Pillar 2 — Purposive 7-Document / 21-Page Real-World Dual-OS Batch (`2026-12-10`–`12-11`)
All 7 documents (21 pages) passed `veraPDF 1.30.4` `PDF/UA-1` (`106/106` rules, `0` failed checks):
- **4 Documents Passed Both OSes Out of the Box:**
  1. `10-control-numbered-headings.pdf` (1p, veraPDF corpus `7.4.2-t01-pass-a`) — `H1 -> H2 -> H3` & reverse verified.
  2. `11-control-nested-list.pdf` (1p, PDF Association `L_05`) — outer `Vegetables` / `Fruits` and nested 2-item / 3-item lists verified (noting Edge browse-mode `I`-key limitation vs. `L` + arrows).
  3. `12-control-simple-scope-table.pdf` (1p, veraPDF corpus `7.5-t01-pass-a`) — row `15-003` accurately associates `Section / Type / How` with `UA 1:7.5-2 / Object / Machine`.
  4. Anonymized U.S. College Governance Policy (7p, matched by SHA-256 to Study v2.0 `10.5281/zenodo.24771827`) — heading hierarchy and `A`–`D` policy list verified on both OSes.
- **3 of 7 Documents (`42.9%`) Failed Real Screen Readers Despite `0` `PDF/UA-1` Errors:**
  5. **Multi-Level Table** (1p, `01` -> `02` above) — fixed in default export and re-verified on both OSes.
  6. **Anonymized U.S. Public Higher-Ed Financial Aid Guide** (8p, matched by SHA-256 to Study v2.0): The original live university PDF **already passed `PDF/UA-1` with 0 errors**, yet tagged 3 loan-amount rows (`$5,500`, `$6,500`, `$7,500`) and 3 `Private Loan` bullets as plain `<P>`, promoted the page-2 footer URL to `<H2>` (announced *before* `Federal Direct Loans` in macOS VoiceOver), and carried a prior academic year in `/Title`. A document-specific remediation recipe at `0px` visual diff across all 8 pages restored table row headers, 3-item list semantics, and logical reading order across both OSes.
  7. **Anonymized 2-Page Designer Resume** (2p, binary & PII strictly omitted): An early `0`-error `PDF/UA-1` export exited lists early at soft line wraps in VoiceOver, lost heading/list targets in NVDA, and **fused `34` kerning-separated word boundaries** (`functionalteam`, `developedcaseflow`, `keyto`, `clienttrust`, `10xinnovation`, `comfortabledesigning`) across 14 list items (`2,108` non-space alphanumerics). Calibrating explicit Unicode spaces inside `Tj/TJ` operands while preserving glyph x-positions resolved **34/34 word boundaries** (`32` within single semantic text marks + `2` across inline `<Link>` nodes) and verified **14/14 list items** on both OSes. Controlled ablation (`noannotation`, removing all PDF link annotations and `<Link>` tags for a visible government URL `vote.gov`) still caused Edge + NVDA to synthesize `"link", "vote dot gov"`, proving an independent viewer bare-URL auto-link heuristic that causes an extra `K`-key stop on Windows vs. macOS.

### 4.4 Pillar 3 — `PDF/UA-1` (`0` Errors) vs. `WCAG 2.2` Machine Rules & Parallel Heading Misnesting (`2026-12-15`)
Using `veraPDF 1.30.4` dual-profile validation on two public CC0 Dutch central government PDFs (*Toetsingskader Archiefwet 2026*, `normen/04-metadateren/index.pdf` 5p & full `normen/index.pdf` 32p, tracked in `RijksICTGilde/toetsingskader-archiefwet#172`):
- **PDF/UA-1 (`ua1`)**: Both documents pass **`106/106` rules (`0` failed checks)**.
- **WCAG 2.2 Machine-Checkable (`wcag22`)**: Flags **`4` failures** (5p) and **`10` failures** (32p) across `WCAG 2.2:2.4.9-1` (link missing `/Contents`), `1.3.1-2` (repeated space characters), and `1.4.10-1` (single-page `<Figure>` missing `/BBox`).
- **Heading Semantics Blind Spot**: Reading-order outline inspection confirms parallel normative clauses (`4.1` vs `4.2–4.4`) were tagged as `<H3>` vs `<H4>` (`H2 -> H3 -> H4 -> H4 -> H3 -> H4 -> H5 -> H5`)—completely invisible to automated heading-skip validators because no level was skipped.

---

## 5. Open CC-BY-4.0 Reproducible 12-PDF Corpus Inventory

Every PDF below is included in `open-corpus/` and re-verified with official **`veraPDF 1.30.4`** (`0` errors on both `PDF/UA-1` and `WCAG 2.2`):

| File (`open-corpus/`) | SHA-256 (12 hex) | Pages | `veraPDF` PDF/UA-1 | `veraPDF` WCAG 2.2 | macOS Preview + VoiceOver | Windows Edge + NVDA |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `01-multilevel-table-baseline.pdf` | `688d6902ac94` | 1 | **0 err** (106r/403c) | **0 err** (410c) | PASS (announces Q1 Group, Units 420 & Q1 Group, Revenue 98000; row header Sentinel-North-17) | FAIL (silent misattribution: 420 read under Revenue column; 98000 hits Edge of table with no column header) |
| `02-multilevel-table-cross-reader-fixed.pdf` | `c507d660fa8a` | 1 | **0 err** (106r/772c) | **0 err** (779c) | PASS (420 -> Units, Q1 Group; 98000 -> Revenue, Q1 Group; row header Sentinel-North-17) | PASS (420 -> Units, Q1 Group; 98000 -> Revenue, Q1 Group; full row & column verified) |
| `03-multilevel-table-windows-edge-targeted.pdf` | `3425dbe35b23` | 1 | **0 err** (106r/403c) | **0 err** (410c) | PASS (420 -> Units, Q1 Group; 98000 -> Revenue, Q1 Group; row header Sentinel-North-17) | PASS (420 -> Units; 98000 -> Revenue; row and column queries match) |
| `04-bidi-positioned-baseline.pdf` | `92e80c8bc6cc` | 1 | **0 err** (106r/714c) | **0 err** (734c) | FAIL (splits Hebrew letters across multiple lines with local order shift; merges English lines on line nav) | PARTIAL (preserves Hebrew order 'שלום עולם' & trailing 7319; merges English lines under screen layout) |
| `05-bidi-positioned-mac-fixed.pdf` | `2e3d733ad5f0` | 1 | **0 err** (106r/723c) | **0 err** (728c) | PASS (4 distinct reading items; Hebrew order & spacing preserved; returns cleanly to 7319) | NOT PRIMARY TARGET (use 06 for Edge) |
| `06-bidi-positioned-win-edge-fixed.pdf` | `cfda8a3a6715` | 1 | **0 err** (106r/728c) | **0 err** (749c) | NOT PRIMARY TARGET (use 05 for Preview) | PASS (4 distinct items with Screen Layout off; Hebrew order preserved; returns to 7319) |
| `07-bidi-chromium-reversedchars-baseline.pdf` | `46d591c477cd` | 1 | **0 err** (106r/876c) | **0 err** (880c) | PASS (isolates English lines; word nav yields 'שלום', 'עולם'; returns to 7319) | FAIL (dispatches reversed Hebrew codepoints 'םלוע םולש' to speech synthesizer; merges English lines) |
| `08-bidi-chromium-mac-fixed.pdf` | `9f360017dd0f` | 1 | **0 err** (106r/876c) | **0 err** (881c) | PASS (4 distinct items; word nav yields 'שלום', 'עולם'; returns to 7319) | NOT PRIMARY TARGET (use 09 for Edge) |
| `09-bidi-chromium-win-edge-fixed.pdf` | `a5e4c88d0e6e` | 1 | **0 err** (106r/871c) | **0 err** (892c) | NOT PRIMARY TARGET (use 08 for Preview) | PASS (4 distinct items with Screen Layout off; logical Hebrew order restored; returns to 7319) |
| `10-control-numbered-headings.pdf` | `bcff99242632` | 1 | **0 err** (106r/696c) | **0 err** (699c) | PASS (H1 -> H2 -> H3 forward and reverse heading navigation verified) | PASS (H / Shift+H jumps cleanly across H1, H2, H3) |
| `11-control-nested-list.pdf` | `393ee7e14f6c` | 1 | **0 err** (106r/1037c) | **0 err** (1066c) | PASS (outer Vegetables 1/2, Fruits 2/2; inner 2 and 3 items + clean list exit) | PASS (L + arrows verify outer/inner items; note Edge browse-mode I-key quirk) |
| `12-control-simple-scope-table.pdf` | `1f13c172bdd4` | 1 | **0 err** (106r/1145c) | **0 err** (1163c) | PASS (row 15-003 maps Section/Type/How to UA 1:7.5-2 / Object / Machine) | PASS (row 15-003 verifies Section/Type/How against UA 1:7.5-2 / Object / Machine) |

---

## 6. Practical Sign-Off Protocol for Accessibility Teams

Based on these empirical findings, organizations delivering accessible PDFs under ADA Title II (`April 26, 2027` / `2028`), Section 508, AODA, or EU EAA / BFSG should treat sign-off as **two distinct pieces of evidence**, never one:

1. **Automated Syntax Gate (Dual-Profile):** Run both `PDF/UA-1` (or `PDF/UA-2`) and `WCAG 2.2 Machine-Checkable` (`veraPDF` / `PAC`) plus a visual diff check (`0px` at 150 DPI) to catch structural, font, metadata, contrast (`1.4.3-1`), and `/BBox` (`1.4.10-1`) errors.
2. **2-Minute Real Assistive Technology Spot-Check:** Open the exported PDF in at least one macOS reader (Preview + VoiceOver) and one Windows reader (Edge or Acrobat + NVDA/JAWS) and verify:
   - Moving cell-by-cell inside the hardest multi-level table announces the **correct row and column headers** (not an adjacent column);
   - Heading jump (`H`) hits the real page title **before** running headers/footers and reflects true parallel clause depth;
   - List navigation (`L` + arrows) does not exit prematurely on wrapped lines;
   - Word navigation (`Ctrl+Right` / VoiceOver word rotor) does not fuse kerning-separated words;
   - Any RTL/bidirectional inline phrases read in logical order without codepoint reversal.

---

## 7. Files in This Release & Citation

- `README.md` — Full technical report (this file)
- `2026-screen-reader-audit-summary.json` — Complete structured dataset & metadata
- `failure-taxonomy-2026.csv` — 7 empirical failure modes (`FM-01`–`FM-07`)
- `cross-reader-matrix-2026.csv` — Full per-file validation & cross-reader outcome matrix
- `open-corpus-verapdf-revalidation.json` — Live `veraPDF 1.30.4` (`ua1` + `wcag22`) outputs for all 12 open PDFs
- `sanitized-speech-telemetry.json` — Verbatim real-hardware VoiceOver & NVDA speech excerpts (zero PII)
- `open-corpus/` — 12 reproducible CC-BY-4.0 PDFs + `SHA256SUMS.txt`

### Suggested Citation
```bibtex
@misc{ding2026screenreaderpdfua,
  author       = {Ding, Jackie and Lekt Accessibility Research},
  title        = {Passing PDF/UA-1 Is Not Enough: An Empirical Cross-Reader Audit of Machine-Valid Tagged PDFs Across macOS Preview + VoiceOver and Windows Edge/Chrome + NVDA (2026)},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  version      = {1.0},
  doi          = {10.5281/zenodo.25226406},
  url          = {https://lektpdf.com/research/2026-pdf-ua-screen-reader-audit}
}
```
