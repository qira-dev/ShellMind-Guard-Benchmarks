# Benchmark Report — `BM-0610` (`RooCodeInc/Roo-Code`)

- **Repository:** [RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)
- **Pinned Commit:** [`b867ec914575`](https://github.com/RooCodeInc/Roo-Code/commit/b867ec9145750d0ae1ff7f02d35406e9bf2a0b16)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 125 |
| **Symbols Indexed** | 670 |
| **Graph Edges** | 1,078 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,534 ms (2.53 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 0 / 24 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 24 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 24 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RooCodeInc/Roo-Code.git /tmp/repro-BM-0610
smg scan /tmp/repro-BM-0610 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
