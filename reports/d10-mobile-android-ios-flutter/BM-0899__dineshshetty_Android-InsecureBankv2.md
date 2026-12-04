# Benchmark Report — `BM-0899` (`dineshshetty/Android-InsecureBankv2`)

- **Repository:** [dineshshetty/Android-InsecureBankv2](https://github.com/dineshshetty/Android-InsecureBankv2)
- **Pinned Commit:** [`3c8cc3a3ce45`](https://github.com/dineshshetty/Android-InsecureBankv2/commit/3c8cc3a3ce45ed56d0f58f236b541b41f992e51f)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 44 |
| **Symbols Indexed** | 107 |
| **Graph Edges** | 46 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 312 ms (0.31 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 18 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 10 |
| `MEDIUM` | 13 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 8 |
| `SMG-MOB-STORAGE` | 7 |
| `SMG-DEP-001` | 5 |
| `SMG-AUTH-001` | 2 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-RACE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dineshshetty/Android-InsecureBankv2.git /tmp/repro-BM-0899
smg scan /tmp/repro-BM-0899 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
