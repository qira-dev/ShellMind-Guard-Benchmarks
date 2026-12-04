# Benchmark Report — `BM-0135` (`filebrowser/filebrowser`)

- **Repository:** [filebrowser/filebrowser](https://github.com/filebrowser/filebrowser)
- **Pinned Commit:** [`833d908884d5`](https://github.com/filebrowser/filebrowser/commit/833d908884d5c801f30f5c098d7977177eb3a36b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-39`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 136 |
| **Graph Edges** | 153 |
| **Entry Routes** | 31 |
| **Wall-Clock Duration** | 2,032 ms (2.03 s) |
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
git clone --depth 1 https://github.com/filebrowser/filebrowser.git /tmp/repro-BM-0135
smg scan /tmp/repro-BM-0135 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
