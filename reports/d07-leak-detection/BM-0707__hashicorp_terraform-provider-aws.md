# Benchmark Report — `BM-0707` (`hashicorp/terraform-provider-aws`)

- **Repository:** [hashicorp/terraform-provider-aws](https://github.com/hashicorp/terraform-provider-aws)
- **Pinned Commit:** [`68ba7818e9fa`](https://github.com/hashicorp/terraform-provider-aws/commit/68ba7818e9fa710271d35575128d2b165568a354)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:55:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 80 |
| **Symbols Indexed** | 618 |
| **Graph Edges** | 635 |
| **Entry Routes** | 88 |
| **Wall-Clock Duration** | 1,170 ms (1.17 s) |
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
git clone --depth 1 https://github.com/hashicorp/terraform-provider-aws.git /tmp/repro-BM-0707
smg scan /tmp/repro-BM-0707 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
