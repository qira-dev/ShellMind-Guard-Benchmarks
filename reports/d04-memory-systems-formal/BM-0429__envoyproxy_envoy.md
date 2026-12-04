# Benchmark Report — `BM-0429` (`envoyproxy/envoy`)

- **Repository:** [envoyproxy/envoy](https://github.com/envoyproxy/envoy)
- **Pinned Commit:** [`bf66e66cf407`](https://github.com/envoyproxy/envoy/commit/bf66e66cf407006e2586bbfac3da47af84dc5dfe)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:10:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 258 |
| **Symbols Indexed** | 3,241 |
| **Graph Edges** | 7,228 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,611 ms (4.61 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 0 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/envoyproxy/envoy.git /tmp/repro-BM-0429
smg scan /tmp/repro-BM-0429 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
