# Benchmark Report — `BM-0326` (`aptos-labs/aptos-core`)

- **Repository:** [aptos-labs/aptos-core](https://github.com/aptos-labs/aptos-core)
- **Pinned Commit:** [`031f3efb5df8`](https://github.com/aptos-labs/aptos-core/commit/031f3efb5df825759e8863b835786dbae0428ae0)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:57:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 498 |
| **Symbols Indexed** | 955 |
| **Graph Edges** | 740 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,198 ms (4.20 s) |
| **Total Findings** | **33** |
| **Confirmed / Heuristic** | 33 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 33 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-MOVE` | 27 |
| `SMG-MOVE-ABILITY-LEAK` | 4 |
| `SMG-MOVE-ENTRY-NO-AUTH` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aptos-labs/aptos-core.git /tmp/repro-BM-0326
smg scan /tmp/repro-BM-0326 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
