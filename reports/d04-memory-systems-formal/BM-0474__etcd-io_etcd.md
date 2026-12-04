# Benchmark Report — `BM-0474` (`etcd-io/etcd`)

- **Repository:** [etcd-io/etcd](https://github.com/etcd-io/etcd)
- **Pinned Commit:** [`ba12fade9888`](https://github.com/etcd-io/etcd/commit/ba12fade988899cbf8e708feb38d23b0954f4587)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 131 |
| **Symbols Indexed** | 1,076 |
| **Graph Edges** | 1,883 |
| **Entry Routes** | 18 |
| **Wall-Clock Duration** | 1,547 ms (1.55 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/etcd-io/etcd.git /tmp/repro-BM-0474
smg scan /tmp/repro-BM-0474 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
