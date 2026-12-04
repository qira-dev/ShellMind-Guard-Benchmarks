# Benchmark Report — `BM-0170` (`diesel-rs/diesel`)

- **Repository:** [diesel-rs/diesel](https://github.com/diesel-rs/diesel)
- **Pinned Commit:** [`6128aba4fcc0`](https://github.com/diesel-rs/diesel/commit/6128aba4fcc02c9d1e9a1a5e9a2e60f611f7048f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-29`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 46 |
| **Symbols Indexed** | 419 |
| **Graph Edges** | 635 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,525 ms (1.52 s) |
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
git clone --depth 1 https://github.com/diesel-rs/diesel.git /tmp/repro-BM-0170
smg scan /tmp/repro-BM-0170 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
