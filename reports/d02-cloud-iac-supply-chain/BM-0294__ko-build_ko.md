# Benchmark Report — `BM-0294` (`ko-build/ko`)

- **Repository:** [ko-build/ko](https://github.com/ko-build/ko)
- **Pinned Commit:** [`fd148609b84d`](https://github.com/ko-build/ko/commit/fd148609b84d5c34c4e709874e929e9a2348f1ce)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 13 |
| **Symbols Indexed** | 98 |
| **Graph Edges** | 127 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 498 ms (0.50 s) |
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
git clone --depth 1 https://github.com/ko-build/ko.git /tmp/repro-BM-0294
smg scan /tmp/repro-BM-0294 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
