# Benchmark Report — `BM-0516` (`mikefarah/yq`)

- **Repository:** [mikefarah/yq](https://github.com/mikefarah/yq)
- **Pinned Commit:** [`e1e216a366b8`](https://github.com/mikefarah/yq/commit/e1e216a366b80f98dc8f905d56b13f2d8aad052d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 755 |
| **Graph Edges** | 2,019 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,333 ms (1.33 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 0 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mikefarah/yq.git /tmp/repro-BM-0516
smg scan /tmp/repro-BM-0516 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
