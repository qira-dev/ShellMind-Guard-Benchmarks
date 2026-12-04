# Benchmark Report — `BM-0271` (`terraform-google-modules/terraform-google-iam`)

- **Repository:** [terraform-google-modules/terraform-google-iam](https://github.com/terraform-google-modules/terraform-google-iam)
- **Pinned Commit:** [`9b9eacfa2b4f`](https://github.com/terraform-google-modules/terraform-google-iam/commit/9b9eacfa2b4f849b5ef183cf5124b1e72aa72363)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 234 |
| **Symbols Indexed** | 185 |
| **Graph Edges** | 63 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 389 ms (0.39 s) |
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
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-iam.git /tmp/repro-BM-0271
smg scan /tmp/repro-BM-0271 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
