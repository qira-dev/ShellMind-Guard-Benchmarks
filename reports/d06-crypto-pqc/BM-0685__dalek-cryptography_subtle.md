# Benchmark Report — `BM-0685` (`dalek-cryptography/subtle`)

- **Repository:** [dalek-cryptography/subtle](https://github.com/dalek-cryptography/subtle)
- **Pinned Commit:** [`369e7463e859`](https://github.com/dalek-cryptography/subtle/commit/369e7463e85921377a5f2df80aabcbbc6d57a930)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1 |
| **Symbols Indexed** | 41 |
| **Graph Edges** | 35 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 195 ms (0.20 s) |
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
git clone --depth 1 https://github.com/dalek-cryptography/subtle.git /tmp/repro-BM-0685
smg scan /tmp/repro-BM-0685 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
