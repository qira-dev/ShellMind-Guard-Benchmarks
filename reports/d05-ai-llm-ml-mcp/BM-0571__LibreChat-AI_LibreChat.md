# Benchmark Report — `BM-0571` (`LibreChat-AI/LibreChat`)

- **Repository:** [LibreChat-AI/LibreChat](https://github.com/LibreChat-AI/LibreChat)
- **Pinned Commit:** [`7b580c48848b`](https://github.com/LibreChat-AI/LibreChat/commit/7b580c48848bfefd26d5777eb8cd1ca87f8ac9d9)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:35:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 361 |
| **Symbols Indexed** | 1,563 |
| **Graph Edges** | 940 |
| **Entry Routes** | 540 |
| **Wall-Clock Duration** | 5,897 ms (5.90 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 8 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 5 |
| `SMG-CFG-JWT-LOGIC` | 3 |
| `SMG-FE-ERR` | 2 |
| `SMG-SSRF-001` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/LibreChat-AI/LibreChat.git /tmp/repro-BM-0571
smg scan /tmp/repro-BM-0571 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
