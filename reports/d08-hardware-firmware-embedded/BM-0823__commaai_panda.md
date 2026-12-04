# Benchmark Report — `BM-0823` (`commaai/panda`)

- **Repository:** [commaai/panda](https://github.com/commaai/panda)
- **Pinned Commit:** [`2ac5253ddb7f`](https://github.com/commaai/panda/commit/2ac5253ddb7f7533b7f082796cb7016ef71fdd1e)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 104 |
| **Symbols Indexed** | 677 |
| **Graph Edges** | 501 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 871 ms (0.87 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 4 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 17 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-LINKER` | 6 |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-CMDI-001` | 2 |
| `SMG-HW-BOUNDS` | 1 |
| `SMG-HW-TOCTOU` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/commaai/panda.git /tmp/repro-BM-0823
smg scan /tmp/repro-BM-0823 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
