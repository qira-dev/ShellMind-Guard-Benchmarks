# Benchmark Report — `BM-0511` (`wezterm/wezterm`)

- **Repository:** [wezterm/wezterm](https://github.com/wezterm/wezterm)
- **Pinned Commit:** [`a8bf87e5bcb1`](https://github.com/wezterm/wezterm/commit/a8bf87e5bcb1135161cb7a86d4e1451ce5c61f38)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 261 |
| **Graph Edges** | 295 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 587 ms (0.59 s) |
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
git clone --depth 1 https://github.com/wezterm/wezterm.git /tmp/repro-BM-0511
smg scan /tmp/repro-BM-0511 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
