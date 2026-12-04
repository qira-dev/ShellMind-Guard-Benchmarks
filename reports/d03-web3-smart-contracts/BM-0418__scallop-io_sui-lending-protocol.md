# Benchmark Report — `BM-0418` (`scallop-io/sui-lending-protocol`)

- **Repository:** [scallop-io/sui-lending-protocol](https://github.com/scallop-io/sui-lending-protocol)
- **Pinned Commit:** [`334e93a1232a`](https://github.com/scallop-io/sui-lending-protocol/commit/334e93a1232a1d9417466080ae24491be3f7b27c)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 56 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 94 ms (0.09 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 5 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-MOVE` | 4 |
| `SMG-MOVE-ENTRY-NO-AUTH` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/scallop-io/sui-lending-protocol.git /tmp/repro-BM-0418
smg scan /tmp/repro-BM-0418 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
