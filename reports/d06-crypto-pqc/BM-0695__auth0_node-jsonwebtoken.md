# Benchmark Report — `BM-0695` (`auth0/node-jsonwebtoken`)

- **Repository:** [auth0/node-jsonwebtoken](https://github.com/auth0/node-jsonwebtoken)
- **Pinned Commit:** [`b924272f2919`](https://github.com/auth0/node-jsonwebtoken/commit/b924272f29192e12926b5414546f7c5bfcc9579d)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 65 |
| **Symbols Indexed** | 25 |
| **Graph Edges** | 6 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 193 ms (0.19 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 0 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-JWT` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/auth0/node-jsonwebtoken.git /tmp/repro-BM-0695
smg scan /tmp/repro-BM-0695 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
