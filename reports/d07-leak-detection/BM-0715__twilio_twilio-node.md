# Benchmark Report — `BM-0715` (`twilio/twilio-node`)

- **Repository:** [twilio/twilio-node](https://github.com/twilio/twilio-node)
- **Pinned Commit:** [`7866e5e43057`](https://github.com/twilio/twilio-node/commit/7866e5e43057db5b14b72a5c9ad9eddc0e199e2e)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 10 |
| **Symbols Indexed** | 71 |
| **Graph Edges** | 22 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 209 ms (0.21 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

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
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/twilio/twilio-node.git /tmp/repro-BM-0715
smg scan /tmp/repro-BM-0715 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
