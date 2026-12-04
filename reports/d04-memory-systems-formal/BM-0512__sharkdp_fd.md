# Benchmark Report — `BM-0512` (`sharkdp/fd`)

- **Repository:** [sharkdp/fd](https://github.com/sharkdp/fd)
- **Pinned Commit:** [`e6d20995b0a9`](https://github.com/sharkdp/fd/commit/e6d20995b0a95f1133649c71d4f40e018bb9172f)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 178 |
| **Graph Edges** | 169 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 274 ms (0.27 s) |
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
git clone --depth 1 https://github.com/sharkdp/fd.git /tmp/repro-BM-0512
smg scan /tmp/repro-BM-0512 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
