# Benchmark Report — `BM-0689` (`google/go-tpm`)

- **Repository:** [google/go-tpm](https://github.com/google/go-tpm)
- **Pinned Commit:** [`c395998989d7`](https://github.com/google/go-tpm/commit/c395998989d76dcb7ed4af1d09be587ed130fe22)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 48 |
| **Symbols Indexed** | 740 |
| **Graph Edges** | 1,339 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 840 ms (0.84 s) |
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
git clone --depth 1 https://github.com/google/go-tpm.git /tmp/repro-BM-0689
smg scan /tmp/repro-BM-0689 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
