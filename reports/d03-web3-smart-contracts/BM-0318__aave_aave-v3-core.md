# Benchmark Report — `BM-0318` (`aave/aave-v3-core`)

- **Repository:** [aave/aave-v3-core](https://github.com/aave/aave-v3-core)
- **Pinned Commit:** [`782f51917056`](https://github.com/aave/aave-v3-core/commit/782f51917056a53a2c228701058a6c3fb233684a)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 185 |
| **Symbols Indexed** | 103 |
| **Graph Edges** | 210 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,286 ms (1.29 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 3 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 3 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-DEP-001` | 2 |
| `SMG-WEB3-REPLAY` | 2 |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aave/aave-v3-core.git /tmp/repro-BM-0318
smg scan /tmp/repro-BM-0318 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
