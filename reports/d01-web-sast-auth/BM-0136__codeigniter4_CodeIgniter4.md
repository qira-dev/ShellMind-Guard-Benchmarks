# Benchmark Report — `BM-0136` (`codeigniter4/CodeIgniter4`)

- **Repository:** [codeigniter4/CodeIgniter4](https://github.com/codeigniter4/CodeIgniter4)
- **Pinned Commit:** [`d4ff236caf81`](https://github.com/codeigniter4/CodeIgniter4/commit/d4ff236caf8120cb6c8b9a330de9e03848027e88)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-40`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 56 |
| **Symbols Indexed** | 743 |
| **Graph Edges** | 1,004 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,150 ms (1.15 s) |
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
git clone --depth 1 https://github.com/codeigniter4/CodeIgniter4.git /tmp/repro-BM-0136
smg scan /tmp/repro-BM-0136 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
