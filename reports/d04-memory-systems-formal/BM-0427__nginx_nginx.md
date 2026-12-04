# Benchmark Report — `BM-0427` (`nginx/nginx`)

- **Repository:** [nginx/nginx](https://github.com/nginx/nginx)
- **Pinned Commit:** [`e76b6746c92d`](https://github.com/nginx/nginx/commit/e76b6746c92d8b1167f361977032d123f8f92393)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:09:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 430 |
| **Symbols Indexed** | 3,409 |
| **Graph Edges** | 3,401 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,316 ms (8.32 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 6 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 6 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 5 |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-INT` | 3 |
| `SMG-CMDI-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nginx/nginx.git /tmp/repro-BM-0427
smg scan /tmp/repro-BM-0427 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
