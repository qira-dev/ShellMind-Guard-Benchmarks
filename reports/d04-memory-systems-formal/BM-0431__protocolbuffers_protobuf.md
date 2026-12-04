# Benchmark Report — `BM-0431` (`protocolbuffers/protobuf`)

- **Repository:** [protocolbuffers/protobuf](https://github.com/protocolbuffers/protobuf)
- **Pinned Commit:** [`e5bed28d750c`](https://github.com/protocolbuffers/protobuf/commit/e5bed28d750c106809c00ab179f56ed5826474b0)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:10:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 626 |
| **Symbols Indexed** | 11,517 |
| **Graph Edges** | 63,376 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 23,697 ms (23.70 s) |
| **Total Findings** | **44** |
| **Confirmed / Heuristic** | 6 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 35 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 36 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-ENG-INT` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/protocolbuffers/protobuf.git /tmp/repro-BM-0431
smg scan /tmp/repro-BM-0431 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
