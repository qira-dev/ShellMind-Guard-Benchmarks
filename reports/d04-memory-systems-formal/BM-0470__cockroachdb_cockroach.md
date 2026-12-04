# Benchmark Report — `BM-0470` (`cockroachdb/cockroach`)

- **Repository:** [cockroachdb/cockroach](https://github.com/cockroachdb/cockroach)
- **Pinned Commit:** [`11147ab57483`](https://github.com/cockroachdb/cockroach/commit/11147ab57483aac4cbd8bf18193ff0492f409db6)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:18:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 75 |
| **Symbols Indexed** | 614 |
| **Graph Edges** | 622 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 820 ms (0.82 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cockroachdb/cockroach.git /tmp/repro-BM-0470
smg scan /tmp/repro-BM-0470 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
