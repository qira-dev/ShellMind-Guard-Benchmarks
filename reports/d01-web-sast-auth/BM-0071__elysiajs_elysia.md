# Benchmark Report — `BM-0071` (`elysiajs/elysia`)

- **Repository:** [elysiajs/elysia](https://github.com/elysiajs/elysia)
- **Pinned Commit:** [`e212071ad419`](https://github.com/elysiajs/elysia/commit/e212071ad4197cadcb9d95027ba8b9d1dea9dd20)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 411 |
| **Graph Edges** | 448 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 2,427 ms (2.43 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 2 |
| `SMG-CFG-PROTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/elysiajs/elysia.git /tmp/repro-BM-0071
smg scan /tmp/repro-BM-0071 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
