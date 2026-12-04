# Benchmark Report — `BM-0086` (`drupal/drupal`)

- **Repository:** [drupal/drupal](https://github.com/drupal/drupal)
- **Pinned Commit:** [`f942abee9373`](https://github.com/drupal/drupal/commit/f942abee937300dadb395db475f33fd66931f077)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 131 |
| **Symbols Indexed** | 539 |
| **Graph Edges** | 476 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 609 ms (0.61 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/drupal/drupal.git /tmp/repro-BM-0086
smg scan /tmp/repro-BM-0086 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
