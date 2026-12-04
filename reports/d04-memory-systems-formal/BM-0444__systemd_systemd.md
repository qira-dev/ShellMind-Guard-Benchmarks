# Benchmark Report — `BM-0444` (`systemd/systemd`)

- **Repository:** [systemd/systemd](https://github.com/systemd/systemd)
- **Pinned Commit:** [`ce5bbb1dcd2b`](https://github.com/systemd/systemd/commit/ce5bbb1dcd2b6204c9aba8bad0a20df876fab051)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:13:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 469 |
| **Symbols Indexed** | 5,530 |
| **Graph Edges** | 10,468 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 12,336 ms (12.34 s) |
| **Total Findings** | **72** |
| **Confirmed / Heuristic** | 20 / 52 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 18 |
| `HIGH` | 26 |
| `MEDIUM` | 28 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 34 |
| `SMG-ENG-LEAK` | 30 |
| `SMG-ENG-INT` | 7 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/systemd/systemd.git /tmp/repro-BM-0444
smg scan /tmp/repro-BM-0444 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
