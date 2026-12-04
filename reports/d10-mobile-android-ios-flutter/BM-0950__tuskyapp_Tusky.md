# Benchmark Report — `BM-0950` (`tuskyapp/Tusky`)

- **Repository:** [tuskyapp/Tusky](https://github.com/tuskyapp/Tusky)
- **Pinned Commit:** [`43ae0bb45563`](https://github.com/tuskyapp/Tusky/commit/43ae0bb4556392393a3d759ce42a93f3a003e83a)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 394 |
| **Symbols Indexed** | 2,369 |
| **Graph Edges** | 3,255 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,243 ms (4.24 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 4 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 4 |
| `SMG-AUTH-PKCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tuskyapp/Tusky.git /tmp/repro-BM-0950
smg scan /tmp/repro-BM-0950 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
