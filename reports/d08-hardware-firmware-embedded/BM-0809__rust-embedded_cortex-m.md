# Benchmark Report — `BM-0809` (`rust-embedded/cortex-m`)

- **Repository:** [rust-embedded/cortex-m](https://github.com/rust-embedded/cortex-m)
- **Pinned Commit:** [`b79801ce4884`](https://github.com/rust-embedded/cortex-m/commit/b79801ce4884fe46105b562f701a7d2fd5c586c7)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 323 |
| **Graph Edges** | 157 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,384 ms (1.38 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 4 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 12 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rust-embedded/cortex-m.git /tmp/repro-BM-0809
smg scan /tmp/repro-BM-0809 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
