# Benchmark Report — `BM-0728` (`mailgun/mailgun-go`)

- **Repository:** [mailgun/mailgun-go](https://github.com/mailgun/mailgun-go)
- **Pinned Commit:** [`a41768b05dd8`](https://github.com/mailgun/mailgun-go/commit/a41768b05dd801935e3985d4be388d7465c2c8a3)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 814 |
| **Graph Edges** | 1,733 |
| **Entry Routes** | 140 |
| **Wall-Clock Duration** | 4,326 ms (4.33 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mailgun/mailgun-go.git /tmp/repro-BM-0728
smg scan /tmp/repro-BM-0728 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
