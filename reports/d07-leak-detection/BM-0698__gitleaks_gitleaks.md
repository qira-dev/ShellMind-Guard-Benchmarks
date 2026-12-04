# Benchmark Report — `BM-0698` (`gitleaks/gitleaks`)

- **Repository:** [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)
- **Pinned Commit:** [`5f6ec56cfa6f`](https://github.com/gitleaks/gitleaks/commit/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-01`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 200 |
| **Symbols Indexed** | 435 |
| **Graph Edges** | 1,671 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 802 ms (0.80 s) |
| **Total Findings** | **99** |
| **Confirmed / Heuristic** | 99 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 93 |
| `HIGH` | 5 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-APIKEY` | 94 |
| `SMG-SEC-KEY` | 3 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gitleaks/gitleaks.git /tmp/repro-BM-0698
smg scan /tmp/repro-BM-0698 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
