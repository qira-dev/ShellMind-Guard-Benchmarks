# Benchmark Report — `BM-0260` (`kedacore/keda`)

- **Repository:** [kedacore/keda](https://github.com/kedacore/keda)
- **Pinned Commit:** [`e156c60e7c82`](https://github.com/kedacore/keda/commit/e156c60e7c82e62c472a0bfd002a509fafdc4f52)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 153 |
| **Symbols Indexed** | 1,011 |
| **Graph Edges** | 2,456 |
| **Entry Routes** | 9 |
| **Wall-Clock Duration** | 1,579 ms (1.58 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kedacore/keda.git /tmp/repro-BM-0260
smg scan /tmp/repro-BM-0260 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
