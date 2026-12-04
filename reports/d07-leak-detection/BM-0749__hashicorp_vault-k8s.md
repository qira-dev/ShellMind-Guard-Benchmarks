# Benchmark Report — `BM-0749` (`hashicorp/vault-k8s`)

- **Repository:** [hashicorp/vault-k8s](https://github.com/hashicorp/vault-k8s)
- **Pinned Commit:** [`64c68e7368fe`](https://github.com/hashicorp/vault-k8s/commit/64c68e7368fe9312f0724ed4572cf068b95fc914)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 11 |
| **Symbols Indexed** | 78 |
| **Graph Edges** | 92 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 446 ms (0.45 s) |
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
git clone --depth 1 https://github.com/hashicorp/vault-k8s.git /tmp/repro-BM-0749
smg scan /tmp/repro-BM-0749 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
