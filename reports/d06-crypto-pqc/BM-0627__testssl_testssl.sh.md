# Benchmark Report — `BM-0627` (`testssl/testssl.sh`)

- **Repository:** [testssl/testssl.sh](https://github.com/testssl/testssl.sh)
- **Pinned Commit:** [`7592b6a67452`](https://github.com/testssl/testssl.sh/commit/7592b6a67452ce25c8e28d3c0f5a23e0257d0a9d)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:45:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 37 |
| **Symbols Indexed** | 120 |
| **Graph Edges** | 142 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 394 ms (0.39 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 1 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 8 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/testssl/testssl.sh.git /tmp/repro-BM-0627
smg scan /tmp/repro-BM-0627 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
