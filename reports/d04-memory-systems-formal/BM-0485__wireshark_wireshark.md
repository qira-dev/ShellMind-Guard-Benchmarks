# Benchmark Report — `BM-0485` (`wireshark/wireshark`)

- **Repository:** [wireshark/wireshark](https://github.com/wireshark/wireshark)
- **Pinned Commit:** [`d5f97cc99464`](https://github.com/wireshark/wireshark/commit/d5f97cc9946482299a40abd8b254d1679e357a26)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 188 |
| **Graph Edges** | 144 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 867 ms (0.87 s) |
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
git clone --depth 1 https://github.com/wireshark/wireshark.git /tmp/repro-BM-0485
smg scan /tmp/repro-BM-0485 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
