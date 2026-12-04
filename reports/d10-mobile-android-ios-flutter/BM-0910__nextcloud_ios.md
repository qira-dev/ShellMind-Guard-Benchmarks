# Benchmark Report — `BM-0910` (`nextcloud/ios`)

- **Repository:** [nextcloud/ios](https://github.com/nextcloud/ios)
- **Pinned Commit:** [`48636e2216b8`](https://github.com/nextcloud/ios/commit/48636e2216b8ab98e52a9737e477b5615c05291b)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 33 |
| **Symbols Indexed** | 223 |
| **Graph Edges** | 308 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 957 ms (0.96 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nextcloud/ios.git /tmp/repro-BM-0910
smg scan /tmp/repro-BM-0910 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
