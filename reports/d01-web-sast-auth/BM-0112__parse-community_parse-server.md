# Benchmark Report — `BM-0112` (`parse-community/parse-server`)

- **Repository:** [parse-community/parse-server](https://github.com/parse-community/parse-server)
- **Pinned Commit:** [`3e5b31f02b38`](https://github.com/parse-community/parse-server/commit/3e5b31f02b3872349db806d254e4ed65f7fc9813)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 173 |
| **Graph Edges** | 190 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 428 ms (0.43 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-PROTO` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/parse-community/parse-server.git /tmp/repro-BM-0112
smg scan /tmp/repro-BM-0112 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
