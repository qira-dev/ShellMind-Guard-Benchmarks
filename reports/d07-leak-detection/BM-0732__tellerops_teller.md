# Benchmark Report — `BM-0732` (`tellerops/teller`)

- **Repository:** [tellerops/teller](https://github.com/tellerops/teller)
- **Pinned Commit:** [`bee4b3f0d0be`](https://github.com/tellerops/teller/commit/bee4b3f0d0be572c62614a33f3d764064b52c5b4)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 0 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 21 ms (0.02 s) |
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
git clone --depth 1 https://github.com/tellerops/teller.git /tmp/repro-BM-0732
smg scan /tmp/repro-BM-0732 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
