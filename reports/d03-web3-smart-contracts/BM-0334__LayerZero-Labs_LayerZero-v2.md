# Benchmark Report — `BM-0334` (`LayerZero-Labs/LayerZero-v2`)

- **Repository:** [LayerZero-Labs/LayerZero-v2](https://github.com/LayerZero-Labs/LayerZero-v2)
- **Pinned Commit:** [`9c741e7f9790`](https://github.com/LayerZero-Labs/LayerZero-v2/commit/9c741e7f9790639537b1710a203bcdfd73b0b9ac)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 214 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 743 ms (0.74 s) |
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
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/LayerZero-Labs/LayerZero-v2.git /tmp/repro-BM-0334
smg scan /tmp/repro-BM-0334 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
