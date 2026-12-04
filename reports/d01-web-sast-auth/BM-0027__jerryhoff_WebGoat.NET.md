# Benchmark Report — `BM-0027` (`jerryhoff/WebGoat.NET`)

- **Repository:** [jerryhoff/WebGoat.NET](https://github.com/jerryhoff/WebGoat.NET)
- **Pinned Commit:** [`1c6cab19f902`](https://github.com/jerryhoff/WebGoat.NET/commit/1c6cab19f9029673cd98ba8624bf9cc91d04bae9)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-27`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 169 |
| **Symbols Indexed** | 330 |
| **Graph Edges** | 233 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 985 ms (0.98 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-XXE` | 2 |
| `SMG-CMDI-DESER` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jerryhoff/WebGoat.NET.git /tmp/repro-BM-0027
smg scan /tmp/repro-BM-0027 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
