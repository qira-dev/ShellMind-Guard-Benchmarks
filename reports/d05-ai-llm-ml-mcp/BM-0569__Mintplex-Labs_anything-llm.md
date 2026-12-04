# Benchmark Report — `BM-0569` (`Mintplex-Labs/anything-llm`)

- **Repository:** [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)
- **Pinned Commit:** [`b01447009150`](https://github.com/Mintplex-Labs/anything-llm/commit/b01447009150507ae0cfd1304e3492fcaf2a92d8)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 443 |
| **Symbols Indexed** | 3,462 |
| **Graph Edges** | 4,604 |
| **Entry Routes** | 321 |
| **Wall-Clock Duration** | 7,344 ms (7.34 s) |
| **Total Findings** | **43** |
| **Confirmed / Heuristic** | 28 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 28 |
| `MEDIUM` | 8 |
| `LOW` | 6 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 14 |
| `SMG-PATH-001` | 11 |
| `SMG-CFG-CORS` | 9 |
| `SMG-AUTH-001` | 4 |
| `SMG-SSRF-001` | 3 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Mintplex-Labs/anything-llm.git /tmp/repro-BM-0569
smg scan /tmp/repro-BM-0569 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
