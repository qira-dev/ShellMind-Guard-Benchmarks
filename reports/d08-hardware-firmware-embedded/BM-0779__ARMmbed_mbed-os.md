# Benchmark Report — `BM-0779` (`ARMmbed/mbed-os`)

- **Repository:** [ARMmbed/mbed-os](https://github.com/ARMmbed/mbed-os)
- **Pinned Commit:** [`d723bf9e5541`](https://github.com/ARMmbed/mbed-os/commit/d723bf9e55415433e108124ee6d36337feddf1b8)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 219 |
| **Symbols Indexed** | 2,083 |
| **Graph Edges** | 4,106 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,081 ms (3.08 s) |
| **Total Findings** | **82** |
| **Confirmed / Heuristic** | 0 / 82 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 70 |
| `MEDIUM` | 12 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 70 |
| `SMG-ENG-LEAK` | 12 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ARMmbed/mbed-os.git /tmp/repro-BM-0779
smg scan /tmp/repro-BM-0779 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
