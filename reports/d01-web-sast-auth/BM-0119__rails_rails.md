# Benchmark Report — `BM-0119` (`rails/rails`)

- **Repository:** [rails/rails](https://github.com/rails/rails)
- **Pinned Commit:** [`01eef3b57699`](https://github.com/rails/rails/commit/01eef3b576999ebc3fde994639ff25e869b25e74)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 47 |
| **Symbols Indexed** | 535 |
| **Graph Edges** | 387 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 456 ms (0.46 s) |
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
git clone --depth 1 https://github.com/rails/rails.git /tmp/repro-BM-0119
smg scan /tmp/repro-BM-0119 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
