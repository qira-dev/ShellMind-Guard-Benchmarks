# Benchmark Report — `BM-0138` (`yiisoft/yii2`)

- **Repository:** [yiisoft/yii2](https://github.com/yiisoft/yii2)
- **Pinned Commit:** [`079016959d5f`](https://github.com/yiisoft/yii2/commit/079016959d5fe959cd98bade3aa70817bfa0fd58)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-42`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 172 |
| **Symbols Indexed** | 1,407 |
| **Graph Edges** | 2,337 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,458 ms (1.46 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-COOKIE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/yiisoft/yii2.git /tmp/repro-BM-0138
smg scan /tmp/repro-BM-0138 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
