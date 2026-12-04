# Benchmark Report — `BM-0652` (`tink-crypto/tink-go`)

- **Repository:** [tink-crypto/tink-go](https://github.com/tink-crypto/tink-go)
- **Pinned Commit:** [`f9e7db557313`](https://github.com/tink-crypto/tink-go/commit/f9e7db557313b2b815cbf93098f5dc80533e10ad)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 156 |
| **Symbols Indexed** | 1,146 |
| **Graph Edges** | 3,209 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,446 ms (1.45 s) |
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
git clone --depth 1 https://github.com/tink-crypto/tink-go.git /tmp/repro-BM-0652
smg scan /tmp/repro-BM-0652 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
