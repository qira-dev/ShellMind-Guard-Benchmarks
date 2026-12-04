# Benchmark Report — `BM-0075` (`zitadel/zitadel`)

- **Repository:** [zitadel/zitadel](https://github.com/zitadel/zitadel)
- **Pinned Commit:** [`a97bb4d267ce`](https://github.com/zitadel/zitadel/commit/a97bb4d267ce135adfbaf5b0a0df3ede4ebc363a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 51 |
| **Symbols Indexed** | 501 |
| **Graph Edges** | 591 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 1,600 ms (1.60 s) |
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
git clone --depth 1 https://github.com/zitadel/zitadel.git /tmp/repro-BM-0075
smg scan /tmp/repro-BM-0075 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
