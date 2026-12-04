# Benchmark Report — `BM-0542` (`open-webui/open-webui`)

- **Repository:** [open-webui/open-webui](https://github.com/open-webui/open-webui)
- **Pinned Commit:** [`926f826eaef6`](https://github.com/open-webui/open-webui/commit/926f826eaef6179c092a936eede6c7363e425975)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:27:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 343 |
| **Symbols Indexed** | 4,970 |
| **Graph Edges** | 4,937 |
| **Entry Routes** | 658 |
| **Wall-Clock Duration** | 9,751 ms (9.75 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 10 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 10 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 5 |
| `SMG-CSRF-001` | 4 |
| `SMG-CFG-JWT-LOGIC` | 3 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CICD-001` | 1 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/open-webui/open-webui.git /tmp/repro-BM-0542
smg scan /tmp/repro-BM-0542 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
