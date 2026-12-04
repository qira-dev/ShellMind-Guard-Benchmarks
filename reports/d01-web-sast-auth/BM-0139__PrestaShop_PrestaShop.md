# Benchmark Report — `BM-0139` (`PrestaShop/PrestaShop`)

- **Repository:** [PrestaShop/PrestaShop](https://github.com/PrestaShop/PrestaShop)
- **Pinned Commit:** [`16cd72549689`](https://github.com/PrestaShop/PrestaShop/commit/16cd72549689261eb4049b2a3ea47fb01d202c38)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-43`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 13 |
| **Symbols Indexed** | 372 |
| **Graph Edges** | 458 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,337 ms (1.34 s) |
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
git clone --depth 1 https://github.com/PrestaShop/PrestaShop.git /tmp/repro-BM-0139
smg scan /tmp/repro-BM-0139 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
