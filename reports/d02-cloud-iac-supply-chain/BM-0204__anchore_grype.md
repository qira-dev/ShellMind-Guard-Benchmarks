# Benchmark Report — `BM-0204` (`anchore/grype`)

- **Repository:** [anchore/grype](https://github.com/anchore/grype)
- **Pinned Commit:** [`fa6033887aae`](https://github.com/anchore/grype/commit/fa6033887aae9acbe57b21c76b4f77883a6c6d62)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:40:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 520 |
| **Symbols Indexed** | 2,433 |
| **Graph Edges** | 3,783 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 4,088 ms (4.09 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 0 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/anchore/grype.git /tmp/repro-BM-0204
smg scan /tmp/repro-BM-0204 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
