# Benchmark Report — `BM-0426` (`redis/redis`)

- **Repository:** [redis/redis](https://github.com/redis/redis)
- **Pinned Commit:** [`ff28c55fcc15`](https://github.com/redis/redis/commit/ff28c55fcc15a84016b2e5571713406d09b8fc01)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:09:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 879 |
| **Symbols Indexed** | 7,126 |
| **Graph Edges** | 21,471 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 15,942 ms (15.94 s) |
| **Total Findings** | **100** |
| **Confirmed / Heuristic** | 14 / 86 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 84 |
| `MEDIUM` | 11 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 75 |
| `SMG-ENG-LEAK` | 11 |
| `SMG-PATH-001` | 6 |
| `SMG-CICD-002` | 3 |
| `SMG-CMDI-001` | 2 |
| `SMG-ENG-INT` | 2 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/redis/redis.git /tmp/repro-BM-0426
smg scan /tmp/repro-BM-0426 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
