# Benchmark Report — `BM-0716` (`slackapi/node-slack-sdk`)

- **Repository:** [slackapi/node-slack-sdk](https://github.com/slackapi/node-slack-sdk)
- **Pinned Commit:** [`c0f9d60f50b2`](https://github.com/slackapi/node-slack-sdk/commit/c0f9d60f50b216bb209b75bfcd601a23d75c8d15)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 439 |
| **Symbols Indexed** | 70 |
| **Graph Edges** | 58 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,539 ms (1.54 s) |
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
git clone --depth 1 https://github.com/slackapi/node-slack-sdk.git /tmp/repro-BM-0716
smg scan /tmp/repro-BM-0716 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
