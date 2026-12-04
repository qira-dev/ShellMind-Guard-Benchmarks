# Benchmark Report — `BM-0934` (`jellyfin/Swiftfin`)

- **Repository:** [jellyfin/Swiftfin](https://github.com/jellyfin/Swiftfin)
- **Pinned Commit:** [`9a8666eef0d5`](https://github.com/jellyfin/Swiftfin/commit/9a8666eef0d58bb5a989020f9fc18ba126925370)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:26:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 135 |
| **Symbols Indexed** | 162 |
| **Graph Edges** | 104 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 493 ms (0.49 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-MOB-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jellyfin/Swiftfin.git /tmp/repro-BM-0934
smg scan /tmp/repro-BM-0934 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
