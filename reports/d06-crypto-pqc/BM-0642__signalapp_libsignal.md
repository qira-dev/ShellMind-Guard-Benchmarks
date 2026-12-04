# Benchmark Report — `BM-0642` (`signalapp/libsignal`)

- **Repository:** [signalapp/libsignal](https://github.com/signalapp/libsignal)
- **Pinned Commit:** [`d61274700dfd`](https://github.com/signalapp/libsignal/commit/d61274700dfd1fb67326f6d6526253c1a1e38328)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 564 |
| **Graph Edges** | 622 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 764 ms (0.76 s) |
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
git clone --depth 1 https://github.com/signalapp/libsignal.git /tmp/repro-BM-0642
smg scan /tmp/repro-BM-0642 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
