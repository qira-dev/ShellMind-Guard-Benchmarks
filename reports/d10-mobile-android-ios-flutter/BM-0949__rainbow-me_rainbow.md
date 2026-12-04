# Benchmark Report — `BM-0949` (`rainbow-me/rainbow`)

- **Repository:** [rainbow-me/rainbow](https://github.com/rainbow-me/rainbow)
- **Pinned Commit:** [`e5ee9401402a`](https://github.com/rainbow-me/rainbow/commit/e5ee9401402a7bbd81c847753f9d3bcac44d8411)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 133 |
| **Graph Edges** | 111 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 359 ms (0.36 s) |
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
git clone --depth 1 https://github.com/rainbow-me/rainbow.git /tmp/repro-BM-0949
smg scan /tmp/repro-BM-0949 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
