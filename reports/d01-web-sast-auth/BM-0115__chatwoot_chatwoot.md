# Benchmark Report — `BM-0115` (`chatwoot/chatwoot`)

- **Repository:** [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot)
- **Pinned Commit:** [`c9204f1e8481`](https://github.com/chatwoot/chatwoot/commit/c9204f1e8481c1b4268f26751048e1e8c897b675)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 539 |
| **Symbols Indexed** | 4,262 |
| **Graph Edges** | 2,160 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,695 ms (2.69 s) |
| **Total Findings** | **23** |
| **Confirmed / Heuristic** | 16 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 20 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 11 |
| `SMG-AUTH-PKCE` | 4 |
| `SMG-SQLI-MASS` | 4 |
| `SMG-SQLI-001` | 3 |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/chatwoot/chatwoot.git /tmp/repro-BM-0115
smg scan /tmp/repro-BM-0115 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
