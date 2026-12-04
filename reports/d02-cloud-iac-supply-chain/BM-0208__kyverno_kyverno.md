# Benchmark Report — `BM-0208` (`kyverno/kyverno`)

- **Repository:** [kyverno/kyverno](https://github.com/kyverno/kyverno)
- **Pinned Commit:** [`d779c0f58da7`](https://github.com/kyverno/kyverno/commit/d779c0f58da7d29d2661fdf4cb1057413cc6811c)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 192 |
| **Symbols Indexed** | 421 |
| **Graph Edges** | 466 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 1,109 ms (1.11 s) |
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
git clone --depth 1 https://github.com/kyverno/kyverno.git /tmp/repro-BM-0208
smg scan /tmp/repro-BM-0208 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
