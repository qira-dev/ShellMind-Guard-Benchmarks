# Benchmark Report — `BM-0286` (`kubevirt/kubevirt`)

- **Repository:** [kubevirt/kubevirt](https://github.com/kubevirt/kubevirt)
- **Pinned Commit:** [`a24040a91032`](https://github.com/kubevirt/kubevirt/commit/a24040a91032de31d7c5e2ea855d6ac4717bdf52)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:42Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 125 |
| **Symbols Indexed** | 1,299 |
| **Graph Edges** | 1,700 |
| **Entry Routes** | 13 |
| **Wall-Clock Duration** | 2,588 ms (2.59 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 3 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 3 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubevirt/kubevirt.git /tmp/repro-BM-0286
smg scan /tmp/repro-BM-0286 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
