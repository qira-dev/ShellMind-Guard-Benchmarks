# Benchmark Report — `BM-0786` (`TrustedFirmware-M/trusted-firmware-m`)

- **Repository:** [TrustedFirmware-M/trusted-firmware-m](https://github.com/TrustedFirmware-M/trusted-firmware-m)
- **Pinned Commit:** [`7520c13fb303`](https://github.com/TrustedFirmware-M/trusted-firmware-m/commit/7520c13fb30364779a74d7c8b250e5d25a6251f8)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 94 |
| **Symbols Indexed** | 328 |
| **Graph Edges** | 394 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 480 ms (0.48 s) |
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
git clone --depth 1 https://github.com/TrustedFirmware-M/trusted-firmware-m.git /tmp/repro-BM-0786
smg scan /tmp/repro-BM-0786 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
