# Benchmark Report — `BM-0612` (`agno-agi/agno`)

- **Repository:** [agno-agi/agno](https://github.com/agno-agi/agno)
- **Pinned Commit:** [`6b8330b6f65e`](https://github.com/agno-agi/agno/commit/6b8330b6f65efb7cd5e44f5ca369ef6b68aa947c)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:42:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,234 |
| **Symbols Indexed** | 17,608 |
| **Graph Edges** | 20,300 |
| **Entry Routes** | 234 |
| **Wall-Clock Duration** | 40,781 ms (40.78 s) |
| **Total Findings** | **31** |
| **Confirmed / Heuristic** | 17 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 25 |
| `MEDIUM` | 1 |
| `LOW` | 2 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 10 |
| `SMG-AUTH-001` | 4 |
| `SMG-CRYPTO-001` | 4 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-TLS` | 2 |
| `SMG-CFG-XXE` | 2 |
| `SMG-AI-PICKLE-RCE` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CMDI-DESER` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-RACE-001` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/agno-agi/agno.git /tmp/repro-BM-0612
smg scan /tmp/repro-BM-0612 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
