# Benchmark Report — `BM-0792` (`lwip-tcpip/lwip`)

- **Repository:** [lwip-tcpip/lwip](https://github.com/lwip-tcpip/lwip)
- **Pinned Commit:** [`af676ca4fc19`](https://github.com/lwip-tcpip/lwip/commit/af676ca4fc19cdd4f2950a0ec3c8c2828ee7ef75)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 686 |
| **Graph Edges** | 1,084 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,540 ms (1.54 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/lwip-tcpip/lwip.git /tmp/repro-BM-0792
smg scan /tmp/repro-BM-0792 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
