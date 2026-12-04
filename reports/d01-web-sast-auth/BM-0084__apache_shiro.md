# Benchmark Report — `BM-0084` (`apache/shiro`)

- **Repository:** [apache/shiro](https://github.com/apache/shiro)
- **Pinned Commit:** [`1314313bb60f`](https://github.com/apache/shiro/commit/1314313bb60f33536e2c6a57ebba36829739fa2b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 347 |
| **Symbols Indexed** | 1,753 |
| **Graph Edges** | 2,668 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,230 ms (1.23 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/shiro.git /tmp/repro-BM-0084
smg scan /tmp/repro-BM-0084 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
