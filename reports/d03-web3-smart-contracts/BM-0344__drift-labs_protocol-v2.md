# Benchmark Report — `BM-0344` (`drift-labs/protocol-v2`)

- **Repository:** [drift-labs/protocol-v2](https://github.com/drift-labs/protocol-v2)
- **Pinned Commit:** [`13e8e9b8d614`](https://github.com/drift-labs/protocol-v2/commit/13e8e9b8d614f3b62e3a65a8c372c819e6529aeb)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 167 |
| **Symbols Indexed** | 1,479 |
| **Graph Edges** | 2,138 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 21,692 ms (21.69 s) |
| **Total Findings** | **23** |
| **Confirmed / Heuristic** | 21 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 21 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 21 |
| `SMG-SOL-ARBITRARY-CPI` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/drift-labs/protocol-v2.git /tmp/repro-BM-0344
smg scan /tmp/repro-BM-0344 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
