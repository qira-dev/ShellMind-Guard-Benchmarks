# Benchmark Report — `BM-0442` (`libuv/libuv`)

- **Repository:** [libuv/libuv](https://github.com/libuv/libuv)
- **Pinned Commit:** [`38a2ba80088e`](https://github.com/libuv/libuv/commit/38a2ba80088ef38d968cfbf05455adcedd35919f)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:13:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 111 |
| **Symbols Indexed** | 1,831 |
| **Graph Edges** | 2,016 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,142 ms (2.14 s) |
| **Total Findings** | **30** |
| **Confirmed / Heuristic** | 6 / 24 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 26 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 26 |
| `SMG-ENG-LEAK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/libuv/libuv.git /tmp/repro-BM-0442
smg scan /tmp/repro-BM-0442 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
