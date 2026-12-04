# Benchmark Report — `BM-0745` (`aws/aws-secretsmanager-caching-python`)

- **Repository:** [aws/aws-secretsmanager-caching-python](https://github.com/aws/aws-secretsmanager-caching-python)
- **Pinned Commit:** [`b66d1a9866dc`](https://github.com/aws/aws-secretsmanager-caching-python/commit/b66d1a9866dc7d96fb246039def477038ce0f5da)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 8 |
| **Symbols Indexed** | 38 |
| **Graph Edges** | 25 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 205 ms (0.20 s) |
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
git clone --depth 1 https://github.com/aws/aws-secretsmanager-caching-python.git /tmp/repro-BM-0745
smg scan /tmp/repro-BM-0745 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
