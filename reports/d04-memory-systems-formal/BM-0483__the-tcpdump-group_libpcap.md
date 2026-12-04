# Benchmark Report — `BM-0483` (`the-tcpdump-group/libpcap`)

- **Repository:** [the-tcpdump-group/libpcap](https://github.com/the-tcpdump-group/libpcap)
- **Pinned Commit:** [`ed9ba26cc006`](https://github.com/the-tcpdump-group/libpcap/commit/ed9ba26cc006dda87f61e697dad9a26cba621a69)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 159 |
| **Symbols Indexed** | 1,173 |
| **Graph Edges** | 1,908 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,101 ms (2.10 s) |
| **Total Findings** | **54** |
| **Confirmed / Heuristic** | 27 / 27 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 22 |
| `HIGH` | 21 |
| `MEDIUM` | 11 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 18 |
| `SMG-ENG-LEAK` | 16 |
| `SMG-MEM-BOUNDS` | 14 |
| `SMG-PATH-001` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/the-tcpdump-group/libpcap.git /tmp/repro-BM-0483
smg scan /tmp/repro-BM-0483 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
