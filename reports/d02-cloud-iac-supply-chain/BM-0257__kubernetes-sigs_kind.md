# Benchmark Report — `BM-0257` (`kubernetes-sigs/kind`)

- **Repository:** [kubernetes-sigs/kind](https://github.com/kubernetes-sigs/kind)
- **Pinned Commit:** [`9abdf1c7b4ba`](https://github.com/kubernetes-sigs/kind/commit/9abdf1c7b4bad9d77cb985075eed3341a0abecc9)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 68 |
| **Symbols Indexed** | 289 |
| **Graph Edges** | 547 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 506 ms (0.51 s) |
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
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubernetes-sigs/kind.git /tmp/repro-BM-0257
smg scan /tmp/repro-BM-0257 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
