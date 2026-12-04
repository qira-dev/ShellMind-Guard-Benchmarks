# Benchmark Report — `BM-0758` (`OWASP/IoTGoat`)

- **Repository:** [OWASP/IoTGoat](https://github.com/OWASP/IoTGoat)
- **Pinned Commit:** [`f67b7f961301`](https://github.com/OWASP/IoTGoat/commit/f67b7f961301d7a56b435fd7cffac73600f0c97b)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-01`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:00:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 560 |
| **Symbols Indexed** | 3,323 |
| **Graph Edges** | 4,024 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,097 ms (5.10 s) |
| **Total Findings** | **382** |
| **Confirmed / Heuristic** | 155 / 169 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 113 |
| `HIGH` | 221 |
| `MEDIUM` | 48 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 168 |
| `SMG-ENG-LEAK` | 86 |
| `SMG-HW-STACK` | 43 |
| `SMG-PATH-001` | 35 |
| `SMG-ENG-INT` | 24 |
| `SMG-HW-TYPESTATE` | 15 |
| `SMG-HW-BOUNDS` | 9 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/IoTGoat.git /tmp/repro-BM-0758
smg scan /tmp/repro-BM-0758 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
