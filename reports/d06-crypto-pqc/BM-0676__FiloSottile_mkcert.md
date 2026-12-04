# Benchmark Report — `BM-0676` (`FiloSottile/mkcert`)

- **Repository:** [FiloSottile/mkcert](https://github.com/FiloSottile/mkcert)
- **Pinned Commit:** [`1c1dc4ed27ed`](https://github.com/FiloSottile/mkcert/commit/1c1dc4ed27ed5936046b6398d39cab4d657a2d8e)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 12 |
| **Symbols Indexed** | 45 |
| **Graph Edges** | 95 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 198 ms (0.20 s) |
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
git clone --depth 1 https://github.com/FiloSottile/mkcert.git /tmp/repro-BM-0676
smg scan /tmp/repro-BM-0676 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
