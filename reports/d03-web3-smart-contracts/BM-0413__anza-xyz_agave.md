# Benchmark Report — `BM-0413` (`anza-xyz/agave`)

- **Repository:** [anza-xyz/agave](https://github.com/anza-xyz/agave)
- **Pinned Commit:** [`1e809a7adad6`](https://github.com/anza-xyz/agave/commit/1e809a7adad6b413f70c3e2171ab7a89b4fa9e87)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 60 |
| **Graph Edges** | 41 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 757 ms (0.76 s) |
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
git clone --depth 1 https://github.com/anza-xyz/agave.git /tmp/repro-BM-0413
smg scan /tmp/repro-BM-0413 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
