# Benchmark Report — `BM-0807` (`flashrom/flashrom`)

- **Repository:** [flashrom/flashrom](https://github.com/flashrom/flashrom)
- **Pinned Commit:** [`f044a0d4ab78`](https://github.com/flashrom/flashrom/commit/f044a0d4ab78e9d52737b42c063759f16c3f7ed4)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 285 |
| **Symbols Indexed** | 1,977 |
| **Graph Edges** | 2,951 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,339 ms (4.34 s) |
| **Total Findings** | **65** |
| **Confirmed / Heuristic** | 24 / 41 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 21 |
| `HIGH` | 22 |
| `MEDIUM` | 22 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 24 |
| `SMG-ENG-LEAK` | 20 |
| `SMG-ENG-INT` | 17 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/flashrom/flashrom.git /tmp/repro-BM-0807
smg scan /tmp/repro-BM-0807 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
