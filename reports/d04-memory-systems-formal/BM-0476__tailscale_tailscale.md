# Benchmark Report — `BM-0476` (`tailscale/tailscale`)

- **Repository:** [tailscale/tailscale](https://github.com/tailscale/tailscale)
- **Pinned Commit:** [`83c76880e18b`](https://github.com/tailscale/tailscale/commit/83c76880e18b7a1b8d5737527ee54238c68cdfa8)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 82 |
| **Symbols Indexed** | 912 |
| **Graph Edges** | 1,435 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 1,955 ms (1.96 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tailscale/tailscale.git /tmp/repro-BM-0476
smg scan /tmp/repro-BM-0476 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
