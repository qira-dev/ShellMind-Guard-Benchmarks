# Benchmark Report — `BM-0725` (`Azure/azure-sdk-for-go`)

- **Repository:** [Azure/azure-sdk-for-go](https://github.com/Azure/azure-sdk-for-go)
- **Pinned Commit:** [`9e08a35cb20d`](https://github.com/Azure/azure-sdk-for-go/commit/9e08a35cb20db152265fdbef7fcce9bd58c456bc)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 46 |
| **Symbols Indexed** | 141 |
| **Graph Edges** | 186 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 1,255 ms (1.25 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Azure/azure-sdk-for-go.git /tmp/repro-BM-0725
smg scan /tmp/repro-BM-0725 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
