# Benchmark Report — `BM-0165` (`oauth2-proxy/oauth2-proxy`)

- **Repository:** [oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy)
- **Pinned Commit:** [`b5f2ba9ef4e5`](https://github.com/oauth2-proxy/oauth2-proxy/commit/b5f2ba9ef4e590d28caa256255647e1d438b49aa)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 50 |
| **Symbols Indexed** | 325 |
| **Graph Edges** | 353 |
| **Entry Routes** | 18 |
| **Wall-Clock Duration** | 483 ms (0.48 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 3 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-DBURI` | 3 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/oauth2-proxy/oauth2-proxy.git /tmp/repro-BM-0165
smg scan /tmp/repro-BM-0165 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
