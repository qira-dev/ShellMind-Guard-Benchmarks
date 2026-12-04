# Benchmark Report — `BM-0450` (`astral-sh/ruff`)

- **Repository:** [astral-sh/ruff](https://github.com/astral-sh/ruff)
- **Pinned Commit:** [`7ba802810334`](https://github.com/astral-sh/ruff/commit/7ba802810334d4bcad1737ae5c4823dcc2d8b721)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:14:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,021 |
| **Symbols Indexed** | 4,884 |
| **Graph Edges** | 6,001 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,736 ms (6.74 s) |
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
git clone --depth 1 https://github.com/astral-sh/ruff.git /tmp/repro-BM-0450
smg scan /tmp/repro-BM-0450 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
