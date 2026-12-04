# Benchmark Report — `BM-0021` (`digininja/DVWA`)

- **Repository:** [digininja/DVWA](https://github.com/digininja/DVWA)
- **Pinned Commit:** [`502ac150ce37`](https://github.com/digininja/DVWA/commit/502ac150ce37c20ca6e04cab7c5ca959f315f2d0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-21`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 195 |
| **Symbols Indexed** | 293 |
| **Graph Edges** | 258 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 732 ms (0.73 s) |
| **Total Findings** | **45** |
| **Confirmed / Heuristic** | 41 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 22 |
| `HIGH` | 16 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SQLI-001` | 12 |
| `SMG-CMDI-001` | 10 |
| `SMG-PATH-001` | 8 |
| `SMG-CRYPTO-001` | 5 |
| `SMG-CICD-002` | 4 |
| `SMG-CFG-COOKIE` | 2 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/digininja/DVWA.git /tmp/repro-BM-0021
smg scan /tmp/repro-BM-0021 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
