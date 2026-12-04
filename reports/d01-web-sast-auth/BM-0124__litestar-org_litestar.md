# Benchmark Report — `BM-0124` (`litestar-org/litestar`)

- **Repository:** [litestar-org/litestar](https://github.com/litestar-org/litestar)
- **Pinned Commit:** [`dc178b31e634`](https://github.com/litestar-org/litestar/commit/dc178b31e634e773dd5917ea94badff24f040890)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 309 |
| **Symbols Indexed** | 1,856 |
| **Graph Edges** | 1,631 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,465 ms (4.46 s) |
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
| `SMG-CFG-DEBUG` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/litestar-org/litestar.git /tmp/repro-BM-0124
smg scan /tmp/repro-BM-0124 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
