# Benchmark Report — `BM-0510` (`alacritty/alacritty`)

- **Repository:** [alacritty/alacritty](https://github.com/alacritty/alacritty)
- **Pinned Commit:** [`e6b67c3ab147`](https://github.com/alacritty/alacritty/commit/e6b67c3ab1470bc42370d561e63c9e7f1ab549dc)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 24 |
| **Symbols Indexed** | 427 |
| **Graph Edges** | 465 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,220 ms (1.22 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/alacritty/alacritty.git /tmp/repro-BM-0510
smg scan /tmp/repro-BM-0510 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
