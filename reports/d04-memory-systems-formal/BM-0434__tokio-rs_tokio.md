# Benchmark Report — `BM-0434` (`tokio-rs/tokio`)

- **Repository:** [tokio-rs/tokio](https://github.com/tokio-rs/tokio)
- **Pinned Commit:** [`d64421a1fcd5`](https://github.com/tokio-rs/tokio/commit/d64421a1fcd56d17b6a6347935246fbd22052b74)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:11:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 846 |
| **Symbols Indexed** | 5,515 |
| **Graph Edges** | 5,671 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 10,426 ms (10.43 s) |
| **Total Findings** | **156** |
| **Confirmed / Heuristic** | 18 / 138 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 37 |
| `MEDIUM` | 118 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 126 |
| `SMG-ENG-INT` | 19 |
| `SMG-MEM-BOUNDS` | 10 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tokio-rs/tokio.git /tmp/repro-BM-0434
smg scan /tmp/repro-BM-0434 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
