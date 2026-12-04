# Benchmark Report — `BM-0770` (`tianocore/edk2`)

- **Repository:** [tianocore/edk2](https://github.com/tianocore/edk2)
- **Pinned Commit:** [`ad45ea459382`](https://github.com/tianocore/edk2/commit/ad45ea459382920289b1c79999051f659d385813)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:05:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 126 |
| **Symbols Indexed** | 621 |
| **Graph Edges** | 602 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,167 ms (1.17 s) |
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
git clone --depth 1 https://github.com/tianocore/edk2.git /tmp/repro-BM-0770
smg scan /tmp/repro-BM-0770 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
