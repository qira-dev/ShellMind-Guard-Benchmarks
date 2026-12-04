# Benchmark Report — `BM-0016` (`spring-projects/spring-security`)

- **Repository:** [spring-projects/spring-security](https://github.com/spring-projects/spring-security)
- **Pinned Commit:** [`e600dcdc3767`](https://github.com/spring-projects/spring-security/commit/e600dcdc37676449a224a1471fdf77e23e20668f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:00:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,300 |
| **Symbols Indexed** | 13,467 |
| **Graph Edges** | 31,297 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 23,747 ms (23.75 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 15 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 13 |
| `HIGH` | 13 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 11 |
| `SMG-CMDI-SSTI` | 10 |
| `SMG-CFG-XXE` | 2 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/spring-projects/spring-security.git /tmp/repro-BM-0016
smg scan /tmp/repro-BM-0016 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
