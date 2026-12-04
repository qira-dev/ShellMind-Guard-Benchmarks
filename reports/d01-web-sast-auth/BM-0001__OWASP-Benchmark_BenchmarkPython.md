# Benchmark Report — `BM-0001` (`OWASP-Benchmark/BenchmarkPython`)

- **Repository:** [OWASP-Benchmark/BenchmarkPython](https://github.com/OWASP-Benchmark/BenchmarkPython)
- **Pinned Commit:** [`f1291485808b`](https://github.com/OWASP-Benchmark/BenchmarkPython/commit/f1291485808b66e20ddb6b01b10dc71b3df8c8ba)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-01`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:55:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,258 |
| **Symbols Indexed** | 6,202 |
| **Graph Edges** | 6,507 |
| **Entry Routes** | 2,463 |
| **Wall-Clock Duration** | 5,197 ms (5.20 s) |
| **Total Findings** | **313** |
| **Confirmed / Heuristic** | 169 / 144 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 53 |
| `HIGH` | 106 |
| `MEDIUM` | 154 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 129 |
| `SMG-CFG-CRYPTO` | 37 |
| `SMG-CFG-XXE` | 28 |
| `SMG-CMDI-001` | 28 |
| `SMG-CFG-COOKIE` | 24 |
| `SMG-AI-PICKLE-RCE` | 20 |
| `SMG-CMDI-DESER` | 19 |
| `SMG-PATH-001` | 19 |
| `SMG-SSRF-REDIRECT` | 8 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP-Benchmark/BenchmarkPython.git /tmp/repro-BM-0001
smg scan /tmp/repro-BM-0001 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
