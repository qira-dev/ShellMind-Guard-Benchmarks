# Benchmark Report — `BM-0172` (`odoo/odoo`)

- **Repository:** [odoo/odoo](https://github.com/odoo/odoo)
- **Pinned Commit:** [`5ba74248b5e7`](https://github.com/odoo/odoo/commit/5ba74248b5e7e83ab9eca1540bfe85349a164d42)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-31`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 95 |
| **Graph Edges** | 87 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 882 ms (0.88 s) |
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
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/odoo/odoo.git /tmp/repro-BM-0172
smg scan /tmp/repro-BM-0172 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
