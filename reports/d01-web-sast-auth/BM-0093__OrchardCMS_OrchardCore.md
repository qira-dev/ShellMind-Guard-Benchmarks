# Benchmark Report — `BM-0093` (`OrchardCMS/OrchardCore`)

- **Repository:** [OrchardCMS/OrchardCore](https://github.com/OrchardCMS/OrchardCore)
- **Pinned Commit:** [`f6d884896da0`](https://github.com/OrchardCMS/OrchardCore/commit/f6d884896da0009f6222b8f48f5bd55b675a983e)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-33`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 370 |
| **Symbols Indexed** | 709 |
| **Graph Edges** | 408 |
| **Entry Routes** | 60 |
| **Wall-Clock Duration** | 2,065 ms (2.06 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OrchardCMS/OrchardCore.git /tmp/repro-BM-0093
smg scan /tmp/repro-BM-0093 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
