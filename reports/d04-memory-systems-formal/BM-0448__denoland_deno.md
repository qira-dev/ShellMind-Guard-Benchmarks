# Benchmark Report — `BM-0448` (`denoland/deno`)

- **Repository:** [denoland/deno](https://github.com/denoland/deno)
- **Pinned Commit:** [`2353841199ec`](https://github.com/denoland/deno/commit/2353841199ecc07fd8683da5b1619560ff04b1ac)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:14:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 129 |
| **Symbols Indexed** | 2,314 |
| **Graph Edges** | 1,935 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,915 ms (3.92 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/denoland/deno.git /tmp/repro-BM-0448
smg scan /tmp/repro-BM-0448 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
