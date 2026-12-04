# Benchmark Report — `BM-0618` (`NVIDIA-NeMo/Guardrails`)

- **Repository:** [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)
- **Pinned Commit:** [`b3d01089745d`](https://github.com/NVIDIA-NeMo/Guardrails/commit/b3d01089745d7f836480c8909680a434419e6c34)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 524 |
| **Symbols Indexed** | 2,848 |
| **Graph Edges** | 3,127 |
| **Entry Routes** | 22 |
| **Wall-Clock Duration** | 3,810 ms (3.81 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 6 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-REMOTE-CODE` | 2 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-AI-001` | 1 |
| `SMG-CFG-TLS` | 1 |
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/NVIDIA-NeMo/Guardrails.git /tmp/repro-BM-0618
smg scan /tmp/repro-BM-0618 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
