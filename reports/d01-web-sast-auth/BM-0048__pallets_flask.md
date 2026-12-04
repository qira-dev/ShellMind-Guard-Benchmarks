# Benchmark Report — `BM-0048` (`pallets/flask`)

- **Repository:** [pallets/flask](https://github.com/pallets/flask)
- **Pinned Commit:** [`49943b5a9441`](https://github.com/pallets/flask/commit/49943b5a94413a530761350f04e896f76e8d620e)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:05:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 24 |
| **Symbols Indexed** | 389 |
| **Graph Edges** | 197 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 411 ms (0.41 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-CFG-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pallets/flask.git /tmp/repro-BM-0048
smg scan /tmp/repro-BM-0048 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
