# Benchmark Report — `BM-0262` (`longhorn/longhorn-manager`)

- **Repository:** [longhorn/longhorn-manager](https://github.com/longhorn/longhorn-manager)
- **Pinned Commit:** [`cec1f1f70c3b`](https://github.com/longhorn/longhorn-manager/commit/cec1f1f70c3b8237eff4af9cdee945bf6b17fda6)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 344 |
| **Symbols Indexed** | 3,875 |
| **Graph Edges** | 4,137 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 10,359 ms (10.36 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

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
| `SMG-ENG-DEADLOCK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/longhorn/longhorn-manager.git /tmp/repro-BM-0262
smg scan /tmp/repro-BM-0262 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
