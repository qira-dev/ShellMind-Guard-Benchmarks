# Benchmark Report — `BM-0759` (`RIOT-OS/RIOT`)

- **Repository:** [RIOT-OS/RIOT](https://github.com/RIOT-OS/RIOT)
- **Pinned Commit:** [`d1762bd302f8`](https://github.com/RIOT-OS/RIOT/commit/d1762bd302f892bc134bcb02e661d8a32fa38824)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 127 |
| **Symbols Indexed** | 346 |
| **Graph Edges** | 291 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 359 ms (0.36 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RIOT-OS/RIOT.git /tmp/repro-BM-0759
smg scan /tmp/repro-BM-0759 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
