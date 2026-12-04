# Benchmark Report — `BM-0249` (`containerd/containerd`)

- **Repository:** [containerd/containerd](https://github.com/containerd/containerd)
- **Pinned Commit:** [`14d0cedc9c54`](https://github.com/containerd/containerd/commit/14d0cedc9c54f319c07a09fb133f18c86fa57a72)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:48:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 253 |
| **Graph Edges** | 373 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 524 ms (0.52 s) |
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
git clone --depth 1 https://github.com/containerd/containerd.git /tmp/repro-BM-0249
smg scan /tmp/repro-BM-0249 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
