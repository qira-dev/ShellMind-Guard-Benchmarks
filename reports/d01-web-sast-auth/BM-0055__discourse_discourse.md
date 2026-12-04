# Benchmark Report — `BM-0055` (`discourse/discourse`)

- **Repository:** [discourse/discourse](https://github.com/discourse/discourse)
- **Pinned Commit:** [`f35705ef9c92`](https://github.com/discourse/discourse/commit/f35705ef9c92c335241cbf86b57073a2e1ac69b1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 188 |
| **Symbols Indexed** | 1,734 |
| **Graph Edges** | 2,740 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,774 ms (2.77 s) |
| **Total Findings** | **134** |
| **Confirmed / Heuristic** | 120 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 129 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 95 |
| `SMG-SSRF-REDIRECT` | 16 |
| `SMG-PATH-001` | 13 |
| `SMG-SQLI-001` | 5 |
| `SMG-SQLI-MASS` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/discourse/discourse.git /tmp/repro-BM-0055
smg scan /tmp/repro-BM-0055 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
