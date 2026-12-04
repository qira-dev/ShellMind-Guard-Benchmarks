# Benchmark Report — `BM-0563` (`keras-team/keras`)

- **Repository:** [keras-team/keras](https://github.com/keras-team/keras)
- **Pinned Commit:** [`6ebefb14d80e`](https://github.com/keras-team/keras/commit/6ebefb14d80e6cfde4d1de3957a6649973219413)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 8 |
| **Symbols Indexed** | 154 |
| **Graph Edges** | 169 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 674 ms (0.67 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 1 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 4 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/keras-team/keras.git /tmp/repro-BM-0563
smg scan /tmp/repro-BM-0563 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
