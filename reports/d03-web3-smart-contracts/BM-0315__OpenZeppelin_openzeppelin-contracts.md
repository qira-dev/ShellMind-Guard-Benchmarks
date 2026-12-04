# Benchmark Report — `BM-0315` (`OpenZeppelin/openzeppelin-contracts`)

- **Repository:** [OpenZeppelin/openzeppelin-contracts](https://github.com/OpenZeppelin/openzeppelin-contracts)
- **Pinned Commit:** [`b93ba9f5f01c`](https://github.com/OpenZeppelin/openzeppelin-contracts/commit/b93ba9f5f01cb21cd7cf1951d1ba946b98b7be21)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 657 |
| **Symbols Indexed** | 467 |
| **Graph Edges** | 310 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,951 ms (2.95 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 3 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 1 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 5 |
| `SMG-CICD-001` | 2 |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OpenZeppelin/openzeppelin-contracts.git /tmp/repro-BM-0315
smg scan /tmp/repro-BM-0315 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
