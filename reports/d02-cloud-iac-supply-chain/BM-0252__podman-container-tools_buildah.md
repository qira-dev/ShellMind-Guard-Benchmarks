# Benchmark Report — `BM-0252` (`podman-container-tools/buildah`)

- **Repository:** [podman-container-tools/buildah](https://github.com/podman-container-tools/buildah)
- **Pinned Commit:** [`13bbf6388a3c`](https://github.com/podman-container-tools/buildah/commit/13bbf6388a3cbe1a33a4abd2dad85576d3751292)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:48:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 471 |
| **Symbols Indexed** | 1,177 |
| **Graph Edges** | 1,921 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 4,667 ms (4.67 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 6 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 6 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 7 |
| `SMG-ENG-DEADLOCK` | 5 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/podman-container-tools/buildah.git /tmp/repro-BM-0252
smg scan /tmp/repro-BM-0252 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
