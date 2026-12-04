# Benchmark Report — `BM-0002` (`we45/Vulnerable-Flask-App`)

- **Repository:** [we45/Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App)
- **Pinned Commit:** [`b6a4f97afd46`](https://github.com/we45/Vulnerable-Flask-App/commit/b6a4f97afd466e83e1f60781494252dec1c37039)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:55:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 9 |
| **Symbols Indexed** | 30 |
| **Graph Edges** | 16 |
| **Entry Routes** | 11 |
| **Wall-Clock Duration** | 204 ms (0.20 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 8 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 6 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 6 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-CFG-JWT-LOGIC` | 1 |
| `SMG-CICD-002` | 1 |
| `SMG-CMDI-DESER` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-SQLI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/we45/Vulnerable-Flask-App.git /tmp/repro-BM-0002
smg scan /tmp/repro-BM-0002 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
