# Benchmark Report — `BM-0793` (`cesanta/mongoose`)

- **Repository:** [cesanta/mongoose](https://github.com/cesanta/mongoose)
- **Pinned Commit:** [`f3189519d8cc`](https://github.com/cesanta/mongoose/commit/f3189519d8cce8cdb300644ee5d4c0054305516c)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 207 |
| **Symbols Indexed** | 1,523 |
| **Graph Edges** | 2,891 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,324 ms (2.32 s) |
| **Total Findings** | **95** |
| **Confirmed / Heuristic** | 18 / 69 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 14 |
| `HIGH` | 81 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 70 |
| `SMG-HW-BOOT` | 10 |
| `SMG-HW-STACK` | 8 |
| `SMG-ENG-INT` | 3 |
| `SMG-HW-BOUNDS` | 2 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cesanta/mongoose.git /tmp/repro-BM-0793
smg scan /tmp/repro-BM-0793 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
