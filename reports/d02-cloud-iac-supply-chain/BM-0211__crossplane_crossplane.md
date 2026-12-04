# Benchmark Report — `BM-0211` (`crossplane/crossplane`)

- **Repository:** [crossplane/crossplane](https://github.com/crossplane/crossplane)
- **Pinned Commit:** [`ced9af6c684d`](https://github.com/crossplane/crossplane/commit/ced9af6c684dc659f8b20468feb4f30595ddf279)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 99 |
| **Symbols Indexed** | 592 |
| **Graph Edges** | 739 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,283 ms (1.28 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 13 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-002` | 13 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/crossplane/crossplane.git /tmp/repro-BM-0211
smg scan /tmp/repro-BM-0211 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
