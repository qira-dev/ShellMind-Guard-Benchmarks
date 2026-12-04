# Benchmark Report — `BM-0872` (`fullstorydev/grpcurl`)

- **Repository:** [fullstorydev/grpcurl](https://github.com/fullstorydev/grpcurl)
- **Pinned Commit:** [`f5c25e012bd4`](https://github.com/fullstorydev/grpcurl/commit/f5c25e012bd451b55444679d5457ed3dfbae53de)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 43 |
| **Symbols Indexed** | 162 |
| **Graph Edges** | 168 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 243 ms (0.24 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 0 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 6 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fullstorydev/grpcurl.git /tmp/repro-BM-0872
smg scan /tmp/repro-BM-0872 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
