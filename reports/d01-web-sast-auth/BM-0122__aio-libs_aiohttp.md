# Benchmark Report — `BM-0122` (`aio-libs/aiohttp`)

- **Repository:** [aio-libs/aiohttp](https://github.com/aio-libs/aiohttp)
- **Pinned Commit:** [`abbb10cd9265`](https://github.com/aio-libs/aiohttp/commit/abbb10cd926503a61e44b93aa016d6b08407e3ec)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 52 |
| **Symbols Indexed** | 1,512 |
| **Graph Edges** | 854 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,091 ms (2.09 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aio-libs/aiohttp.git /tmp/repro-BM-0122
smg scan /tmp/repro-BM-0122 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
