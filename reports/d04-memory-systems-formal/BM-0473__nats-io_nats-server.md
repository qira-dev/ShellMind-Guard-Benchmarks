# Benchmark Report — `BM-0473` (`nats-io/nats-server`)

- **Repository:** [nats-io/nats-server](https://github.com/nats-io/nats-server)
- **Pinned Commit:** [`e3ade0ac2d36`](https://github.com/nats-io/nats-server/commit/e3ade0ac2d3652953036f86d24ae422a91aa0d7c)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:18:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 202 |
| **Symbols Indexed** | 4,312 |
| **Graph Edges** | 22,296 |
| **Entry Routes** | 27 |
| **Wall-Clock Duration** | 18,262 ms (18.26 s) |
| **Total Findings** | **511** |
| **Confirmed / Heuristic** | 508 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 366 |
| `HIGH` | 142 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 486 |
| `SMG-SEC-ENV` | 7 |
| `SMG-SEC-KEY` | 7 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-PATH-001` | 3 |
| `SMG-CFG-TLS` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nats-io/nats-server.git /tmp/repro-BM-0473
smg scan /tmp/repro-BM-0473 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
