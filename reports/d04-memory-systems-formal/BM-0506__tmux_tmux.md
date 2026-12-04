# Benchmark Report — `BM-0506` (`tmux/tmux`)

- **Repository:** [tmux/tmux](https://github.com/tmux/tmux)
- **Pinned Commit:** [`11227a8264c7`](https://github.com/tmux/tmux/commit/11227a8264c72c6bcc23996aacac44ac64b9b63e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 668 |
| **Symbols Indexed** | 4,887 |
| **Graph Edges** | 14,287 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,631 ms (7.63 s) |
| **Total Findings** | **65** |
| **Confirmed / Heuristic** | 32 / 33 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 31 |
| `HIGH` | 26 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 48 |
| `SMG-ENG-LEAK` | 9 |
| `SMG-CMDI-001` | 6 |
| `SMG-ENG-INT` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tmux/tmux.git /tmp/repro-BM-0506
smg scan /tmp/repro-BM-0506 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
