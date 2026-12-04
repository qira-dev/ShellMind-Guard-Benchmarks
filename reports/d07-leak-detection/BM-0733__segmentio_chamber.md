# Benchmark Report — `BM-0733` (`segmentio/chamber`)

- **Repository:** [segmentio/chamber](https://github.com/segmentio/chamber)
- **Pinned Commit:** [`5f93f5f35774`](https://github.com/segmentio/chamber/commit/5f93f5f357740686db56a037935b4dfd9805ca57)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 8 |
| **Symbols Indexed** | 112 |
| **Graph Edges** | 147 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 250 ms (0.25 s) |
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
git clone --depth 1 https://github.com/segmentio/chamber.git /tmp/repro-BM-0733
smg scan /tmp/repro-BM-0733 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
