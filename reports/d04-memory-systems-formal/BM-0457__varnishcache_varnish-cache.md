# Benchmark Report — `BM-0457` (`varnishcache/varnish-cache`)

- **Repository:** [varnishcache/varnish-cache](https://github.com/varnishcache/varnish-cache)
- **Pinned Commit:** [`0038dd19804f`](https://github.com/varnishcache/varnish-cache/commit/0038dd19804fd92cd8bd4bfe92e5a515a57d5e8e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:16:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 151 |
| **Symbols Indexed** | 1,532 |
| **Graph Edges** | 2,117 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,751 ms (1.75 s) |
| **Total Findings** | **45** |
| **Confirmed / Heuristic** | 10 / 35 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 19 |
| `MEDIUM` | 16 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 26 |
| `SMG-ENG-LEAK` | 16 |
| `SMG-ENG-INT` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/varnishcache/varnish-cache.git /tmp/repro-BM-0457
smg scan /tmp/repro-BM-0457 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
