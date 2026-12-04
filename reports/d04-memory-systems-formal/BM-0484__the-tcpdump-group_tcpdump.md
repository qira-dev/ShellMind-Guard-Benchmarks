# Benchmark Report — `BM-0484` (`the-tcpdump-group/tcpdump`)

- **Repository:** [the-tcpdump-group/tcpdump](https://github.com/the-tcpdump-group/tcpdump)
- **Pinned Commit:** [`10721b6c6e3f`](https://github.com/the-tcpdump-group/tcpdump/commit/10721b6c6e3f5e99347e87fccea845675a375bc3)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 256 |
| **Symbols Indexed** | 1,292 |
| **Graph Edges** | 2,562 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,760 ms (2.76 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 4 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 7 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 5 |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-INT` | 3 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/the-tcpdump-group/tcpdump.git /tmp/repro-BM-0484
smg scan /tmp/repro-BM-0484 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
