# Benchmark Report — `BM-0905` (`bitwarden/ios`)

- **Repository:** [bitwarden/ios](https://github.com/bitwarden/ios)
- **Pinned Commit:** [`73094142f8ab`](https://github.com/bitwarden/ios/commit/73094142f8ab329c7aa4d7c7511ae045c035c0df)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:21:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 670 |
| **Symbols Indexed** | 2,207 |
| **Graph Edges** | 1,433 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,511 ms (1.51 s) |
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
git clone --depth 1 https://github.com/bitwarden/ios.git /tmp/repro-BM-0905
smg scan /tmp/repro-BM-0905 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
