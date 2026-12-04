# Benchmark Report — `BM-0053` (`ktorio/ktor`)

- **Repository:** [ktorio/ktor](https://github.com/ktorio/ktor)
- **Pinned Commit:** [`9ea6599248e6`](https://github.com/ktorio/ktor/commit/9ea6599248e65d169acb8267b7b8aa856d298034)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 342 |
| **Symbols Indexed** | 1,309 |
| **Graph Edges** | 1,647 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 1,671 ms (1.67 s) |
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
git clone --depth 1 https://github.com/ktorio/ktor.git /tmp/repro-BM-0053
smg scan /tmp/repro-BM-0053 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
