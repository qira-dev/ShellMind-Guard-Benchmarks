# Benchmark Report — `BM-0521` (`openresty/lua-nginx-module`)

- **Repository:** [openresty/lua-nginx-module](https://github.com/openresty/lua-nginx-module)
- **Pinned Commit:** [`f75a21f29dae`](https://github.com/openresty/lua-nginx-module/commit/f75a21f29dae0366aa77a30e99ce5f43d14d7623)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 129 |
| **Symbols Indexed** | 897 |
| **Graph Edges** | 1,601 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,132 ms (2.13 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-001` | 2 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openresty/lua-nginx-module.git /tmp/repro-BM-0521
smg scan /tmp/repro-BM-0521 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
