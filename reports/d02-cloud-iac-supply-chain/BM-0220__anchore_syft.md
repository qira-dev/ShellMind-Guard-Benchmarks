# Benchmark Report — `BM-0220` (`anchore/syft`)

- **Repository:** [anchore/syft](https://github.com/anchore/syft)
- **Pinned Commit:** [`d41af9e3af4d`](https://github.com/anchore/syft/commit/d41af9e3af4da70b446a806939e482e67b78794a)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 391 |
| **Symbols Indexed** | 1,763 |
| **Graph Edges** | 2,330 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 2,289 ms (2.29 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 0 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/anchore/syft.git /tmp/repro-BM-0220
smg scan /tmp/repro-BM-0220 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
