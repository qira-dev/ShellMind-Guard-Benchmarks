# Benchmark Report — `BM-0073` (`casdoor/casdoor`)

- **Repository:** [casdoor/casdoor](https://github.com/casdoor/casdoor)
- **Pinned Commit:** [`fca343e7bde7`](https://github.com/casdoor/casdoor/commit/fca343e7bde73e0cedb4df31027b5e8b080249b1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 305 |
| **Symbols Indexed** | 3,100 |
| **Graph Edges** | 13,267 |
| **Entry Routes** | 103 |
| **Wall-Clock Duration** | 4,039 ms (4.04 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 15 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 9 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 7 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-CFG-TLS` | 2 |
| `SMG-HTTP-SMUGGLE` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-SMUGGLE` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-RACE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/casdoor/casdoor.git /tmp/repro-BM-0073
smg scan /tmp/repro-BM-0073 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
