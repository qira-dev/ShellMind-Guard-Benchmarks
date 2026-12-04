# Benchmark Report — `BM-0443` (`git/git`)

- **Repository:** [git/git](https://github.com/git/git)
- **Pinned Commit:** [`566b6997dd47`](https://github.com/git/git/commit/566b6997dd4710b625c0882cf10a7443bf52d183)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:13:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 132 |
| **Symbols Indexed** | 2,570 |
| **Graph Edges** | 2,816 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,049 ms (6.05 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 3 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 13 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 10 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/git/git.git /tmp/repro-BM-0443
smg scan /tmp/repro-BM-0443 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
