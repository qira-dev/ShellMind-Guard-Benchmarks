# Benchmark Report — `BM-0129` (`gofiber/contrib`)

- **Repository:** [gofiber/contrib](https://github.com/gofiber/contrib)
- **Pinned Commit:** [`f8452db00f11`](https://github.com/gofiber/contrib/commit/f8452db00f1102b1667b7c75ec8c52d3627a2e55)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-33`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 191 |
| **Symbols Indexed** | 899 |
| **Graph Edges** | 1,288 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 2,025 ms (2.02 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gofiber/contrib.git /tmp/repro-BM-0129
smg scan /tmp/repro-BM-0129 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
