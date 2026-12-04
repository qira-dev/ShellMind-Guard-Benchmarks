# Benchmark Report — `BM-0553` (`FlowiseAI/Flowise`)

- **Repository:** [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise)
- **Pinned Commit:** [`9291856d1ea4`](https://github.com/FlowiseAI/Flowise/commit/9291856d1ea4a4ceea9f8fef8ce14f4f6c81e8eb)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:31:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 567 |
| **Symbols Indexed** | 1,888 |
| **Graph Edges** | 1,995 |
| **Entry Routes** | 173 |
| **Wall-Clock Duration** | 2,852 ms (2.85 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 13 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 15 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-PATH-001` | 5 |
| `SMG-SSRF-001` | 4 |
| `SMG-CFG-TLS` | 3 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CFG-JWT-LOGIC` | 1 |
| `SMG-CFG-PROTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FlowiseAI/Flowise.git /tmp/repro-BM-0553
smg scan /tmp/repro-BM-0553 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
