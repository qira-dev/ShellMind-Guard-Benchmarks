# Benchmark Report — `BM-0611` (`Aider-AI/aider`)

- **Repository:** [Aider-AI/aider](https://github.com/Aider-AI/aider)
- **Pinned Commit:** [`5dc9490bb35f`](https://github.com/Aider-AI/aider/commit/5dc9490bb35f9729ef2c95d00a19ccd30c26339c)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:42:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 111 |
| **Symbols Indexed** | 719 |
| **Graph Edges** | 766 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,372 ms (1.37 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 4 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Aider-AI/aider.git /tmp/repro-BM-0611
smg scan /tmp/repro-BM-0611 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
