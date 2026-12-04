# Benchmark Report — `BM-0712` (`bitwarden/clients`)

- **Repository:** [bitwarden/clients](https://github.com/bitwarden/clients)
- **Pinned Commit:** [`0125688a706c`](https://github.com/bitwarden/clients/commit/0125688a706c97585f6451877bb9d6b894ea8fae)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 259 |
| **Symbols Indexed** | 539 |
| **Graph Edges** | 270 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 791 ms (0.79 s) |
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
git clone --depth 1 https://github.com/bitwarden/clients.git /tmp/repro-BM-0712
smg scan /tmp/repro-BM-0712 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
