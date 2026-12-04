# Benchmark Report — `BM-0095` (`adeyosemanputra/pygoat`)

- **Repository:** [adeyosemanputra/pygoat](https://github.com/adeyosemanputra/pygoat)
- **Pinned Commit:** [`2aa4cc14f251`](https://github.com/adeyosemanputra/pygoat/commit/2aa4cc14f251e4a780e94e200aed6b36a5b15c21)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-35`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 204 |
| **Symbols Indexed** | 594 |
| **Graph Edges** | 323 |
| **Entry Routes** | 209 |
| **Wall-Clock Duration** | 870 ms (0.87 s) |
| **Total Findings** | **115** |
| **Confirmed / Heuristic** | 58 / 57 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 17 |
| `HIGH` | 45 |
| `MEDIUM` | 52 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 34 |
| `SMG-CFG-DOCKER` | 28 |
| `SMG-CFG-DEBUG` | 22 |
| `SMG-AUTH-001` | 4 |
| `SMG-CFG-CRYPTO` | 4 |
| `SMG-CSRF-001` | 3 |
| `SMG-SEC-STRIPE` | 3 |
| `SMG-AI-PICKLE-RCE` | 2 |
| `SMG-CMDI-001` | 2 |
| `SMG-CMDI-DESER` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-CFG-HTTP-HOST` | 1 |
| `SMG-CICD-002` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-RACE-001` | 1 |
| `SMG-SEC-AWS` | 1 |
| `SMG-SEC-DBURI` | 1 |
| `SMG-SQLI-001` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/adeyosemanputra/pygoat.git /tmp/repro-BM-0095
smg scan /tmp/repro-BM-0095 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
