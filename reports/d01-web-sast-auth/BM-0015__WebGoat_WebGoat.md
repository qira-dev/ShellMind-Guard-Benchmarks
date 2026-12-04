# Benchmark Report — `BM-0015` (`WebGoat/WebGoat`)

- **Repository:** [WebGoat/WebGoat](https://github.com/WebGoat/WebGoat)
- **Pinned Commit:** [`65e84bfd7f47`](https://github.com/WebGoat/WebGoat/commit/65e84bfd7f4798bee1781cd31a8da8246db4062f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-15`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:59:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 635 |
| **Symbols Indexed** | 1,833 |
| **Graph Edges** | 1,880 |
| **Entry Routes** | 260 |
| **Wall-Clock Duration** | 20,748 ms (20.75 s) |
| **Total Findings** | **50** |
| **Confirmed / Heuristic** | 23 / 27 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 23 |
| `MEDIUM` | 20 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 10 |
| `SMG-PATH-001` | 10 |
| `SMG-AUTH-001` | 6 |
| `SMG-FE-ERR` | 5 |
| `SMG-FE-STORAGE` | 4 |
| `SMG-CMDI-DESER` | 3 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-FE-MSG` | 2 |
| `SMG-IDOR-001` | 2 |
| `SMG-SSRF-001` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SQLI-001` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/WebGoat/WebGoat.git /tmp/repro-BM-0015
smg scan /tmp/repro-BM-0015 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
