# Benchmark Report — `BM-0480` (`xiph/opus`)

- **Repository:** [xiph/opus](https://github.com/xiph/opus)
- **Pinned Commit:** [`de57d4903d22`](https://github.com/xiph/opus/commit/de57d4903d224102243cb94f52cd1b4f50417779)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 123 |
| **Symbols Indexed** | 731 |
| **Graph Edges** | 1,243 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,374 ms (2.37 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 14 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 4 |
| `MEDIUM` | 9 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 12 |
| `SMG-ENG-INT` | 7 |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/xiph/opus.git /tmp/repro-BM-0480
smg scan /tmp/repro-BM-0480 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
