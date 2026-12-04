# Benchmark Report — `BM-0203` (`google/osv-scanner`)

- **Repository:** [google/osv-scanner](https://github.com/google/osv-scanner)
- **Pinned Commit:** [`1de24e6f3d3d`](https://github.com/google/osv-scanner/commit/1de24e6f3d3d3801187a0f8a9cefea72b1bb352c)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:40:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 188 |
| **Symbols Indexed** | 785 |
| **Graph Edges** | 962 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 1,587 ms (1.59 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 5 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 4 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/google/osv-scanner.git /tmp/repro-BM-0203
smg scan /tmp/repro-BM-0203 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
