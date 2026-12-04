# Benchmark Report — `BM-0323` (`coral-xyz/sealevel-attacks`)

- **Repository:** [coral-xyz/sealevel-attacks](https://github.com/coral-xyz/sealevel-attacks)
- **Pinned Commit:** [`24555d044802`](https://github.com/coral-xyz/sealevel-attacks/commit/24555d044802db4022112a94d6d70e74291a4b6d)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-15`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 114 |
| **Symbols Indexed** | 40 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 323 ms (0.32 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 5 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 4 |
| `SMG-DEP-001` | 2 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/coral-xyz/sealevel-attacks.git /tmp/repro-BM-0323
smg scan /tmp/repro-BM-0323 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
