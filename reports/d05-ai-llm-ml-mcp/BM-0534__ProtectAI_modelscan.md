# Benchmark Report — `BM-0534` (`ProtectAI/modelscan`)

- **Repository:** [ProtectAI/modelscan](https://github.com/ProtectAI/modelscan)
- **Pinned Commit:** [`61fcec9c2a37`](https://github.com/ProtectAI/modelscan/commit/61fcec9c2a37c24c1fb12d84ede30fe248a364bd)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-02`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:26:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 42 |
| **Symbols Indexed** | 167 |
| **Graph Edges** | 136 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 296 ms (0.30 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 0 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 8 |
| `SMG-AI-PICKLE-MALICIOUS-OPCODE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ProtectAI/modelscan.git /tmp/repro-BM-0534
smg scan /tmp/repro-BM-0534 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
