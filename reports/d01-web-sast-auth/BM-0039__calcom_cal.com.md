# Benchmark Report — `BM-0039` (`calcom/cal.com`)

- **Repository:** [calcom/cal.com](https://github.com/calcom/cal.com)
- **Pinned Commit:** [`ae027bb70e69`](https://github.com/calcom/cal.com/commit/ae027bb70e694e2d2c44569f398d6cbcee0389b1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 439 |
| **Symbols Indexed** | 458 |
| **Graph Edges** | 275 |
| **Entry Routes** | 17 |
| **Wall-Clock Duration** | 1,630 ms (1.63 s) |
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
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/calcom/cal.com.git /tmp/repro-BM-0039
smg scan /tmp/repro-BM-0039 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
