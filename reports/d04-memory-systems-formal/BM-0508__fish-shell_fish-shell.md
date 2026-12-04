# Benchmark Report — `BM-0508` (`fish-shell/fish-shell`)

- **Repository:** [fish-shell/fish-shell](https://github.com/fish-shell/fish-shell)
- **Pinned Commit:** [`be73ed4957fa`](https://github.com/fish-shell/fish-shell/commit/be73ed4957fa0f831638c58e3b35ddfccaae4ce1)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 209 |
| **Symbols Indexed** | 3,198 |
| **Graph Edges** | 6,070 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,536 ms (6.54 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 1 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fish-shell/fish-shell.git /tmp/repro-BM-0508
smg scan /tmp/repro-BM-0508 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
