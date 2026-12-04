# Benchmark Report — `BM-0174` (`inventree/InvenTree`)

- **Repository:** [inventree/InvenTree](https://github.com/inventree/InvenTree)
- **Pinned Commit:** [`81bf2ea21211`](https://github.com/inventree/InvenTree/commit/81bf2ea2121189266c78c3e23c7b82b9e25298ae)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-33`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 165 |
| **Graph Edges** | 68 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 394 ms (0.39 s) |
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
git clone --depth 1 https://github.com/inventree/InvenTree.git /tmp/repro-BM-0174
smg scan /tmp/repro-BM-0174 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
