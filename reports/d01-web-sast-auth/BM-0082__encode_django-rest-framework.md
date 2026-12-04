# Benchmark Report — `BM-0082` (`encode/django-rest-framework`)

- **Repository:** [encode/django-rest-framework](https://github.com/encode/django-rest-framework)
- **Pinned Commit:** [`6db939ac420f`](https://github.com/encode/django-rest-framework/commit/6db939ac420fa35ef67c8ce321687351b9d994d6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 77 |
| **Symbols Indexed** | 933 |
| **Graph Edges** | 565 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 929 ms (0.93 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/encode/django-rest-framework.git /tmp/repro-BM-0082
smg scan /tmp/repro-BM-0082 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
