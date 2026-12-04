# Benchmark Report — `BM-0364` (`MystenLabs/deepbookv3`)

- **Repository:** [MystenLabs/deepbookv3](https://github.com/MystenLabs/deepbookv3)
- **Pinned Commit:** [`3230fcd35a1b`](https://github.com/MystenLabs/deepbookv3/commit/3230fcd35a1bb74544115694e37a16f5f6842466)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 21 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 85 ms (0.09 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-MOVE` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/MystenLabs/deepbookv3.git /tmp/repro-BM-0364
smg scan /tmp/repro-BM-0364 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
