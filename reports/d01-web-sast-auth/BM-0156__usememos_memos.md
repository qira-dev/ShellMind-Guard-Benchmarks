# Benchmark Report — `BM-0156` (`usememos/memos`)

- **Repository:** [usememos/memos](https://github.com/usememos/memos)
- **Pinned Commit:** [`a05e7cc30210`](https://github.com/usememos/memos/commit/a05e7cc30210d53e2f3ad483ab74736ddc601ee8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 0 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 52 ms (0.05 s) |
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
git clone --depth 1 https://github.com/usememos/memos.git /tmp/repro-BM-0156
smg scan /tmp/repro-BM-0156 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
