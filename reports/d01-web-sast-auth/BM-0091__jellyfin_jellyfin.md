# Benchmark Report — `BM-0091` (`jellyfin/jellyfin`)

- **Repository:** [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin)
- **Pinned Commit:** [`9514e36f7eb6`](https://github.com/jellyfin/jellyfin/commit/9514e36f7eb67aa0b357d1da3d802ea2808f985a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-31`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 560 |
| **Symbols Indexed** | 1,589 |
| **Graph Edges** | 2,689 |
| **Entry Routes** | 393 |
| **Wall-Clock Duration** | 4,895 ms (4.89 s) |
| **Total Findings** | **20** |
| **Confirmed / Heuristic** | 19 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 20 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-IDOR-001` | 15 |
| `SMG-PATH-001` | 4 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jellyfin/jellyfin.git /tmp/repro-BM-0091
smg scan /tmp/repro-BM-0091 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
