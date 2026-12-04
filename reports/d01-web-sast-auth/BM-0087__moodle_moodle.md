# Benchmark Report — `BM-0087` (`moodle/moodle`)

- **Repository:** [moodle/moodle](https://github.com/moodle/moodle)
- **Pinned Commit:** [`5e563793027f`](https://github.com/moodle/moodle/commit/5e563793027f2dc1cc76cc4f238cff9838b483ab)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 60 |
| **Graph Edges** | 35 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 343 ms (0.34 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/moodle/moodle.git /tmp/repro-BM-0087
smg scan /tmp/repro-BM-0087 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
