# Benchmark Report — `BM-0897` (`axios/axios`)

- **Repository:** [axios/axios](https://github.com/axios/axios)
- **Pinned Commit:** [`1ac7a189c416`](https://github.com/axios/axios/commit/1ac7a189c416c7ce37a3d876e3c04c20dcc79627)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 74 |
| **Symbols Indexed** | 313 |
| **Graph Edges** | 303 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 803 ms (0.80 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-FE-ERR` | 1 |
| `SMG-FE-MSG` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/axios/axios.git /tmp/repro-BM-0897
smg scan /tmp/repro-BM-0897 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
