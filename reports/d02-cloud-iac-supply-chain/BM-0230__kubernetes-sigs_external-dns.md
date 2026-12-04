# Benchmark Report — `BM-0230` (`kubernetes-sigs/external-dns`)

- **Repository:** [kubernetes-sigs/external-dns](https://github.com/kubernetes-sigs/external-dns)
- **Pinned Commit:** [`8d9eb723d275`](https://github.com/kubernetes-sigs/external-dns/commit/8d9eb723d275ea41f25623ed708894deb04b2672)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 32 |
| **Symbols Indexed** | 21 |
| **Graph Edges** | 18 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 267 ms (0.27 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/external-dns.git /tmp/repro-BM-0230
smg scan /tmp/repro-BM-0230 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
