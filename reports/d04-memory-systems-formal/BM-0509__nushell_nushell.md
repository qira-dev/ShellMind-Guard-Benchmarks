# Benchmark Report — `BM-0509` (`nushell/nushell`)

- **Repository:** [nushell/nushell](https://github.com/nushell/nushell)
- **Pinned Commit:** [`b707d49b1883`](https://github.com/nushell/nushell/commit/b707d49b1883663bceacafa42f4a201081429b95)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 21 |
| **Symbols Indexed** | 242 |
| **Graph Edges** | 380 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,015 ms (1.01 s) |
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
git clone --depth 1 https://github.com/nushell/nushell.git /tmp/repro-BM-0509
smg scan /tmp/repro-BM-0509 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
