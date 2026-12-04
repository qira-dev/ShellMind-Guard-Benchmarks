# Benchmark Report — `BM-0320` (`safe-global/safe-smart-account`)

- **Repository:** [safe-global/safe-smart-account](https://github.com/safe-global/safe-smart-account)
- **Pinned Commit:** [`247b8ce3bdbf`](https://github.com/safe-global/safe-smart-account/commit/247b8ce3bdbf204a120e77f5b369d137424ddc58)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 133 |
| **Symbols Indexed** | 79 |
| **Graph Edges** | 43 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 762 ms (0.76 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 1 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/safe-global/safe-smart-account.git /tmp/repro-BM-0320
smg scan /tmp/repro-BM-0320 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
