# Benchmark Report — `BM-0405` (`cowprotocol/services`)

- **Repository:** [cowprotocol/services](https://github.com/cowprotocol/services)
- **Pinned Commit:** [`55713ffbec4d`](https://github.com/cowprotocol/services/commit/55713ffbec4d66a564ea3b46be8dadae20e8ba78)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 47 |
| **Symbols Indexed** | 176 |
| **Graph Edges** | 177 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 527 ms (0.53 s) |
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
git clone --depth 1 https://github.com/cowprotocol/services.git /tmp/repro-BM-0405
smg scan /tmp/repro-BM-0405 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
