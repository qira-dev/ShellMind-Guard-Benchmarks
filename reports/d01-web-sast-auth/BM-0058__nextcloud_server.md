# Benchmark Report — `BM-0058` (`nextcloud/server`)

- **Repository:** [nextcloud/server](https://github.com/nextcloud/server)
- **Pinned Commit:** [`bb9413c29fda`](https://github.com/nextcloud/server/commit/bb9413c29fdaaabdd7b1a0ab008a3f2e9f3bcccb)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-30`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 91 |
| **Symbols Indexed** | 564 |
| **Graph Edges** | 527 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 536 ms (0.54 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nextcloud/server.git /tmp/repro-BM-0058
smg scan /tmp/repro-BM-0058 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
