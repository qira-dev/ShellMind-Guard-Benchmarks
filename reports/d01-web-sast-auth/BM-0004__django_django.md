# Benchmark Report — `BM-0004` (`django/django`)

- **Repository:** [django/django](https://github.com/django/django)
- **Pinned Commit:** [`6627fe510166`](https://github.com/django/django/commit/6627fe5101667a292bc47f62f37edc49eb593207)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 1,391 |
| **Graph Edges** | 1,014 |
| **Entry Routes** | 9 |
| **Wall-Clock Duration** | 1,696 ms (1.70 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 8 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 7 |
| `SMG-CFG-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/django/django.git /tmp/repro-BM-0004
smg scan /tmp/repro-BM-0004 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
