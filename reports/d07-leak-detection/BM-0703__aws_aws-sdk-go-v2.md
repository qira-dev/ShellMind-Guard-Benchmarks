# Benchmark Report — `BM-0703` (`aws/aws-sdk-go-v2`)

- **Repository:** [aws/aws-sdk-go-v2](https://github.com/aws/aws-sdk-go-v2)
- **Pinned Commit:** [`1426a866032c`](https://github.com/aws/aws-sdk-go-v2/commit/1426a866032c53deeb83264e7e5b10ab72007653)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:54:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 103 |
| **Graph Edges** | 52 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 258 ms (0.26 s) |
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
git clone --depth 1 https://github.com/aws/aws-sdk-go-v2.git /tmp/repro-BM-0703
smg scan /tmp/repro-BM-0703 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
