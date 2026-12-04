# Benchmark Report — `BM-0555` (`chroma-core/chroma`)

- **Repository:** [chroma-core/chroma](https://github.com/chroma-core/chroma)
- **Pinned Commit:** [`de23e66316ca`](https://github.com/chroma-core/chroma/commit/de23e66316caa9edbc571427c9d9e617a8abf458)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 37 |
| **Symbols Indexed** | 444 |
| **Graph Edges** | 569 |
| **Entry Routes** | 31 |
| **Wall-Clock Duration** | 1,412 ms (1.41 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CONC-DEADLOCK` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/chroma-core/chroma.git /tmp/repro-BM-0555
smg scan /tmp/repro-BM-0555 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
