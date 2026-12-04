# Benchmark Report — `BM-0049` (`encode/starlette`)

- **Repository:** [encode/starlette](https://github.com/encode/starlette)
- **Pinned Commit:** [`3b1f01ec1e19`](https://github.com/encode/starlette/commit/3b1f01ec1e1900837158b08651377a41d25e9817)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:05:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 36 |
| **Symbols Indexed** | 528 |
| **Graph Edges** | 293 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 436 ms (0.44 s) |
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
git clone --depth 1 https://github.com/encode/starlette.git /tmp/repro-BM-0049
smg scan /tmp/repro-BM-0049 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
