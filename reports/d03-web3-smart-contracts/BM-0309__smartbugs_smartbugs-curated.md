# Benchmark Report — `BM-0309` (`smartbugs/smartbugs-curated`)

- **Repository:** [smartbugs/smartbugs-curated](https://github.com/smartbugs/smartbugs-curated)
- **Pinned Commit:** [`230e64912347`](https://github.com/smartbugs/smartbugs-curated/commit/230e649123477eff332742a59a1c7cc6dc286cab)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-01`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 145 |
| **Symbols Indexed** | 2 |
| **Graph Edges** | 1 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 621 ms (0.62 s) |
| **Total Findings** | **45** |
| **Confirmed / Heuristic** | 45 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 39 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-REENTRANCY` | 22 |
| `SMG-WEB3-ACCESS` | 10 |
| `SMG-WEB3-STORAGE` | 10 |
| `SMG-WEB3-REPLAY` | 2 |
| `SMG-WEB3-ROUNDING` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/smartbugs/smartbugs-curated.git /tmp/repro-BM-0309
smg scan /tmp/repro-BM-0309 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
