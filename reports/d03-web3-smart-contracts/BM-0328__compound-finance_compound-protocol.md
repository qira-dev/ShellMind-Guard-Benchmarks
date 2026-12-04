# Benchmark Report — `BM-0328` (`compound-finance/compound-protocol`)

- **Repository:** [compound-finance/compound-protocol](https://github.com/compound-finance/compound-protocol)
- **Pinned Commit:** [`a3214f67b733`](https://github.com/compound-finance/compound-protocol/commit/a3214f67b73310d547e00fc578e8355911c9d376)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:57:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 286 |
| **Symbols Indexed** | 1,020 |
| **Graph Edges** | 1,944 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,402 ms (4.40 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 10 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 11 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 9 |
| `SMG-WEB3-REPLAY` | 5 |
| `SMG-WEB3-ACCESS` | 4 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/compound-finance/compound-protocol.git /tmp/repro-BM-0328
smg scan /tmp/repro-BM-0328 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
