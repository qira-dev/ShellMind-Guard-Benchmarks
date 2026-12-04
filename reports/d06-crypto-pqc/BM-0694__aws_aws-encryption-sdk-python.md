# Benchmark Report — `BM-0694` (`aws/aws-encryption-sdk-python`)

- **Repository:** [aws/aws-encryption-sdk-python](https://github.com/aws/aws-encryption-sdk-python)
- **Pinned Commit:** [`ba0e2352949c`](https://github.com/aws/aws-encryption-sdk-python/commit/ba0e2352949c3dd4b72c3fe977f148d859d1c2f3)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 42 |
| **Symbols Indexed** | 306 |
| **Graph Edges** | 273 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 472 ms (0.47 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aws/aws-encryption-sdk-python.git /tmp/repro-BM-0694
smg scan /tmp/repro-BM-0694 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
