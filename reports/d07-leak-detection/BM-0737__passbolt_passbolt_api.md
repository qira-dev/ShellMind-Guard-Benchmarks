# Benchmark Report — `BM-0737` (`passbolt/passbolt_api`)

- **Repository:** [passbolt/passbolt_api](https://github.com/passbolt/passbolt_api)
- **Pinned Commit:** [`87281294c234`](https://github.com/passbolt/passbolt_api/commit/87281294c234653b9872b58e3bbcbab42493a71d)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 88 |
| **Symbols Indexed** | 306 |
| **Graph Edges** | 279 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 432 ms (0.43 s) |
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
git clone --depth 1 https://github.com/passbolt/passbolt_api.git /tmp/repro-BM-0737
smg scan /tmp/repro-BM-0737 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
