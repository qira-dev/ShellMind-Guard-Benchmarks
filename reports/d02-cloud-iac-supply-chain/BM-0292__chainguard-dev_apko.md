# Benchmark Report — `BM-0292` (`chainguard-dev/apko`)

- **Repository:** [chainguard-dev/apko](https://github.com/chainguard-dev/apko)
- **Pinned Commit:** [`fd7eb0e7d653`](https://github.com/chainguard-dev/apko/commit/fd7eb0e7d653db8b925378a3dceb42ed2f342554)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 236 |
| **Graph Edges** | 298 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 692 ms (0.69 s) |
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
git clone --depth 1 https://github.com/chainguard-dev/apko.git /tmp/repro-BM-0292
smg scan /tmp/repro-BM-0292 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
