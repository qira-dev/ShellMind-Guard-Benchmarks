# Benchmark Report — `BM-0062` (`gogs/gogs`)

- **Repository:** [gogs/gogs](https://github.com/gogs/gogs)
- **Pinned Commit:** [`43bf2190ee54`](https://github.com/gogs/gogs/commit/43bf2190ee540967c0564fddfd9ae8168a37d0c1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W3`, `W3-D01-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:07:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 83 |
| **Symbols Indexed** | 1,028 |
| **Graph Edges** | 5,285 |
| **Entry Routes** | 15 |
| **Wall-Clock Duration** | 2,092 ms (2.09 s) |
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
git clone --depth 1 https://github.com/gogs/gogs.git /tmp/repro-BM-0062
smg scan /tmp/repro-BM-0062 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
