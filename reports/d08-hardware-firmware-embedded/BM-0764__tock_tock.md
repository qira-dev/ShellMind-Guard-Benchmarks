# Benchmark Report — `BM-0764` (`tock/tock`)

- **Repository:** [tock/tock](https://github.com/tock/tock)
- **Pinned Commit:** [`68474d1430aa`](https://github.com/tock/tock/commit/68474d1430aa0c8fea1a1a0aecabd913b236fdbd)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,764 |
| **Symbols Indexed** | 12,088 |
| **Graph Edges** | 22,138 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 27,771 ms (27.77 s) |
| **Total Findings** | **254** |
| **Confirmed / Heuristic** | 18 / 191 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 245 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 168 |
| `SMG-HW-LINKER` | 45 |
| `SMG-ENG-INT` | 17 |
| `SMG-HW-MMIO` | 8 |
| `SMG-DEP-001` | 4 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-CFG-XXE` | 2 |
| `SMG-CICD-002` | 2 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-CICD-001` | 1 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tock/tock.git /tmp/repro-BM-0764
smg scan /tmp/repro-BM-0764 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
