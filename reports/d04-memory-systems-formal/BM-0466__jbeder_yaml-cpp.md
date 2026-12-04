# Benchmark Report — `BM-0466` (`jbeder/yaml-cpp`)

- **Repository:** [jbeder/yaml-cpp](https://github.com/jbeder/yaml-cpp)
- **Pinned Commit:** [`742e80088f54`](https://github.com/jbeder/yaml-cpp/commit/742e80088f54363dd908fff7bb19649915afe54c)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 73 |
| **Symbols Indexed** | 1,485 |
| **Graph Edges** | 2,996 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,635 ms (1.64 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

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
| `SMG-MEM-BOUNDS` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jbeder/yaml-cpp.git /tmp/repro-BM-0466
smg scan /tmp/repro-BM-0466 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
