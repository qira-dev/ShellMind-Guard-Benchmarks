# Benchmark Report — `BM-0926` (`beemdevelopment/Aegis`)

- **Repository:** [beemdevelopment/Aegis](https://github.com/beemdevelopment/Aegis)
- **Pinned Commit:** [`d5b5246efee1`](https://github.com/beemdevelopment/Aegis/commit/d5b5246efee1fa2c0cf2466e3df87a4f8b33a2f8)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:25:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 235 |
| **Symbols Indexed** | 1,608 |
| **Graph Edges** | 4,138 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,684 ms (1.68 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-MOB-IPC` | 1 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/beemdevelopment/Aegis.git /tmp/repro-BM-0926
smg scan /tmp/repro-BM-0926 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
