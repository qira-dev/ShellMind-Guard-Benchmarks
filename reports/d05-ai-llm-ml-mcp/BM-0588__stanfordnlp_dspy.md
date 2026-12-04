# Benchmark Report — `BM-0588` (`stanfordnlp/dspy`)

- **Repository:** [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)
- **Pinned Commit:** [`e014d6766b38`](https://github.com/stanfordnlp/dspy/commit/e014d6766b38919b7c1c8717d8d6e7dd0b2c0840)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 271 |
| **Symbols Indexed** | 3,984 |
| **Graph Edges** | 4,858 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,819 ms (5.82 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 10 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 7 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 4 |
| `SMG-CFG-XXE` | 2 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/stanfordnlp/dspy.git /tmp/repro-BM-0588
smg scan /tmp/repro-BM-0588 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
