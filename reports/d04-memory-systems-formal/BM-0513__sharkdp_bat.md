# Benchmark Report — `BM-0513` (`sharkdp/bat`)

- **Repository:** [sharkdp/bat](https://github.com/sharkdp/bat)
- **Pinned Commit:** [`384e66677865`](https://github.com/sharkdp/bat/commit/384e666778651a82d18f896698b2983ecdcf054a)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 94 |
| **Symbols Indexed** | 396 |
| **Graph Edges** | 407 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,296 ms (1.30 s) |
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
git clone --depth 1 https://github.com/sharkdp/bat.git /tmp/repro-BM-0513
smg scan /tmp/repro-BM-0513 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
