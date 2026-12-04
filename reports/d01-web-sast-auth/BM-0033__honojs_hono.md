# Benchmark Report — `BM-0033` (`honojs/hono`)

- **Repository:** [honojs/hono](https://github.com/honojs/hono)
- **Pinned Commit:** [`717dc17cb80b`](https://github.com/honojs/hono/commit/717dc17cb80bff270ddc557614fe3c3e1b916a1f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 270 |
| **Symbols Indexed** | 732 |
| **Graph Edges** | 784 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,197 ms (1.20 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/honojs/hono.git /tmp/repro-BM-0033
smg scan /tmp/repro-BM-0033 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
