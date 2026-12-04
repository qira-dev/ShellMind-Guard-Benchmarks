# Benchmark Report — `BM-0547` (`BerriAI/litellm`)

- **Repository:** [BerriAI/litellm](https://github.com/BerriAI/litellm)
- **Pinned Commit:** [`37d94e9876d0`](https://github.com/BerriAI/litellm/commit/37d94e9876d0f5179321aecc9243d413a56c0191)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:28:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,156 |
| **Symbols Indexed** | 19,313 |
| **Graph Edges** | 25,890 |
| **Entry Routes** | 809 |
| **Wall-Clock Duration** | 41,321 ms (41.32 s) |
| **Total Findings** | **86** |
| **Confirmed / Heuristic** | 75 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 9 |
| `HIGH` | 75 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 58 |
| `SMG-CSRF-001` | 8 |
| `SMG-CFG-JWT-LOGIC` | 3 |
| `SMG-SEC-DBURI` | 3 |
| `SMG-DOS-001` | 2 |
| `SMG-RACE-001` | 2 |
| `SMG-SQLI-001` | 2 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-CMDI-DESER` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-MCP-TOOL-POISONING` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/BerriAI/litellm.git /tmp/repro-BM-0547
smg scan /tmp/repro-BM-0547 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
