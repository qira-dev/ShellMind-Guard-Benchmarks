# Benchmark Report — `BM-0527` (`hyperium/h3`)

- **Repository:** [hyperium/h3](https://github.com/hyperium/h3)
- **Pinned Commit:** [`84856726b074`](https://github.com/hyperium/h3/commit/84856726b074ce7711b8c2c610bfdecf22a22e55)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 51 |
| **Symbols Indexed** | 506 |
| **Graph Edges** | 494 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 704 ms (0.70 s) |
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
git clone --depth 1 https://github.com/hyperium/h3.git /tmp/repro-BM-0527
smg scan /tmp/repro-BM-0527 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
