# Benchmark Report — `BM-0367` (`sherlock-protocol/sherlock-v2-core`)

- **Repository:** [sherlock-protocol/sherlock-v2-core](https://github.com/sherlock-protocol/sherlock-v2-core)
- **Pinned Commit:** [`6d0ad29b504d`](https://github.com/sherlock-protocol/sherlock-v2-core/commit/6d0ad29b504db57304ab74f942fe194e646dddb8)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W3`, `W3-D03-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:03:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 79 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 544 ms (0.54 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-REENTRANCY` | 3 |
| `SMG-WEB3-ROUNDING` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sherlock-protocol/sherlock-v2-core.git /tmp/repro-BM-0367
smg scan /tmp/repro-BM-0367 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
