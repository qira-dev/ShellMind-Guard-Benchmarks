# Benchmark Report — `BM-0295` (`buildpacks/pack`)

- **Repository:** [buildpacks/pack](https://github.com/buildpacks/pack)
- **Pinned Commit:** [`e466bfc05943`](https://github.com/buildpacks/pack/commit/e466bfc05943cdb302327b513ae9e4e9ed52ef3d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 147 |
| **Graph Edges** | 162 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 512 ms (0.51 s) |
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
git clone --depth 1 https://github.com/buildpacks/pack.git /tmp/repro-BM-0295
smg scan /tmp/repro-BM-0295 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
