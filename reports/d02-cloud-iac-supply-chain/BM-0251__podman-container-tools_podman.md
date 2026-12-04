# Benchmark Report — `BM-0251` (`podman-container-tools/podman`)

- **Repository:** [podman-container-tools/podman](https://github.com/podman-container-tools/podman)
- **Pinned Commit:** [`bcab6c9b5aaa`](https://github.com/podman-container-tools/podman/commit/bcab6c9b5aaa8cf823180901f61338975c5b1bf9)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:48:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 639 |
| **Graph Edges** | 1,440 |
| **Entry Routes** | 95 |
| **Wall-Clock Duration** | 1,885 ms (1.89 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/podman-container-tools/podman.git /tmp/repro-BM-0251
smg scan /tmp/repro-BM-0251 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
