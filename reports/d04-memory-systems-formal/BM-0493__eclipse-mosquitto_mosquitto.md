# Benchmark Report — `BM-0493` (`eclipse-mosquitto/mosquitto`)

- **Repository:** [eclipse-mosquitto/mosquitto](https://github.com/eclipse-mosquitto/mosquitto)
- **Pinned Commit:** [`6e68a2bd405b`](https://github.com/eclipse-mosquitto/mosquitto/commit/6e68a2bd405bd8c87313e865ada9c954ded7ca32)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:21:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 92 |
| **Symbols Indexed** | 636 |
| **Graph Edges** | 1,067 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,400 ms (1.40 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 3 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-CFG-CORS` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/eclipse-mosquitto/mosquitto.git /tmp/repro-BM-0493
smg scan /tmp/repro-BM-0493 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
