# Benchmark Report — `BM-0831` (`roottusk/vapi`)

- **Repository:** [roottusk/vapi](https://github.com/roottusk/vapi)
- **Pinned Commit:** [`67152695b0ac`](https://github.com/roottusk/vapi/commit/67152695b0acf13dd424905729080fbc80d5a593)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-04`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 123 |
| **Symbols Indexed** | 106 |
| **Graph Edges** | 23 |
| **Entry Routes** | 35 |
| **Wall-Clock Duration** | 703 ms (0.70 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 5 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 7 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 4 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-SEC-ENV` | 1 |
| `SMG-SQLI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/roottusk/vapi.git /tmp/repro-BM-0831
smg scan /tmp/repro-BM-0831 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
