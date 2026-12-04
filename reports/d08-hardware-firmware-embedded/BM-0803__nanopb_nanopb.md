# Benchmark Report — `BM-0803` (`nanopb/nanopb`)

- **Repository:** [nanopb/nanopb](https://github.com/nanopb/nanopb)
- **Pinned Commit:** [`2de40e37c89e`](https://github.com/nanopb/nanopb/commit/2de40e37c89e5bef88f92639e309860f0239ac26)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 233 |
| **Symbols Indexed** | 621 |
| **Graph Edges** | 447 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 819 ms (0.82 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 1 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 10 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 7 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-DEP-001` | 2 |
| `SMG-CFG-XXE` | 1 |
| `SMG-CICD-002` | 1 |
| `SMG-HW-LINKER` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nanopb/nanopb.git /tmp/repro-BM-0803
smg scan /tmp/repro-BM-0803 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
