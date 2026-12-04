# Benchmark Report — `BM-0236` (`siderolabs/talos`)

- **Repository:** [siderolabs/talos](https://github.com/siderolabs/talos)
- **Pinned Commit:** [`dd07d4be3030`](https://github.com/siderolabs/talos/commit/dd07d4be3030082468c5b645b798eca1041d7070)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,378 |
| **Symbols Indexed** | 8,685 |
| **Graph Edges** | 8,258 |
| **Entry Routes** | 20 |
| **Wall-Clock Duration** | 19,461 ms (19.46 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 4 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 7 |
| `SMG-CFG-TLS` | 2 |
| `SMG-ENG-DEADLOCK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/siderolabs/talos.git /tmp/repro-BM-0236
smg scan /tmp/repro-BM-0236 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
