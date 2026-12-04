# Benchmark Report — `BM-0727` (`sendgrid/sendgrid-nodejs`)

- **Repository:** [sendgrid/sendgrid-nodejs](https://github.com/sendgrid/sendgrid-nodejs)
- **Pinned Commit:** [`498e2329e87d`](https://github.com/sendgrid/sendgrid-nodejs/commit/498e2329e87d804d83f4a7b519d33fa09198d0ca)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 5 |
| **Symbols Indexed** | 13 |
| **Graph Edges** | 9 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 172 ms (0.17 s) |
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
git clone --depth 1 https://github.com/sendgrid/sendgrid-nodejs.git /tmp/repro-BM-0727
smg scan /tmp/repro-BM-0727 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
