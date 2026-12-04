# Benchmark Report — `BM-0218` (`bridgecrewio/checkov`)

- **Repository:** [bridgecrewio/checkov](https://github.com/bridgecrewio/checkov)
- **Pinned Commit:** [`375ed1dc5ea2`](https://github.com/bridgecrewio/checkov/commit/375ed1dc5ea2cf679e6fa60fd4777d62d18ca1cf)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,548 |
| **Symbols Indexed** | 3,665 |
| **Graph Edges** | 866 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,599 ms (2.60 s) |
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
git clone --depth 1 https://github.com/bridgecrewio/checkov.git /tmp/repro-BM-0218
smg scan /tmp/repro-BM-0218 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
