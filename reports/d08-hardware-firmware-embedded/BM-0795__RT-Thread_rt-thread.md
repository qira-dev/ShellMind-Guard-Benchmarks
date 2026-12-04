# Benchmark Report — `BM-0795` (`RT-Thread/rt-thread`)

- **Repository:** [RT-Thread/rt-thread](https://github.com/RT-Thread/rt-thread)
- **Pinned Commit:** [`eb11583d2426`](https://github.com/RT-Thread/rt-thread/commit/eb11583d242637c85a49149708bd24518c622177)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,443 |
| **Symbols Indexed** | 34,552 |
| **Graph Edges** | 26,308 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 37,727 ms (37.73 s) |
| **Total Findings** | **702** |
| **Confirmed / Heuristic** | 167 / 101 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 104 |
| `HIGH` | 592 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 431 |
| `SMG-MEM-BOUNDS` | 178 |
| `SMG-HW-TOCTOU` | 27 |
| `SMG-ENG-INT` | 22 |
| `SMG-HW-BOUNDS` | 16 |
| `SMG-ENG-LEAK` | 10 |
| `SMG-HW-TYPESTATE` | 10 |
| `SMG-PATH-001` | 7 |
| `SMG-HW-BOOT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RT-Thread/rt-thread.git /tmp/repro-BM-0795
smg scan /tmp/repro-BM-0795 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
