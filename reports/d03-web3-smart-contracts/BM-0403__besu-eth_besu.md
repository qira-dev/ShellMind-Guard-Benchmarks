# Benchmark Report — `BM-0403` (`besu-eth/besu`)

- **Repository:** [besu-eth/besu](https://github.com/besu-eth/besu)
- **Pinned Commit:** [`41343a29f361`](https://github.com/besu-eth/besu/commit/41343a29f3611c262cd5bd2eb50b133eceaa05e6)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 332 |
| **Symbols Indexed** | 1,767 |
| **Graph Edges** | 3,939 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,614 ms (2.61 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/besu-eth/besu.git /tmp/repro-BM-0403
smg scan /tmp/repro-BM-0403 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
