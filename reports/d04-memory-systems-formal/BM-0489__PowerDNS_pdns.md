# Benchmark Report — `BM-0489` (`PowerDNS/pdns`)

- **Repository:** [PowerDNS/pdns](https://github.com/PowerDNS/pdns)
- **Pinned Commit:** [`b018089af8f7`](https://github.com/PowerDNS/pdns/commit/b018089af8f7fdd9b3cfbaa8ec5026ba597f93b1)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 767 |
| **Symbols Indexed** | 11,679 |
| **Graph Edges** | 77,399 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 29,926 ms (29.93 s) |
| **Total Findings** | **87** |
| **Confirmed / Heuristic** | 9 / 78 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 65 |
| `MEDIUM` | 20 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 47 |
| `SMG-ENG-LEAK` | 15 |
| `SMG-SSRF-001` | 9 |
| `SMG-FE-ERR` | 8 |
| `SMG-CFG-TLS` | 2 |
| `SMG-CMDI-001` | 2 |
| `SMG-DEP-001` | 2 |
| `SMG-DOS-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/PowerDNS/pdns.git /tmp/repro-BM-0489
smg scan /tmp/repro-BM-0489 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
