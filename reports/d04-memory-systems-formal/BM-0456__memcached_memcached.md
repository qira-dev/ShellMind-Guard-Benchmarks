# Benchmark Report — `BM-0456` (`memcached/memcached`)

- **Repository:** [memcached/memcached](https://github.com/memcached/memcached)
- **Pinned Commit:** [`9169bcaacbb2`](https://github.com/memcached/memcached/commit/9169bcaacbb2a11859fe6a7fc3a370a1385bf9a2)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:16:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 112 |
| **Symbols Indexed** | 1,179 |
| **Graph Edges** | 1,877 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,271 ms (2.27 s) |
| **Total Findings** | **115** |
| **Confirmed / Heuristic** | 25 / 90 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 95 |
| `MEDIUM` | 10 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 84 |
| `SMG-ENG-LEAK` | 11 |
| `SMG-ENG-DEADLOCK` | 6 |
| `SMG-ENG-INT` | 5 |
| `SMG-SEC-ENV` | 4 |
| `SMG-SEC-KEY` | 4 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/memcached/memcached.git /tmp/repro-BM-0456
smg scan /tmp/repro-BM-0456 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
