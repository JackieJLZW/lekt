# 2026 U.S. Higher-Ed & Government Public PDF Accessibility Study (v2.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24771827.svg)](https://doi.org/10.5281/zenodo.24771827)

**Interactive Report & Open Datasets:** https://lektpdf.com/research/2026-us-edu-gov-pdf-accessibility-study  
**Permanent Archival DOI (CERN Zenodo / OpenAIRE):** https://doi.org/10.5281/zenodo.24771827

This directory contains the 100% open-source reproducibility kit and sanitized aggregate datasets for Lekt's **2026 U.S. Higher-Ed & Government Public PDF Accessibility Study (v2.0)**—auditing **461 live public PDFs** (**3,852 pages**) across **160 U.S. institutions** (`143 .edu` + `17 .gov`) spanning **48 U.S. jurisdictions** (47 states + DC).

## Headline Empirical Findings

Evaluated locally with official open-source **veraPDF 1.30.4** (`ISO 14289-1`, `ISO 14289-2`, and `org.verapdf:wcag-validation` pixel-rendered WCAG 2.2) plus **DocLayout-YOLO** (`DocStructBench`) on untagged PDFs:

- **ISO 14289-1 (PDF/UA-1):** **98.7%** fail strict validation (`6/461 = 1.3%` pass). Of all **400,642** failed PDF/UA-1 check instances, **97.9%** (`392,135`) were classified as Tier 1 (deterministic metadata/structural rules such as `5-1`, `7.1-3`, `7.1-10`, `7.18.5-2`, `7.21.4.2-2`). *This study did not measure document-level repair rates or time saved.*
- **ISO 14289-2 (PDF/UA-2):** **100.0%** fail (`0/460` evaluated pass).
- **Existing Tag Trees:** **79.0%** (`364/461`) already carry a `/StructTreeRoot` tag tree—most institutional backlogs are partially tagged files with structural/metadata gaps rather than blank paper scans.
- **WCAG 2.2 Machine-Checkable Findings (`veraPDF 1.30.4` `org.verapdf:wcag-validation`):** Among the **364 tagged PDFs** evaluated:
  - **`WCAG_2_2:1.4.3-1` Color Contrast (< 4.5:1 / < 3:1, `SATextChunk`):** `veraPDF 1.30.4` flagged text contrast issues in **66 of 364 tagged PDFs (18.1%)** (`2,128` failing text chunks; `.edu` 17.9%, `.gov` 20.6%)
  - **`WCAG_2_2:1.4.10-1` Single-Page Figure Missing `/BBox` (`SAFigure`):** **19.2%** (`70/364` tagged PDFs; `1,585` failing figures)
  - **`WCAG_2_2:1.3.1-2` Repeated Space Characters:** **52.7%** (`192/364`)
  - **`WCAG_2_2:2.4.9-1` Link Missing Alternate Description:** **31.3%** (`114/364`)
  - **`WCAG_2_2:4.1.2-16` Redundant Paragraph (`SAP`):** **25.3%** (`92/364`)
- **Untagged PDFs (`DocLayout-YOLO`, `n = 97`):** **54.6%** contain tables, **64.9%** contain running headers/footers, and **43.3%** contain figures/charts.

## Repository Contents

- `verapdf-wcag-runner/` — Standalone open-source Java daemon wrapping official Maven Central `org.verapdf:validation-model:1.30.4` + `org.verapdf:wcag-validation:1.30.4` + official `WCAG-2-2MACHINE.xml` profile (`MPLv2+`).
- `colab_edu_gov_benchmark_v2.py` — Polite multi-domain crawler (`robots.txt` enforced, `>= 3.5s` serial delay per host, PII/auth/archive deny-list, zero CAPTCHA/WAF bypass, immediate deletion of every fetched PDF after local analysis) + persistent JVM worker pool + fail-fast WCAG 2.2 contrast positive/negative self-test.
- `seed_institutions_50states.csv` — Curated 335-institution public seed list spanning all 50 U.S. states + DC.
- `data/` — Sanitized public outputs (`2026-aggregate-stats.json`, `2026-institutions-index.json`, `state-summary-2026.csv`, `top15-failures.csv`, `top10-failures.csv`). No third-party PDF files, individual PDF URLs, or private outreach triage files are redistributed.

## How to Reproduce

### 1. Build the Open-Source veraPDF WCAG 2.2 Daemon (JDK 17+ & Maven)

```bash
cd verapdf-wcag-runner
mvn package
# Produces target/verapdf-wcag-runner.jar
```

Verify the daemon catches a real low-contrast PDF and passes a high-contrast PDF:

```bash
java -jar target/verapdf-wcag-runner.jar --single /path/to/sample.pdf ua1,ua2,wcag22
```

### 2. Run the Polite Benchmark Runner

```bash
pip install requests pypdf pypdfium2 doclayout-yolo huggingface-hub pillow
python3 colab_edu_gov_benchmark_v2.py \
  --seeds seed_institutions_50states.csv \
  --jar verapdf-wcag-runner/target/verapdf-wcag-runner.jar \
  --out-dir ./benchmark_out \
  --max-pdfs-per-inst 4 \
  --target-pdfs 750 \
  --max-workers 14 \
  --jvm-pool 4 \
  --delay 3.5
```

The runner automatically executes a fail-fast adversarial self-test (synthetic tagged high-contrast black text vs. low-contrast `#D9D9D9` text) verifying `WCAG_2_2:1.4.3-1` fires before sending a single HTTP request.

## Neutrality, Privacy & 48-Hour Institution Opt-Out / Re-Audit

Institutions in `data/2026-institutions-index.json` are listed strictly alphabetically with zero public rankings. All fetched public PDFs were deleted immediately after local analysis. Any institution may request a **complimentary private technical diagnostic, fresh re-audit, or 48-hour removal** by emailing `support@lektpdf.com`.
