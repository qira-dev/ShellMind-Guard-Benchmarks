# Benchmark Report — `BM-0259` (`kubernetes-sigs/secrets-store-csi-driver`)

- **Repository:** [kubernetes-sigs/secrets-store-csi-driver](https://github.com/kubernetes-sigs/secrets-store-csi-driver)
- **Pinned Commit:** [`e3d1a534319c`](https://github.com/kubernetes-sigs/secrets-store-csi-driver/commit/e3d1a534319cc8d1750cffda1dfeae15f91ac09f)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 82 |
| **Graph Edges** | 44 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 284 ms (0.28 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-K8S-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubernetes-sigs/secrets-store-csi-driver.git /tmp/repro-BM-0259
smg scan /tmp/repro-BM-0259 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
