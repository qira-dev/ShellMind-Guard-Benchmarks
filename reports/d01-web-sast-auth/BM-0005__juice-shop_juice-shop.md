# Benchmark Report — `BM-0005` (`juice-shop/juice-shop`)

- **Repository:** [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop)
- **Pinned Commit:** [`bbcf26970885`](https://github.com/juice-shop/juice-shop/commit/bbcf269708853b5b0456566e66f812e9104117cc)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-05`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 677 |
| **Symbols Indexed** | 1,443 |
| **Graph Edges** | 1,217 |
| **Entry Routes** | 267 |
| **Wall-Clock Duration** | 6,672 ms (6.67 s) |
| **Total Findings** | **58** |
| **Confirmed / Heuristic** | 36 / 22 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 19 |
| `MEDIUM` | 10 |
| `LOW` | 13 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 13 |
| `SMG-WEB3-REENTRANCY` | 8 |
| `SMG-CFG-IAC-CRYPTO` | 7 |
| `SMG-FE-STORAGE` | 5 |
| `SMG-DEP-001` | 4 |
| `SMG-AUTH-001` | 3 |
| `SMG-CICD-002` | 3 |
| `SMG-SEC-KEY` | 3 |
| `SMG-SQLI-NOSQL` | 3 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-RACE-001` | 2 |
| `SMG-CICD-001` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-CSRF-001` | 1 |
| `SMG-FE-404` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/juice-shop/juice-shop.git /tmp/repro-BM-0005
smg scan /tmp/repro-BM-0005 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
