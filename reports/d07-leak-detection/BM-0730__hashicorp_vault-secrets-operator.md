# Benchmark Report — `BM-0730` (`hashicorp/vault-secrets-operator`)

- **Repository:** [hashicorp/vault-secrets-operator](https://github.com/hashicorp/vault-secrets-operator)
- **Pinned Commit:** [`ade4f948881d`](https://github.com/hashicorp/vault-secrets-operator/commit/ade4f948881d5d14822f56b44e2de0d6ea8217a6)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 15 |
| **Symbols Indexed** | 134 |
| **Graph Edges** | 329 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 412 ms (0.41 s) |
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
git clone --depth 1 https://github.com/hashicorp/vault-secrets-operator.git /tmp/repro-BM-0730
smg scan /tmp/repro-BM-0730 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
