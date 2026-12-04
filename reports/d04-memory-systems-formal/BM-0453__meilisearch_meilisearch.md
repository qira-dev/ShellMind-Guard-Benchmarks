# Benchmark Report — `BM-0453` (`meilisearch/meilisearch`)

- **Repository:** [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)
- **Pinned Commit:** [`94a613c7958f`](https://github.com/meilisearch/meilisearch/commit/94a613c7958f3da90495a2950772392cd77ca247)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:15:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 76 |
| **Symbols Indexed** | 824 |
| **Graph Edges** | 720 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,189 ms (3.19 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/meilisearch/meilisearch.git /tmp/repro-BM-0453
smg scan /tmp/repro-BM-0453 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
