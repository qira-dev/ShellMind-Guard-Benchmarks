# Benchmark Report — `BM-0130` (`beego/beego`)

- **Repository:** [beego/beego](https://github.com/beego/beego)
- **Pinned Commit:** [`939cfde380bb`](https://github.com/beego/beego/commit/939cfde380bb9f15844ad633b84f037f7da21584)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-34`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 957 |
| **Graph Edges** | 1,150 |
| **Entry Routes** | 21 |
| **Wall-Clock Duration** | 979 ms (0.98 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/beego/beego.git /tmp/repro-BM-0130
smg scan /tmp/repro-BM-0130 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
