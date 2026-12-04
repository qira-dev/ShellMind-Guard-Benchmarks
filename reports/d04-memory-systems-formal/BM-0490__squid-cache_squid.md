# Benchmark Report — `BM-0490` (`squid-cache/squid`)

- **Repository:** [squid-cache/squid](https://github.com/squid-cache/squid)
- **Pinned Commit:** [`76d813169215`](https://github.com/squid-cache/squid/commit/76d813169215a82dea60b8a0820d0b100120263e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:21:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 138 |
| **Symbols Indexed** | 654 |
| **Graph Edges** | 804 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 876 ms (0.88 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 25 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 22 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 31 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/squid-cache/squid.git /tmp/repro-BM-0490
smg scan /tmp/repro-BM-0490 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
