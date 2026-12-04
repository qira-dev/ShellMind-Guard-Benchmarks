# Benchmark Report — `BM-0559` (`mlflow/mlflow`)

- **Repository:** [mlflow/mlflow](https://github.com/mlflow/mlflow)
- **Pinned Commit:** [`b4dcbb75b4d9`](https://github.com/mlflow/mlflow/commit/b4dcbb75b4d9b1747fdfac4b042126c412c7f541)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,601 |
| **Symbols Indexed** | 10,976 |
| **Graph Edges** | 13,581 |
| **Entry Routes** | 99 |
| **Wall-Clock Duration** | 29,493 ms (29.49 s) |
| **Total Findings** | **77** |
| **Confirmed / Heuristic** | 64 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 32 |
| `MEDIUM` | 10 |
| `LOW` | 35 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-TABNAB` | 35 |
| `SMG-CRYPTO-001` | 9 |
| `SMG-CFG-CRYPTO` | 8 |
| `SMG-FE-ERR` | 8 |
| `SMG-XSS-001` | 7 |
| `SMG-PATH-001` | 2 |
| `SMG-STATE-001` | 2 |
| `SMG-API-001` | 1 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SEC-ENV` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mlflow/mlflow.git /tmp/repro-BM-0559
smg scan /tmp/repro-BM-0559 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
