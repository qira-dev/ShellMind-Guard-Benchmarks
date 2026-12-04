# Benchmark Report — `BM-0425` (`curl/curl`)

- **Repository:** [curl/curl](https://github.com/curl/curl)
- **Pinned Commit:** [`264991c1ca73`](https://github.com/curl/curl/commit/264991c1ca7398141d5d603e792ca0974cea0854)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:08:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,202 |
| **Symbols Indexed** | 6,089 |
| **Graph Edges** | 11,004 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 14,247 ms (14.25 s) |
| **Total Findings** | **107** |
| **Confirmed / Heuristic** | 28 / 79 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 89 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 51 |
| `SMG-SSRF-001` | 36 |
| `SMG-ENG-INT` | 16 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/curl/curl.git /tmp/repro-BM-0425
smg scan /tmp/repro-BM-0425 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
