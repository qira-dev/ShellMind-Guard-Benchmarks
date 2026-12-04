# Benchmark Report — `BM-0020` (`rwf2/Rocket`)

- **Repository:** [rwf2/Rocket](https://github.com/rwf2/Rocket)
- **Pinned Commit:** [`0ca096f705d6`](https://github.com/rwf2/Rocket/commit/0ca096f705d60082593a3e9b035d8c2a92595ca0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 566 |
| **Symbols Indexed** | 3,639 |
| **Graph Edges** | 3,628 |
| **Entry Routes** | 377 |
| **Wall-Clock Duration** | 10,033 ms (10.03 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 7 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 7 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |
| `SMG-AUTH-001` | 3 |
| `SMG-MEM-BOUNDS` | 2 |
| `SMG-CFG-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rwf2/Rocket.git /tmp/repro-BM-0020
smg scan /tmp/repro-BM-0020 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
