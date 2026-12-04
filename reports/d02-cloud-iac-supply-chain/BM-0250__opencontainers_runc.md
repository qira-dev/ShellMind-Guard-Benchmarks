# Benchmark Report — `BM-0250` (`opencontainers/runc`)

- **Repository:** [opencontainers/runc](https://github.com/opencontainers/runc)
- **Pinned Commit:** [`3942c4358e5d`](https://github.com/opencontainers/runc/commit/3942c4358e5d29aaf7e18b4d0ec92bdd6cb2a117)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:48:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 93 |
| **Symbols Indexed** | 531 |
| **Graph Edges** | 853 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 853 ms (0.85 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 3 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 3 |
| `SMG-CMDI-001` | 1 |
| `SMG-ENG-INT` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/opencontainers/runc.git /tmp/repro-BM-0250
smg scan /tmp/repro-BM-0250 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
