# Benchmark Report — `BM-0519` (`Tencent/rapidjson`)

- **Repository:** [Tencent/rapidjson](https://github.com/Tencent/rapidjson)
- **Pinned Commit:** [`297637bc0a0f`](https://github.com/Tencent/rapidjson/commit/297637bc0a0f00dc504dbc1a47ebdaa577f8ae19)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 651 |
| **Graph Edges** | 1,262 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,481 ms (1.48 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Tencent/rapidjson.git /tmp/repro-BM-0519
smg scan /tmp/repro-BM-0519 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
