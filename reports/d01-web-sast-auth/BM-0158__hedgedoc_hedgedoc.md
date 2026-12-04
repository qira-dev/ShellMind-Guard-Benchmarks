# Benchmark Report — `BM-0158` (`hedgedoc/hedgedoc`)

- **Repository:** [hedgedoc/hedgedoc](https://github.com/hedgedoc/hedgedoc)
- **Pinned Commit:** [`389206fce19a`](https://github.com/hedgedoc/hedgedoc/commit/389206fce19abb92c8a2490e0ae95c66f1ea0903)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 206 |
| **Symbols Indexed** | 587 |
| **Graph Edges** | 747 |
| **Entry Routes** | 85 |
| **Wall-Clock Duration** | 605 ms (0.60 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 0 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 11 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 11 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hedgedoc/hedgedoc.git /tmp/repro-BM-0158
smg scan /tmp/repro-BM-0158 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
