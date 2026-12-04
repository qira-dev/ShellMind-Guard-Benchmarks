# Benchmark Report — `BM-0057` (`wordpress/wordpress-develop`)

- **Repository:** [wordpress/wordpress-develop](https://github.com/wordpress/wordpress-develop)
- **Pinned Commit:** [`95c9c2998b17`](https://github.com/wordpress/wordpress-develop/commit/95c9c2998b1750a5335764829ae984c68504bc22)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-29`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 168 |
| **Symbols Indexed** | 2,663 |
| **Graph Edges** | 5,128 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,171 ms (7.17 s) |
| **Total Findings** | **101** |
| **Confirmed / Heuristic** | 12 / 89 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 101 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-XSS-001` | 75 |
| `SMG-PATH-001` | 26 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wordpress/wordpress-develop.git /tmp/repro-BM-0057
smg scan /tmp/repro-BM-0057 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
