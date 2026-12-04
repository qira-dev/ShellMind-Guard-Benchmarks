# Benchmark Report — `BM-0312` (`crytic/not-so-smart-contracts`)

- **Repository:** [crytic/not-so-smart-contracts](https://github.com/crytic/not-so-smart-contracts)
- **Pinned Commit:** [`020dbdbde3e0`](https://github.com/crytic/not-so-smart-contracts/commit/020dbdbde3e0c2e8de5f3944e7455e438b0995d5)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-04`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 207 ms (0.21 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-REENTRANCY` | 6 |
| `SMG-WEB3-ACCESS` | 2 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/crytic/not-so-smart-contracts.git /tmp/repro-BM-0312
smg scan /tmp/repro-BM-0312 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
