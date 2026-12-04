# Benchmark Report — `BM-0188` (`Bridgecrewio/cfngoat`)

- **Repository:** [Bridgecrewio/cfngoat](https://github.com/Bridgecrewio/cfngoat)
- **Pinned Commit:** [`0c09b69cfc3d`](https://github.com/Bridgecrewio/cfngoat/commit/0c09b69cfc3dbc6cb3ef01883415c35c588ced48)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,174 ms (1.17 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-SEC-AWS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Bridgecrewio/cfngoat.git /tmp/repro-BM-0188
smg scan /tmp/repro-BM-0188 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
