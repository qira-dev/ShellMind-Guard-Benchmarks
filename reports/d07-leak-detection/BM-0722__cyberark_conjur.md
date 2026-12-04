# Benchmark Report — `BM-0722` (`cyberark/conjur`)

- **Repository:** [cyberark/conjur](https://github.com/cyberark/conjur)
- **Pinned Commit:** [`bfc444df74b7`](https://github.com/cyberark/conjur/commit/bfc444df74b7588d23b0ab8d4070e0b12e47ce80)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 119 |
| **Symbols Indexed** | 768 |
| **Graph Edges** | 608 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 746 ms (0.75 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-001` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cyberark/conjur.git /tmp/repro-BM-0722
smg scan /tmp/repro-BM-0722 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
