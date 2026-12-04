# Benchmark Report — `BM-0006` (`OWASP/NodeGoat`)

- **Repository:** [OWASP/NodeGoat](https://github.com/OWASP/NodeGoat)
- **Pinned Commit:** [`c5cb68a7084e`](https://github.com/OWASP/NodeGoat/commit/c5cb68a7084e4ae7dcc60e6a98768720a81841e8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-06`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 61 |
| **Symbols Indexed** | 56 |
| **Graph Edges** | 13 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 684 ms (0.68 s) |
| **Total Findings** | **23** |
| **Confirmed / Heuristic** | 7 / 16 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 13 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 15 |
| `SMG-CMDI-001` | 3 |
| `SMG-DOS-001` | 1 |
| `SMG-HTTP-SMUGGLE` | 1 |
| `SMG-SEC-KEY` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/NodeGoat.git /tmp/repro-BM-0006
smg scan /tmp/repro-BM-0006 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
