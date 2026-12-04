# Benchmark Report — `BM-0237` (`falcosecurity/falco`)

- **Repository:** [falcosecurity/falco](https://github.com/falcosecurity/falco)
- **Pinned Commit:** [`86a8aa549286`](https://github.com/falcosecurity/falco/commit/86a8aa549286c57eeb13f1e6ac9051291dafa820)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 80 |
| **Symbols Indexed** | 329 |
| **Graph Edges** | 441 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 1,101 ms (1.10 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/falcosecurity/falco.git /tmp/repro-BM-0237
smg scan /tmp/repro-BM-0237 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
