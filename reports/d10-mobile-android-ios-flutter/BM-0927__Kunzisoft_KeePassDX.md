# Benchmark Report — `BM-0927` (`Kunzisoft/KeePassDX`)

- **Repository:** [Kunzisoft/KeePassDX](https://github.com/Kunzisoft/KeePassDX)
- **Pinned Commit:** [`a4b10536566e`](https://github.com/Kunzisoft/KeePassDX/commit/a4b10536566ed8d75948971073be20e730e25e33)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:25:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 365 |
| **Symbols Indexed** | 2,992 |
| **Graph Edges** | 4,006 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,879 ms (2.88 s) |
| **Total Findings** | **48** |
| **Confirmed / Heuristic** | 10 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 27 |
| `MEDIUM` | 19 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 23 |
| `SMG-MOB-IPC` | 19 |
| `SMG-ENG-INT` | 2 |
| `SMG-MOB-STORAGE` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Kunzisoft/KeePassDX.git /tmp/repro-BM-0927
smg scan /tmp/repro-BM-0927 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
