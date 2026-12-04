# Benchmark Report — `BM-0507` (`zsh-users/zsh`)

- **Repository:** [zsh-users/zsh](https://github.com/zsh-users/zsh)
- **Pinned Commit:** [`19118de92ece`](https://github.com/zsh-users/zsh/commit/19118de92ece2ccf432361f238f13558be7d309e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 104 |
| **Symbols Indexed** | 2,777 |
| **Graph Edges** | 5,933 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,139 ms (6.14 s) |
| **Total Findings** | **333** |
| **Confirmed / Heuristic** | 217 / 116 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 213 |
| `HIGH` | 103 |
| `MEDIUM` | 17 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 300 |
| `SMG-ENG-LEAK` | 17 |
| `SMG-ENG-INT` | 10 |
| `SMG-CMDI-001` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zsh-users/zsh.git /tmp/repro-BM-0507
smg scan /tmp/repro-BM-0507 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
