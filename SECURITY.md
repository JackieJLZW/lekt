# Security & Offline Processing Policy

## 100% Local Document Processing
- **Zero Cloud Document Uploads:** All PDF/UA-1, PDF/UA-2, and WCAG 2.2 checks (`veraPDF 1.30.4`), page rendering (`PDFium`), native OS OCR (`Apple Vision` / `Windows WinRT OCR`), and structure remediation run strictly inside your local machine.
- **Zero Desktop Telemetry:** Lekt does not collect analytics, usage beacons, crash dumps, or document metadata from the desktop application.
- **Air-Gapped Licensing:** Optional Personal Pro and Team & Batch editions verify licenses strictly offline using hardware-bound **Ed25519** cryptographic certificates (`LEKT2-...`).

## Code Signing, Integrity & Verification (`v2.0.0`)
- **macOS Apple Silicon (`Lekt_2.0.0_aarch64.dmg`):** Signed with Apple Developer ID (`Hangzhou Jianlan Zhiwei Technology Co., Ltd`, Team ID `LQWJL5TFUW`), Hardened Runtime enabled across all nested Mach-O binaries/libraries, and Apple Notarized + Stapled (`SHA-256: d9148a6d20c8e8f3598dab8c1475a571c462ee5fc34c9664e5ea4292e2065132`).
- **macOS Intel (`Lekt_2.0.0_x64.dmg`):** Signed with Apple Developer ID (`Hangzhou Jianlan Zhiwei Technology Co., Ltd`, Team ID `LQWJL5TFUW`), Hardened Runtime enabled across all nested `x86_64` binaries/libraries, and Apple Notarized + Stapled (`SHA-256: 9819ef5831ee99f273a6ffe99098285ca7f50210deea597cbfd7b31378a9c962`).
- **Windows Standard (`Lekt_2.0.0_x64-setup.exe`):** Authenticode signed with a Certum Organization Validated (OV) Code Signing certificate (`CN=Hangzhou Jianlan Zhiwei Technology Co., Ltd`) with RFC 3161 timestamping (`SHA-256: 1f41ab3948e428747b4f464ccecbc28d7d1670923ac1dd8101906369d6e5493a`).
- **Windows Microsoft Store / MSI (`Lekt_2.0.0_x64_en-US.msi`):** Certum OV Authenticode + RFC 3161 timestamping; distributed on Microsoft Store (`XP8BTZ1QSKF5HH`: `v1.9.10` live, `v2.0.0` submitted for certification) (`SHA-256: 49e63be864e73bc7db1fcdfebf3bb7eeb3c9710125a20f23cb7c6ce82978b6fb`).
- **Prior `v1.9.4` VirusTotal Public Baseline (0 Detections):** [macOS `.dmg` 0/55 Clean](https://www.virustotal.com/gui/file/c0a2c9bd0da8c612e6ede85336f88ce20ae789be6f840ce68e1e69a89f3cc8cf) · [Windows `.exe` 0/57 Clean](https://www.virustotal.com/gui/file/5e3cb734ee06b3356713568e17fad1063cf98de58da6764aea70636241edabc4) · [Windows `.msi` 0/52 Clean](https://www.virustotal.com/gui/file/658656c735b41b2282ab3ba2ebc79e7256a45bc04b4c176dad4800bbe8e694fd).
- **Published SHA-256 Checksums:** Verify downloads against `https://lektpdf.com/download/SHA256SUMS.txt`.
- **Offline Security & Data Flow Brief & VPAT 2.5 (ACR):** Download the 2-page [Offline Security & Data Flow Brief PDF](./docs/Lekt_v1.9.4_Offline_Security_Data_Flow_Brief.pdf) and [VPAT 2.5 (ACR) PDF](./docs/Lekt_v1.9.4_VPAT_2.5_ACR.pdf) (both self-verified with Lekt v1.9.4 / veraPDF 1.30.4 to 0 PDF/UA-1 and 0 WCAG 2.2 machine errors; IT/HECVAT review scope is determined by the procuring institution).

## Reporting a Security Issue
Please email security disclosures directly to **support@lektpdf.com**. We acknowledge reports within 2 business days.
