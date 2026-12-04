# Benchmark Report — `BM-0154` (`firefly-iii/firefly-iii`)

- **Repository:** [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii)
- **Pinned Commit:** [`18542db456d7`](https://github.com/firefly-iii/firefly-iii/commit/18542db456d7324d2572e9e8d6f5974f463d1960)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 127 |
| **Symbols Indexed** | 559 |
| **Graph Edges** | 132 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,334 ms (1.33 s) |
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
git clone --depth 1 https://github.com/firefly-iii/firefly-iii.git /tmp/repro-BM-0154
smg scan /tmp/repro-BM-0154 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
