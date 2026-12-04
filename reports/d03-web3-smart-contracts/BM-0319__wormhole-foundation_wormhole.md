# Benchmark Report — `BM-0319` (`wormhole-foundation/wormhole`)

- **Repository:** [wormhole-foundation/wormhole](https://github.com/wormhole-foundation/wormhole)
- **Pinned Commit:** [`3b1f0d711e1e`](https://github.com/wormhole-foundation/wormhole/commit/3b1f0d711e1eba260d36686f45bf005fc0673113)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 555 |
| **Symbols Indexed** | 1,623 |
| **Graph Edges** | 2,088 |
| **Entry Routes** | 135 |
| **Wall-Clock Duration** | 4,994 ms (4.99 s) |
| **Total Findings** | **20** |
| **Confirmed / Heuristic** | 12 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 10 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 5 |
| `SMG-CRYPTO-001` | 3 |
| `SMG-DEP-001` | 3 |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-SOL-ARBITRARY-CPI` | 2 |
| `SMG-WEB3-REPLAY` | 1 |
| `SMG-WEB3-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wormhole-foundation/wormhole.git /tmp/repro-BM-0319
smg scan /tmp/repro-BM-0319 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
