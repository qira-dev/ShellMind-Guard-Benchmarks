# Benchmark Report — `BM-0266` (`open-telemetry/opentelemetry-operator`)

- **Repository:** [open-telemetry/opentelemetry-operator](https://github.com/open-telemetry/opentelemetry-operator)
- **Pinned Commit:** [`c89a50889087`](https://github.com/open-telemetry/opentelemetry-operator/commit/c89a50889087ca43d4d4a5ec6bb8df8052e903cc)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 97 |
| **Symbols Indexed** | 163 |
| **Graph Edges** | 150 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 857 ms (0.86 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/open-telemetry/opentelemetry-operator.git /tmp/repro-BM-0266
smg scan /tmp/repro-BM-0266 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
