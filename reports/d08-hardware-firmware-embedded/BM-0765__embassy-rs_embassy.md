# Benchmark Report — `BM-0765` (`embassy-rs/embassy`)

- **Repository:** [embassy-rs/embassy](https://github.com/embassy-rs/embassy)
- **Pinned Commit:** [`3980d4abc054`](https://github.com/embassy-rs/embassy/commit/3980d4abc054612e8868a9a02893bd40938de697)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:02:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,899 |
| **Symbols Indexed** | 23,302 |
| **Graph Edges** | 260,521 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 105,495 ms (105.50 s) |
| **Total Findings** | **320** |
| **Confirmed / Heuristic** | 31 / 289 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 315 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 182 |
| `SMG-ENG-INT` | 109 |
| `SMG-CRYPTO-001` | 11 |
| `SMG-HW-TYPESTATE` | 9 |
| `SMG-HW-BOUNDS` | 5 |
| `SMG-DEP-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/embassy-rs/embassy.git /tmp/repro-BM-0765
smg scan /tmp/repro-BM-0765 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
