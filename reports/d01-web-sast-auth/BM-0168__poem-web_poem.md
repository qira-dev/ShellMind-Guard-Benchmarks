# Benchmark Report — `BM-0168` (`poem-web/poem`)

- **Repository:** [poem-web/poem](https://github.com/poem-web/poem)
- **Pinned Commit:** [`eddf79972895`](https://github.com/poem-web/poem/commit/eddf799728955fa183835ebadd5b834b9ad903d3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 121 |
| **Symbols Indexed** | 1,024 |
| **Graph Edges** | 953 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,841 ms (1.84 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-ENV` | 1 |
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/poem-web/poem.git /tmp/repro-BM-0168
smg scan /tmp/repro-BM-0168 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
