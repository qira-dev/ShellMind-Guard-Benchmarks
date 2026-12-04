# Benchmark Report — `BM-0505` (`neovim/neovim`)

- **Repository:** [neovim/neovim](https://github.com/neovim/neovim)
- **Pinned Commit:** [`9ac77ca7017c`](https://github.com/neovim/neovim/commit/9ac77ca7017c81c54ef9107e55445da912d210ff)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 40 |
| **Symbols Indexed** | 431 |
| **Graph Edges** | 401 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 938 ms (0.94 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 9 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 9 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 14 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/neovim/neovim.git /tmp/repro-BM-0505
smg scan /tmp/repro-BM-0505 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
