# Benchmark Report — `BM-0528` (`tokio-rs/mio`)

- **Repository:** [tokio-rs/mio](https://github.com/tokio-rs/mio)
- **Pinned Commit:** [`101e5b7c92b1`](https://github.com/tokio-rs/mio/commit/101e5b7c92b1b5f8abc0ba3eb81b264943e13e37)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 352 |
| **Graph Edges** | 261 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 432 ms (0.43 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tokio-rs/mio.git /tmp/repro-BM-0528
smg scan /tmp/repro-BM-0528 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
