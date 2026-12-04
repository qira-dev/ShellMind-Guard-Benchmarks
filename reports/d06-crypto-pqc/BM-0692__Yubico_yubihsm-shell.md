# Benchmark Report — `BM-0692` (`Yubico/yubihsm-shell`)

- **Repository:** [Yubico/yubihsm-shell](https://github.com/Yubico/yubihsm-shell)
- **Pinned Commit:** [`6195c1b687aa`](https://github.com/Yubico/yubihsm-shell/commit/6195c1b687aab56308e9598a0d66941813c94ae5)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 217 |
| **Graph Edges** | 299 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 714 ms (0.71 s) |
| **Total Findings** | **40** |
| **Confirmed / Heuristic** | 0 / 40 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 39 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 39 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Yubico/yubihsm-shell.git /tmp/repro-BM-0692
smg scan /tmp/repro-BM-0692 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
