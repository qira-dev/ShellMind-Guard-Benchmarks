# Benchmark Report — `BM-0173` (`frappe/frappe`)

- **Repository:** [frappe/frappe](https://github.com/frappe/frappe)
- **Pinned Commit:** [`05ccd2fc0a98`](https://github.com/frappe/frappe/commit/05ccd2fc0a980bb05eabb4c6cade1d0637f2b533)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-32`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 6 |
| **Symbols Indexed** | 141 |
| **Graph Edges** | 127 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 256 ms (0.26 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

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
| `SMG-CFG-COOKIE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/frappe/frappe.git /tmp/repro-BM-0173
smg scan /tmp/repro-BM-0173 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
