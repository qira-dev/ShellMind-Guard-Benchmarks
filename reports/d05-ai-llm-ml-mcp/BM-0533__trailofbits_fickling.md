# Benchmark Report — `BM-0533` (`trailofbits/fickling`)

- **Repository:** [trailofbits/fickling](https://github.com/trailofbits/fickling)
- **Pinned Commit:** [`10013b1e1bac`](https://github.com/trailofbits/fickling/commit/10013b1e1bacb7ad2f459c5d1686d0d08e36d975)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-01`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:26:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 44 |
| **Symbols Indexed** | 406 |
| **Graph Edges** | 247 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 518 ms (0.52 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 9 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 8 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 6 |
| `SMG-AI-PICKLE-RCE` | 5 |
| `SMG-AI-TORCH-PICKLE` | 4 |
| `SMG-AI-PICKLE-MALICIOUS-OPCODE` | 1 |
| `SMG-DEP-001` | 1 |
| `SMG-SEC-KEY` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/trailofbits/fickling.git /tmp/repro-BM-0533
smg scan /tmp/repro-BM-0533 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
