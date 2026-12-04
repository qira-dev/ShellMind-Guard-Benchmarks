# Benchmark Report — `BM-0255` (`GoogleContainerTools/distroless`)

- **Repository:** [GoogleContainerTools/distroless](https://github.com/GoogleContainerTools/distroless)
- **Pinned Commit:** [`ea457bda12b1`](https://github.com/GoogleContainerTools/distroless/commit/ea457bda12b1f2c454bc8801f3aecb8c05bde2f9)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 72 |
| **Symbols Indexed** | 55 |
| **Graph Edges** | 27 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 275 ms (0.28 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 9 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 12 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 9 |
| `SMG-ENG-LEAK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/GoogleContainerTools/distroless.git /tmp/repro-BM-0255
smg scan /tmp/repro-BM-0255 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
