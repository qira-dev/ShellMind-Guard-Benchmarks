# Benchmark Report — `BM-0024` (`OWASP/railsgoat`)

- **Repository:** [OWASP/railsgoat](https://github.com/OWASP/railsgoat)
- **Pinned Commit:** [`f5951f13089d`](https://github.com/OWASP/railsgoat/commit/f5951f13089d85c979de09e7da3c8c0fb982f94a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-24`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 124 |
| **Symbols Indexed** | 227 |
| **Graph Edges** | 155 |
| **Entry Routes** | 47 |
| **Wall-Clock Duration** | 1,326 ms (1.33 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 12 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 9 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 3 |
| `SMG-PATH-001` | 3 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-CMDI-DESER` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CICD-002` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-SQLI-001` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/railsgoat.git /tmp/repro-BM-0024
smg scan /tmp/repro-BM-0024 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
