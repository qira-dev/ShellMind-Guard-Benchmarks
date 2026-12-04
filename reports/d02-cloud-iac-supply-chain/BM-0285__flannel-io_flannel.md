# Benchmark Report — `BM-0285` (`flannel-io/flannel`)

- **Repository:** [flannel-io/flannel](https://github.com/flannel-io/flannel)
- **Pinned Commit:** [`e24fb49ffb74`](https://github.com/flannel-io/flannel/commit/e24fb49ffb7427dcd4e2749e1236f3095e169787)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 188 |
| **Graph Edges** | 223 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 464 ms (0.46 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 5 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 4 |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/flannel-io/flannel.git /tmp/repro-BM-0285
smg scan /tmp/repro-BM-0285 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
