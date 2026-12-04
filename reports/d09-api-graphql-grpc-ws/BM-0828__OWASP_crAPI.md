# Benchmark Report — `BM-0828` (`OWASP/crAPI`)

- **Repository:** [OWASP/crAPI](https://github.com/OWASP/crAPI)
- **Pinned Commit:** [`b5fc307f3e5f`](https://github.com/OWASP/crAPI/commit/b5fc307f3e5f875809b095b771108ef342a33724)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-01`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 443 |
| **Symbols Indexed** | 608 |
| **Graph Edges** | 346 |
| **Entry Routes** | 67 |
| **Wall-Clock Duration** | 2,591 ms (2.59 s) |
| **Total Findings** | **121** |
| **Confirmed / Heuristic** | 62 / 59 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 44 |
| `MEDIUM` | 60 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 43 |
| `SMG-AUTH-001` | 15 |
| `SMG-CFG-TLS` | 14 |
| `SMG-DEP-001` | 10 |
| `SMG-CFG-JWT-LOGIC` | 7 |
| `SMG-CFG-DOCKER` | 6 |
| `SMG-SEC-KEY` | 6 |
| `SMG-SEC-ENV` | 4 |
| `SMG-CFG-CORS` | 3 |
| `SMG-CFG-DEBUG` | 2 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-K8S-001` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-SSRF-001` | 2 |
| `SMG-CFG-HTTP-HOST` | 1 |
| `SMG-CSRF-001` | 1 |
| `SMG-SQLI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/crAPI.git /tmp/repro-BM-0828
smg scan /tmp/repro-BM-0828 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
