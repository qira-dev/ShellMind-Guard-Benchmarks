# Benchmark Report — `BM-0022` (`laravel/framework`)

- **Repository:** [laravel/framework](https://github.com/laravel/framework)
- **Pinned Commit:** [`1b57d01aa866`](https://github.com/laravel/framework/commit/1b57d01aa866b042a75683bd9ef3517008c632fc)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 308 |
| **Symbols Indexed** | 2,984 |
| **Graph Edges** | 4,866 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,247 ms (2.25 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/laravel/framework.git /tmp/repro-BM-0022
smg scan /tmp/repro-BM-0022 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
