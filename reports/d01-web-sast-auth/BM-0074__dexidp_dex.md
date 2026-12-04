# Benchmark Report — `BM-0074` (`dexidp/dex`)

- **Repository:** [dexidp/dex](https://github.com/dexidp/dex)
- **Pinned Commit:** [`5bd1b03ab2ef`](https://github.com/dexidp/dex/commit/5bd1b03ab2efb3ec20607df2b0541d7344ec86fe)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 139 |
| **Symbols Indexed** | 940 |
| **Graph Edges** | 910 |
| **Entry Routes** | 144 |
| **Wall-Clock Duration** | 1,982 ms (1.98 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dexidp/dex.git /tmp/repro-BM-0074
smg scan /tmp/repro-BM-0074 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
