# Benchmark Report — `BM-0150` (`flarum/framework`)

- **Repository:** [flarum/framework](https://github.com/flarum/framework)
- **Pinned Commit:** [`bfd35e7ec24f`](https://github.com/flarum/framework/commit/bfd35e7ec24f4865207d6706c62882594afaf9d0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 184 |
| **Symbols Indexed** | 592 |
| **Graph Edges** | 605 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 529 ms (0.53 s) |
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
git clone --depth 1 https://github.com/flarum/framework.git /tmp/repro-BM-0150
smg scan /tmp/repro-BM-0150 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
