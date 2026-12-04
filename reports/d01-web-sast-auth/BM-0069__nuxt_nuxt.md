# Benchmark Report — `BM-0069` (`nuxt/nuxt`)

- **Repository:** [nuxt/nuxt](https://github.com/nuxt/nuxt)
- **Pinned Commit:** [`df43517270b0`](https://github.com/nuxt/nuxt/commit/df43517270b09c965c01c84fed7860b83c3bf1fb)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 410 |
| **Symbols Indexed** | 2,179 |
| **Graph Edges** | 3,122 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 3,812 ms (3.81 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 2 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-PROTO` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nuxt/nuxt.git /tmp/repro-BM-0069
smg scan /tmp/repro-BM-0069 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
