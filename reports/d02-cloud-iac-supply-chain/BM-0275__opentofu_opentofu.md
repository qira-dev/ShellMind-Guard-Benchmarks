# Benchmark Report — `BM-0275` (`opentofu/opentofu`)

- **Repository:** [opentofu/opentofu](https://github.com/opentofu/opentofu)
- **Pinned Commit:** [`fdc841b6ecf7`](https://github.com/opentofu/opentofu/commit/fdc841b6ecf776868828b45a7aa54296392f8379)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 353 |
| **Symbols Indexed** | 2,210 |
| **Graph Edges** | 5,168 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 4,283 ms (4.28 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 0 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/opentofu/opentofu.git /tmp/repro-BM-0275
smg scan /tmp/repro-BM-0275 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
