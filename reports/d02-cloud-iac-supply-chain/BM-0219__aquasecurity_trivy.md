# Benchmark Report — `BM-0219` (`aquasecurity/trivy`)

- **Repository:** [aquasecurity/trivy](https://github.com/aquasecurity/trivy)
- **Pinned Commit:** [`4670659fafa2`](https://github.com/aquasecurity/trivy/commit/4670659fafa2770aa1b3d27e06b10cd4b3f175e9)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 171 |
| **Symbols Indexed** | 1,032 |
| **Graph Edges** | 930 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 1,051 ms (1.05 s) |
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
git clone --depth 1 https://github.com/aquasecurity/trivy.git /tmp/repro-BM-0219
smg scan /tmp/repro-BM-0219 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
