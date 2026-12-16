# Security & Offline Processing Policy

## 100% Local Document Processing
- **Zero Cloud Document Uploads:** All PDF/UA-1, PDF/UA-2, and WCAG 2.2 checks (`veraPDF 1.30.4`), page rendering (`PDFium`), native OS OCR (`Apple Vision` / `Windows WinRT OCR`), and structure remediation run strictly inside your local machine.
- **Zero Desktop Telemetry:** Lekt does not collect analytics, usage beacons, crash dumps, or document metadata from the desktop application.
- **Air-Gapped Licensing:** Optional Personal Pro and Team & Batch editions verify licenses strictly offline using hardware-bound **Ed25519** cryptographic certificates (`LEKT2-...`).

## Code Signing, Integrity & Verification (`v1.9.7`)
- **macOS (`Lekt_1.9.7_aarch64.dmg`):** Signed with Apple Developer ID (`Hangzhou Jianlan Zhiwei Technology Co., Ltd`, Team ID `LQWJL5TFUW`), Hardened Runtime enabled across all nested Mach-O binaries/libraries, and Apple Notarized + Stapled (`SHA-256: 886aa161c84b6ddce2b1c0e0e82b67ba8c03efe753eb3de1beed7d50a2f029fd`).
- **Windows Standard (`Lekt_1.9.7_x64-setup.exe`):** Authenticode signed with a Certum Organization Validated (OV) Code Signing certificate (`CN=Hangzhou Jianlan Zhiwei Technology Co., Ltd`) with RFC 3161 timestamping (`SHA-256: 6f95c57f7e266bf2fd2d1224437338842c318fa6ddf06b359ef19fb75b5fdbc3`).
- **Windows Enterprise MSI (`Lekt_1.9.7_x64_en-US.msi`):** Certum OV Authenticode + RFC 3161 timestamping; supports silent deployment (`msiexec /i ... /qn`) and distributed on Microsoft Store (`XP8BTZ1QSKF5HH`: `v1.9.6` live, `v1.9.7` updating) (`SHA-256: 4167be9fe66659a9de3b5231be512bd22cd75bfb72e512318060f2bde6e089c6`).
- **Prior `v1.9.4` VirusTotal Public Baseline (0 Detections):** [macOS `.dmg` 0/55 Clean](https://www.virustotal.com/gui/file/c0a2c9bd0da8c612e6ede85336f88ce20ae789be6f840ce68e1e69a89f3cc8cf) · [Windows `.exe` 0/57 Clean](https://www.virustotal.com/gui/file/5e3cb734ee06b3356713568e17fad1063cf98de58da6764aea70636241edabc4) · [Windows `.msi` 0/52 Clean](https://www.virustotal.com/gui/file/658656c735b41b2282ab3ba2ebc79e7256a45bc04b4c176dad4800bbe8e694fd).
- **Published SHA-256 Checksums:** Verify downloads against `https://lektpdf.com/download/SHA256SUMS.txt`.
- **Offline Security & Data Flow Brief & VPAT 2.5 (ACR):** Download the 2-page [Offline Security & Data Flow Brief PDF](./docs/Lekt_v1.9.4_Offline_Security_Data_Flow_Brief.pdf) and [VPAT 2.5 (ACR) PDF](./docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf) (both self-verified with Lekt v1.9.4 / veraPDF 1.30.4 to 0 PDF/UA-1 and 0 WCAG 2.2 machine errors; IT/HECVAT review scope is determined by the procuring institution).

## Reporting a Security Issue
Please email security disclosures directly to **support@lektpdf.com**. We acknowledge reports within 2 business days.
