# Benchmark Report — `BM-0263` (`rook/rook`)

- **Repository:** [rook/rook](https://github.com/rook/rook)
- **Pinned Commit:** [`b30f61a0ef2a`](https://github.com/rook/rook/commit/b30f61a0ef2a45935c47b59eac3ea3f9cb48aa11)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 246 |
| **Symbols Indexed** | 1,712 |
| **Graph Edges** | 3,107 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 3,391 ms (3.39 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 8 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 8 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rook/rook.git /tmp/repro-BM-0263
smg scan /tmp/repro-BM-0263 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
