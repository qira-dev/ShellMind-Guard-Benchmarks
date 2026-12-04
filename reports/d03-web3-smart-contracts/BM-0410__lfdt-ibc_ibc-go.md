# Benchmark Report — `BM-0410` (`lfdt-ibc/ibc-go`)

- **Repository:** [lfdt-ibc/ibc-go](https://github.com/lfdt-ibc/ibc-go)
- **Pinned Commit:** [`e4c06e030bc0`](https://github.com/lfdt-ibc/ibc-go/commit/e4c06e030bc0ef4ce0d8d62bf85fc8a098dde035)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 50 |
| **Symbols Indexed** | 184 |
| **Graph Edges** | 232 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 620 ms (0.62 s) |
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
git clone --depth 1 https://github.com/lfdt-ibc/ibc-go.git /tmp/repro-BM-0410
smg scan /tmp/repro-BM-0410 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
