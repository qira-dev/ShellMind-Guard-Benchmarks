# Benchmark Report — `BM-0739` (`zalando/zally`)

- **Repository:** [zalando/zally](https://github.com/zalando/zally)
- **Pinned Commit:** [`6846db565d5d`](https://github.com/zalando/zally/commit/6846db565d5d7508754516b3aad7a25aa603a9f5)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 203 |
| **Symbols Indexed** | 388 |
| **Graph Edges** | 460 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 540 ms (0.54 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-CSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zalando/zally.git /tmp/repro-BM-0739
smg scan /tmp/repro-BM-0739 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
