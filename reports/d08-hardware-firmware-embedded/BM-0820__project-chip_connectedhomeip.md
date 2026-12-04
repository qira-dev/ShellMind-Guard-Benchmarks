# Benchmark Report — `BM-0820` (`project-chip/connectedhomeip`)

- **Repository:** [project-chip/connectedhomeip](https://github.com/project-chip/connectedhomeip)
- **Pinned Commit:** [`c73f44b22d0e`](https://github.com/project-chip/connectedhomeip/commit/c73f44b22d0e51be0323afb34f7bd0ea157d064c)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 140 |
| **Symbols Indexed** | 1,358 |
| **Graph Edges** | 2,290 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,134 ms (2.13 s) |
| **Total Findings** | **31** |
| **Confirmed / Heuristic** | 0 / 31 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 31 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 31 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/project-chip/connectedhomeip.git /tmp/repro-BM-0820
smg scan /tmp/repro-BM-0820 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
