# Benchmark Report — `BM-0630` (`rustls/rustls`)

- **Repository:** [rustls/rustls](https://github.com/rustls/rustls)
- **Pinned Commit:** [`1a35084b8b47`](https://github.com/rustls/rustls/commit/1a35084b8b47ec0a5fb8b9575fcef90d8ec09059)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:46:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 305 |
| **Symbols Indexed** | 2,786 |
| **Graph Edges** | 3,519 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,256 ms (3.26 s) |
| **Total Findings** | **77** |
| **Confirmed / Heuristic** | 43 / 34 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 33 |
| `HIGH` | 10 |
| `MEDIUM` | 34 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 39 |
| `SMG-SEC-KEY` | 33 |
| `SMG-SEC-ENV` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rustls/rustls.git /tmp/repro-BM-0630
smg scan /tmp/repro-BM-0630 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
