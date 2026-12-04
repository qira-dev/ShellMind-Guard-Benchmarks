# Benchmark Report — `BM-0209` (`open-policy-agent/opa`)

- **Repository:** [open-policy-agent/opa](https://github.com/open-policy-agent/opa)
- **Pinned Commit:** [`218979c7e058`](https://github.com/open-policy-agent/opa/commit/218979c7e058b2b9769a6260be34b0271ed58736)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 501 |
| **Graph Edges** | 789 |
| **Entry Routes** | 50 |
| **Wall-Clock Duration** | 1,501 ms (1.50 s) |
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
git clone --depth 1 https://github.com/open-policy-agent/opa.git /tmp/repro-BM-0209
smg scan /tmp/repro-BM-0209 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
