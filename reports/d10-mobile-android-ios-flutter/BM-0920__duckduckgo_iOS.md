# Benchmark Report — `BM-0920` (`duckduckgo/iOS`)

- **Repository:** [duckduckgo/iOS](https://github.com/duckduckgo/iOS)
- **Pinned Commit:** [`7b3f6010d27a`](https://github.com/duckduckgo/iOS/commit/7b3f6010d27a3a69fe92a2ad698543f2e67c8900)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:24:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,514 |
| **Symbols Indexed** | 3,862 |
| **Graph Edges** | 7,899 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,393 ms (3.39 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-MOB-TLS` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/duckduckgo/iOS.git /tmp/repro-BM-0920
smg scan /tmp/repro-BM-0920 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
