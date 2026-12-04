# Benchmark Report — `BM-0284` (`projectcalico/calico`)

- **Repository:** [projectcalico/calico](https://github.com/projectcalico/calico)
- **Pinned Commit:** [`0006148b74ca`](https://github.com/projectcalico/calico/commit/0006148b74ca53c8677d864e1eee27a45c2c654a)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 58 |
| **Symbols Indexed** | 166 |
| **Graph Edges** | 227 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 421 ms (0.42 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 16 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 16 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/projectcalico/calico.git /tmp/repro-BM-0284
smg scan /tmp/repro-BM-0284 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
