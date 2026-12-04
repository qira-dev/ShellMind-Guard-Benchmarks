# Benchmark Report — `BM-0435` (`hyperium/hyper`)

- **Repository:** [hyperium/hyper](https://github.com/hyperium/hyper)
- **Pinned Commit:** [`713251010318`](https://github.com/hyperium/hyper/commit/71325101031883ddb4f338041458fc6877161ea7)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:11:42Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 1,033 |
| **Graph Edges** | 1,037 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,980 ms (1.98 s) |
| **Total Findings** | **41** |
| **Confirmed / Heuristic** | 3 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 36 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 39 |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hyperium/hyper.git /tmp/repro-BM-0435
smg scan /tmp/repro-BM-0435 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
