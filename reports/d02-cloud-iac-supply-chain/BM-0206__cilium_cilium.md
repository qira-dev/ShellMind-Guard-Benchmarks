# Benchmark Report — `BM-0206` (`cilium/cilium`)

- **Repository:** [cilium/cilium](https://github.com/cilium/cilium)
- **Pinned Commit:** [`426878b9e7a3`](https://github.com/cilium/cilium/commit/426878b9e7a308746945b2628f74b2ddac644506)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 332 |
| **Symbols Indexed** | 804 |
| **Graph Edges** | 757 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 1,639 ms (1.64 s) |
| **Total Findings** | **31** |
| **Confirmed / Heuristic** | 31 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 18 |
| `HIGH` | 13 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 31 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cilium/cilium.git /tmp/repro-BM-0206
smg scan /tmp/repro-BM-0206 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
