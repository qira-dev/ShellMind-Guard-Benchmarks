# Benchmark Report — `BM-0625` (`chromium/badssl.com`)

- **Repository:** [chromium/badssl.com](https://github.com/chromium/badssl.com)
- **Pinned Commit:** [`bfc80f7c2bf0`](https://github.com/chromium/badssl.com/commit/bfc80f7c2bf0873e2fdc9ba79f38a5afd93570fb)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:45:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 245 |
| **Symbols Indexed** | 20 |
| **Graph Edges** | 12 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 325 ms (0.33 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 15 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 8 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-ENV` | 7 |
| `SMG-SEC-KEY` | 6 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/chromium/badssl.com.git /tmp/repro-BM-0625
smg scan /tmp/repro-BM-0625 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
