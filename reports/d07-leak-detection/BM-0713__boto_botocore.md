# Benchmark Report — `BM-0713` (`boto/botocore`)

- **Repository:** [boto/botocore](https://github.com/boto/botocore)
- **Pinned Commit:** [`eafc5e206d78`](https://github.com/boto/botocore/commit/eafc5e206d781347b74210db3059608ca0e8a284)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 249 |
| **Graph Edges** | 199 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 533 ms (0.53 s) |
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
git clone --depth 1 https://github.com/boto/botocore.git /tmp/repro-BM-0713
smg scan /tmp/repro-BM-0713 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
