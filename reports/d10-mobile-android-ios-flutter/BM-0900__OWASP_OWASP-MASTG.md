# Benchmark Report — `BM-0900` (`OWASP/OWASP-MASTG`)

- **Repository:** [OWASP/OWASP-MASTG](https://github.com/OWASP/OWASP-MASTG)
- **Pinned Commit:** [`6ebc1aa2b280`](https://github.com/OWASP/OWASP-MASTG/commit/6ebc1aa2b280bffbf5832e0849f079ce44146b6e)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-03`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 389 |
| **Symbols Indexed** | 479 |
| **Graph Edges** | 173 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,599 ms (1.60 s) |
| **Total Findings** | **120** |
| **Confirmed / Heuristic** | 111 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 65 |
| `MEDIUM` | 38 |
| `LOW` | 7 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 47 |
| `SMG-MOB-IPC` | 26 |
| `SMG-MOB-TLS` | 22 |
| `SMG-CRYPTO-001` | 10 |
| `SMG-SEC-KEY` | 4 |
| `SMG-FE-ERR` | 3 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-SEC-AWS` | 2 |
| `SMG-SEC-GITHUB` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/OWASP-MASTG.git /tmp/repro-BM-0900
smg scan /tmp/repro-BM-0900 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
