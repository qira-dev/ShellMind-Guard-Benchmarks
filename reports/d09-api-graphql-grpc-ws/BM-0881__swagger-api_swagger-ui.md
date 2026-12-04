# Benchmark Report — `BM-0881` (`swagger-api/swagger-ui`)

- **Repository:** [swagger-api/swagger-ui](https://github.com/swagger-api/swagger-ui)
- **Pinned Commit:** [`3ff8bf610f65`](https://github.com/swagger-api/swagger-ui/commit/3ff8bf610f65834bae5df80c2d15c555b229314d)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 508 |
| **Symbols Indexed** | 1,024 |
| **Graph Edges** | 666 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,519 ms (1.52 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 20 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 21 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-TABNAB` | 17 |
| `SMG-FE-ERR` | 4 |
| `SMG-XSS-001` | 2 |
| `SMG-FE-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/swagger-api/swagger-ui.git /tmp/repro-BM-0881
smg scan /tmp/repro-BM-0881 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
