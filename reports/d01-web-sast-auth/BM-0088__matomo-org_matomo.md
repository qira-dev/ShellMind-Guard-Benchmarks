# Benchmark Report — `BM-0088` (`matomo-org/matomo`)

- **Repository:** [matomo-org/matomo](https://github.com/matomo-org/matomo)
- **Pinned Commit:** [`0a36ed9e4666`](https://github.com/matomo-org/matomo/commit/0a36ed9e4666754089232dc82464b7747d9bfa9f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 762 |
| **Symbols Indexed** | 5,820 |
| **Graph Edges** | 13,950 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,586 ms (7.59 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 7 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 3 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-COOKIE` | 4 |
| `SMG-CFG-CORS` | 2 |
| `SMG-SQLI-001` | 2 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/matomo-org/matomo.git /tmp/repro-BM-0088
smg scan /tmp/repro-BM-0088 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
