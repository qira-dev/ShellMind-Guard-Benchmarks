# Benchmark Report — `BM-0166` (`pomerium/pomerium`)

- **Repository:** [pomerium/pomerium](https://github.com/pomerium/pomerium)
- **Pinned Commit:** [`204ada58b639`](https://github.com/pomerium/pomerium/commit/204ada58b6394a6019f2570a538c70c2b7aaae9a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 34 |
| **Symbols Indexed** | 251 |
| **Graph Edges** | 314 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 685 ms (0.69 s) |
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
git clone --depth 1 https://github.com/pomerium/pomerium.git /tmp/repro-BM-0166
smg scan /tmp/repro-BM-0166 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
