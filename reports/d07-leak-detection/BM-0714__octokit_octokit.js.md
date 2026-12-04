# Benchmark Report — `BM-0714` (`octokit/octokit.js`)

- **Repository:** [octokit/octokit.js](https://github.com/octokit/octokit.js)
- **Pinned Commit:** [`fa21b9e783c2`](https://github.com/octokit/octokit.js/commit/fa21b9e783c2aee32425abdad5eff2b6632f701b)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 6 |
| **Graph Edges** | 2 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 194 ms (0.19 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/octokit/octokit.js.git /tmp/repro-BM-0714
smg scan /tmp/repro-BM-0714 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
