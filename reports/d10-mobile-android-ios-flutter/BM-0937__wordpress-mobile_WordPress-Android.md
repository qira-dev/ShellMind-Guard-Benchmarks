# Benchmark Report — `BM-0937` (`wordpress-mobile/WordPress-Android`)

- **Repository:** [wordpress-mobile/WordPress-Android](https://github.com/wordpress-mobile/WordPress-Android)
- **Pinned Commit:** [`a00799eb64c5`](https://github.com/wordpress-mobile/WordPress-Android/commit/a00799eb64c55f3d481629754e3d23b1ce46b7e1)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 267 |
| **Graph Edges** | 294 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 417 ms (0.42 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wordpress-mobile/WordPress-Android.git /tmp/repro-BM-0937
smg scan /tmp/repro-BM-0937 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
