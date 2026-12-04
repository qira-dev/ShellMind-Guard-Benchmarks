# Benchmark Report — `BM-0159` (`miniflux/v2`)

- **Repository:** [miniflux/v2](https://github.com/miniflux/v2)
- **Pinned Commit:** [`6094edeaf120`](https://github.com/miniflux/v2/commit/6094edeaf12017c50be5d99b8d563ce4c099e7e7)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 127 |
| **Symbols Indexed** | 506 |
| **Graph Edges** | 1,087 |
| **Entry Routes** | 180 |
| **Wall-Clock Duration** | 994 ms (0.99 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/miniflux/v2.git /tmp/repro-BM-0159
smg scan /tmp/repro-BM-0159 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
