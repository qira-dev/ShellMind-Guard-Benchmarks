# Benchmark Report — `BM-0175` (`django-cms/django-cms`)

- **Repository:** [django-cms/django-cms](https://github.com/django-cms/django-cms)
- **Pinned Commit:** [`20fc5bbcc7f0`](https://github.com/django-cms/django-cms/commit/20fc5bbcc7f098bd825a478ff04ab967262339e2)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-34`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 289 |
| **Graph Edges** | 328 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 790 ms (0.79 s) |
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
git clone --depth 1 https://github.com/django-cms/django-cms.git /tmp/repro-BM-0175
smg scan /tmp/repro-BM-0175 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
