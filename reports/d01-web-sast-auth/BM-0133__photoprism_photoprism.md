# Benchmark Report — `BM-0133` (`photoprism/photoprism`)

- **Repository:** [photoprism/photoprism](https://github.com/photoprism/photoprism)
- **Pinned Commit:** [`d23774d61e19`](https://github.com/photoprism/photoprism/commit/d23774d61e19e16864836b6c0ab52000fb64f76b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-37`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 192 |
| **Symbols Indexed** | 859 |
| **Graph Edges** | 2,942 |
| **Entry Routes** | 177 |
| **Wall-Clock Duration** | 1,619 ms (1.62 s) |
| **Total Findings** | **22** |
| **Confirmed / Heuristic** | 20 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 20 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-PATH-001` | 14 |
| `SMG-AUTH-001` | 6 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/photoprism/photoprism.git /tmp/repro-BM-0133
smg scan /tmp/repro-BM-0133 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
