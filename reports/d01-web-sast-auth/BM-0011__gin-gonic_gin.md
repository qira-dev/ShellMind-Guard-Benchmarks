# Benchmark Report — `BM-0011` (`gin-gonic/gin`)

- **Repository:** [gin-gonic/gin](https://github.com/gin-gonic/gin)
- **Pinned Commit:** [`eb4d4b52e5a0`](https://github.com/gin-gonic/gin/commit/eb4d4b52e5a0cf794e915ac2a62f0b0e3c631fa8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:58:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 72 |
| **Symbols Indexed** | 512 |
| **Graph Edges** | 610 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 632 ms (0.63 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gin-gonic/gin.git /tmp/repro-BM-0011
smg scan /tmp/repro-BM-0011 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
