# Benchmark Report — `BM-0886` (`vektah/gqlparser`)

- **Repository:** [vektah/gqlparser](https://github.com/vektah/gqlparser)
- **Pinned Commit:** [`55c32470a2cb`](https://github.com/vektah/gqlparser/commit/55c32470a2cb2471d0fdb1688658c1ac1c20e3f1)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 94 |
| **Symbols Indexed** | 156 |
| **Graph Edges** | 195 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 480 ms (0.48 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/vektah/gqlparser.git /tmp/repro-BM-0886
smg scan /tmp/repro-BM-0886 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
