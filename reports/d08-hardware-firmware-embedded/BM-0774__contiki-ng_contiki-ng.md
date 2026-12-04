# Benchmark Report — `BM-0774` (`contiki-ng/contiki-ng`)

- **Repository:** [contiki-ng/contiki-ng](https://github.com/contiki-ng/contiki-ng)
- **Pinned Commit:** [`718f8dfe731b`](https://github.com/contiki-ng/contiki-ng/commit/718f8dfe731b0407193645450d6c957701cf7dc9)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 162 |
| **Graph Edges** | 216 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 413 ms (0.41 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 0 / 7 |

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
| `SMG-MEM-BOUNDS` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/contiki-ng/contiki-ng.git /tmp/repro-BM-0774
smg scan /tmp/repro-BM-0774 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
