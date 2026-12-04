# Benchmark Report — `BM-0293` (`chainguard-dev/melange`)

- **Repository:** [chainguard-dev/melange](https://github.com/chainguard-dev/melange)
- **Pinned Commit:** [`cb960fdf278c`](https://github.com/chainguard-dev/melange/commit/cb960fdf278cdeef1d62c868478ce0321b42f673)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 71 |
| **Symbols Indexed** | 218 |
| **Graph Edges** | 218 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 781 ms (0.78 s) |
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
git clone --depth 1 https://github.com/chainguard-dev/melange.git /tmp/repro-BM-0293
smg scan /tmp/repro-BM-0293 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
