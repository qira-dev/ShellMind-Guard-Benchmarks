# Benchmark Report — `BM-0917` (`home-assistant/iOS`)

- **Repository:** [home-assistant/iOS](https://github.com/home-assistant/iOS)
- **Pinned Commit:** [`84edcaad60d8`](https://github.com/home-assistant/iOS/commit/84edcaad60d8507ff41fc28b2f40649eeccb5d72)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:23:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,279 |
| **Symbols Indexed** | 4,524 |
| **Graph Edges** | 4,583 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 6,337 ms (6.34 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-TLS` | 2 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/home-assistant/iOS.git /tmp/repro-BM-0917
smg scan /tmp/repro-BM-0917 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
