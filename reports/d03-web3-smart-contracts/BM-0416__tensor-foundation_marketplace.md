# Benchmark Report — `BM-0416` (`tensor-foundation/marketplace`)

- **Repository:** [tensor-foundation/marketplace](https://github.com/tensor-foundation/marketplace)
- **Pinned Commit:** [`8be7f2c3d60c`](https://github.com/tensor-foundation/marketplace/commit/8be7f2c3d60c18871e0913b5f837408eeb69047d)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 49 |
| **Symbols Indexed** | 139 |
| **Graph Edges** | 15 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,257 ms (1.26 s) |
| **Total Findings** | **62** |
| **Confirmed / Heuristic** | 60 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 25 |
| `HIGH` | 37 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 55 |
| `SMG-SOL-INIT-IF-NEEDED` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tensor-foundation/marketplace.git /tmp/repro-BM-0416
smg scan /tmp/repro-BM-0416 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
