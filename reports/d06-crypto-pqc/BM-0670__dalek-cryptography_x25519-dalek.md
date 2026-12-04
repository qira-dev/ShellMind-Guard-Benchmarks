# Benchmark Report — `BM-0670` (`dalek-cryptography/x25519-dalek`)

- **Repository:** [dalek-cryptography/x25519-dalek](https://github.com/dalek-cryptography/x25519-dalek)
- **Pinned Commit:** [`2ddda07333e5`](https://github.com/dalek-cryptography/x25519-dalek/commit/2ddda07333e5028698d8618428c783264ae38b40)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2 |
| **Symbols Indexed** | 28 |
| **Graph Edges** | 9 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 124 ms (0.12 s) |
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
git clone --depth 1 https://github.com/dalek-cryptography/x25519-dalek.git /tmp/repro-BM-0670
smg scan /tmp/repro-BM-0670 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
