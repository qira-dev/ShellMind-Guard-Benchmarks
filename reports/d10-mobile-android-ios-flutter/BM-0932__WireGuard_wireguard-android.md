# Benchmark Report — `BM-0932` (`WireGuard/wireguard-android`)

- **Repository:** [WireGuard/wireguard-android](https://github.com/WireGuard/wireguard-android)
- **Pinned Commit:** [`e7b3a3c11883`](https://github.com/WireGuard/wireguard-android/commit/e7b3a3c118836e112620b1302a8ba1873ad4daac)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:26:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 84 |
| **Symbols Indexed** | 629 |
| **Graph Edges** | 759 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 942 ms (0.94 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 4 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 5 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/WireGuard/wireguard-android.git /tmp/repro-BM-0932
smg scan /tmp/repro-BM-0932 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
