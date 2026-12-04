# Benchmark Report — `BM-0914` (`AntennaPod/AntennaPod`)

- **Repository:** [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod)
- **Pinned Commit:** [`08d5fba29907`](https://github.com/AntennaPod/AntennaPod/commit/08d5fba29907fdbe2f39e27afaa5b7b5873604a9)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 261 |
| **Symbols Indexed** | 1,619 |
| **Graph Edges** | 3,069 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,678 ms (1.68 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 12 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 10 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 9 |
| `SMG-MOB-TLS` | 3 |
| `SMG-MOB-STORAGE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/AntennaPod/AntennaPod.git /tmp/repro-BM-0914
smg scan /tmp/repro-BM-0914 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
