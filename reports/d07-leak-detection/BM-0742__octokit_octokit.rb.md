# Benchmark Report — `BM-0742` (`octokit/octokit.rb`)

- **Repository:** [octokit/octokit.rb](https://github.com/octokit/octokit.rb)
- **Pinned Commit:** [`6d02a4b506aa`](https://github.com/octokit/octokit.rb/commit/6d02a4b506aaf6a6b6b1a04e065dd23c697275ce)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 83 |
| **Symbols Indexed** | 694 |
| **Graph Edges** | 792 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 478 ms (0.48 s) |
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
git clone --depth 1 https://github.com/octokit/octokit.rb.git /tmp/repro-BM-0742
smg scan /tmp/repro-BM-0742 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
