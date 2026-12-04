# Benchmark Report — `BM-0933` (`WireGuard/wireguard-apple`)

- **Repository:** [WireGuard/wireguard-apple](https://github.com/WireGuard/wireguard-apple)
- **Pinned Commit:** [`2fec12a6e1f6`](https://github.com/WireGuard/wireguard-apple/commit/2fec12a6e1f6e3460b6ee483aa00ad29cddadab1)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:26:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 101 |
| **Symbols Indexed** | 494 |
| **Graph Edges** | 422 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 857 ms (0.86 s) |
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
git clone --depth 1 https://github.com/WireGuard/wireguard-apple.git /tmp/repro-BM-0933
smg scan /tmp/repro-BM-0933 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
