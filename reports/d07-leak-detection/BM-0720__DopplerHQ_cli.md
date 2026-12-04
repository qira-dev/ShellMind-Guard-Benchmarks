# Benchmark Report — `BM-0720` (`DopplerHQ/cli`)

- **Repository:** [DopplerHQ/cli](https://github.com/DopplerHQ/cli)
- **Pinned Commit:** [`4af248f8626b`](https://github.com/DopplerHQ/cli/commit/4af248f8626b13da8fef4e307c6e2377d124a287)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 185 |
| **Graph Edges** | 250 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 985 ms (0.98 s) |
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
git clone --depth 1 https://github.com/DopplerHQ/cli.git /tmp/repro-BM-0720
smg scan /tmp/repro-BM-0720 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
