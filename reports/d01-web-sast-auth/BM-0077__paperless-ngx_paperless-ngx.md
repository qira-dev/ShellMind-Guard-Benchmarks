# Benchmark Report — `BM-0077` (`paperless-ngx/paperless-ngx`)

- **Repository:** [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
- **Pinned Commit:** [`1d0211b16217`](https://github.com/paperless-ngx/paperless-ngx/commit/1d0211b162172fa991bd8f9f8d64c138c4dc1d03)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 195 |
| **Symbols Indexed** | 1,478 |
| **Graph Edges** | 1,353 |
| **Entry Routes** | 18 |
| **Wall-Clock Duration** | 3,783 ms (3.78 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 2 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/paperless-ngx/paperless-ngx.git /tmp/repro-BM-0077
smg scan /tmp/repro-BM-0077 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
