# Benchmark Report — `BM-0757` (`googleapis/google-auth-library-python`)

- **Repository:** [googleapis/google-auth-library-python](https://github.com/googleapis/google-auth-library-python)
- **Pinned Commit:** [`2ea24b034367`](https://github.com/googleapis/google-auth-library-python/commit/2ea24b03436765fa3cf279ce148482ff6332136b)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:00:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 60 |
| **Symbols Indexed** | 620 |
| **Graph Edges** | 378 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 784 ms (0.78 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/googleapis/google-auth-library-python.git /tmp/repro-BM-0757
smg scan /tmp/repro-BM-0757 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
