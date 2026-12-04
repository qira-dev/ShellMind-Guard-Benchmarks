# Benchmark Report — `BM-0477` (`libjpeg-turbo/libjpeg-turbo`)

- **Repository:** [libjpeg-turbo/libjpeg-turbo](https://github.com/libjpeg-turbo/libjpeg-turbo)
- **Pinned Commit:** [`cc3306d0616a`](https://github.com/libjpeg-turbo/libjpeg-turbo/commit/cc3306d0616a9e5ae1df50e8600b79a079272361)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 239 |
| **Symbols Indexed** | 1,157 |
| **Graph Edges** | 1,456 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,322 ms (4.32 s) |
| **Total Findings** | **55** |
| **Confirmed / Heuristic** | 31 / 24 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 26 |
| `HIGH` | 22 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 24 |
| `SMG-MEM-BOUNDS` | 18 |
| `SMG-ENG-LEAK` | 8 |
| `SMG-PATH-001` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/libjpeg-turbo/libjpeg-turbo.git /tmp/repro-BM-0477
smg scan /tmp/repro-BM-0477 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
