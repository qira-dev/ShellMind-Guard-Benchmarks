# Benchmark Report — `BM-0821` (`greatscottgadgets/hackrf`)

- **Repository:** [greatscottgadgets/hackrf](https://github.com/greatscottgadgets/hackrf)
- **Pinned Commit:** [`6166455ade26`](https://github.com/greatscottgadgets/hackrf/commit/6166455ade2685559d2472e8ec8e178f5279bd14)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 32 |
| **Symbols Indexed** | 91 |
| **Graph Edges** | 29 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 247 ms (0.25 s) |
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
git clone --depth 1 https://github.com/greatscottgadgets/hackrf.git /tmp/repro-BM-0821
smg scan /tmp/repro-BM-0821 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
