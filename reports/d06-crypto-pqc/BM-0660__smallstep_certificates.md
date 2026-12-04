# Benchmark Report — `BM-0660` (`smallstep/certificates`)

- **Repository:** [smallstep/certificates](https://github.com/smallstep/certificates)
- **Pinned Commit:** [`0626075584ac`](https://github.com/smallstep/certificates/commit/0626075584ac8cd560bcbe542fa46135ccc18b7e)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 92 |
| **Symbols Indexed** | 1,148 |
| **Graph Edges** | 2,060 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 1,195 ms (1.20 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 5 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/smallstep/certificates.git /tmp/repro-BM-0660
smg scan /tmp/repro-BM-0660 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
