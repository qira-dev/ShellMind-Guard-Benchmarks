# Benchmark Report — `BM-0678` (`go-acme/lego`)

- **Repository:** [go-acme/lego](https://github.com/go-acme/lego)
- **Pinned Commit:** [`7133f73fc196`](https://github.com/go-acme/lego/commit/7133f73fc196de89296cace325c73eed4150a173)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 24 |
| **Symbols Indexed** | 116 |
| **Graph Edges** | 145 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 198 ms (0.20 s) |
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
git clone --depth 1 https://github.com/go-acme/lego.git /tmp/repro-BM-0678
smg scan /tmp/repro-BM-0678 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
