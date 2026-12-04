# Benchmark Report — `BM-0661` (`letsencrypt/boulder`)

- **Repository:** [letsencrypt/boulder](https://github.com/letsencrypt/boulder)
- **Pinned Commit:** [`e244c9b02753`](https://github.com/letsencrypt/boulder/commit/e244c9b027532a64191520f1554432bd7a38ba67)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 57 |
| **Graph Edges** | 50 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 506 ms (0.51 s) |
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
git clone --depth 1 https://github.com/letsencrypt/boulder.git /tmp/repro-BM-0661
smg scan /tmp/repro-BM-0661 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
