# Benchmark Report — `BM-0746` (`secretlint/secretlint`)

- **Repository:** [secretlint/secretlint](https://github.com/secretlint/secretlint)
- **Pinned Commit:** [`1ef7689b9fbe`](https://github.com/secretlint/secretlint/commit/1ef7689b9fbe1c2e4a13081ef7345332b9eae21a)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 619 |
| **Symbols Indexed** | 439 |
| **Graph Edges** | 457 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,468 ms (1.47 s) |
| **Total Findings** | **151** |
| **Confirmed / Heuristic** | 0 / 151 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 151 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-APIKEY` | 101 |
| `SMG-SEC-DBURI` | 34 |
| `SMG-SEC-GITHUB` | 10 |
| `SMG-SEC-AWS` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/secretlint/secretlint.git /tmp/repro-BM-0746
smg scan /tmp/repro-BM-0746 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
