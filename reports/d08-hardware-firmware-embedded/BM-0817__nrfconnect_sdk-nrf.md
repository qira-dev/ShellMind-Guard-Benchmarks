# Benchmark Report — `BM-0817` (`nrfconnect/sdk-nrf`)

- **Repository:** [nrfconnect/sdk-nrf](https://github.com/nrfconnect/sdk-nrf)
- **Pinned Commit:** [`9f6e9be7fc7a`](https://github.com/nrfconnect/sdk-nrf/commit/9f6e9be7fc7a59f3fe6cdc5f611f5905fbe18003)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 249 |
| **Symbols Indexed** | 2,214 |
| **Graph Edges** | 2,189 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,409 ms (2.41 s) |
| **Total Findings** | **109** |
| **Confirmed / Heuristic** | 36 / 73 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 33 |
| `HIGH` | 75 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 102 |
| `SMG-ENG-INT` | 2 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-HW-BOUNDS` | 1 |
| `SMG-HW-TYPESTATE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nrfconnect/sdk-nrf.git /tmp/repro-BM-0817
smg scan /tmp/repro-BM-0817 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
