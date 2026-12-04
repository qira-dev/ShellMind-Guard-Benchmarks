# Benchmark Report — `BM-0247` (`jenkinsci/jenkins`)

- **Repository:** [jenkinsci/jenkins](https://github.com/jenkinsci/jenkins)
- **Pinned Commit:** [`a1a9353f097b`](https://github.com/jenkinsci/jenkins/commit/a1a9353f097bc10c8364cdf8e98861c4e9ef4140)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 407 |
| **Graph Edges** | 812 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 737 ms (0.74 s) |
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
git clone --depth 1 https://github.com/jenkinsci/jenkins.git /tmp/repro-BM-0247
smg scan /tmp/repro-BM-0247 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
