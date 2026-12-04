# Benchmark Report — `BM-0278` (`spiffe/spire`)

- **Repository:** [spiffe/spire](https://github.com/spiffe/spire)
- **Pinned Commit:** [`d4c6c0d9ec47`](https://github.com/spiffe/spire/commit/d4c6c0d9ec4741e9274a81d05b85ef14e39fb54d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-30`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 387 |
| **Symbols Indexed** | 3,728 |
| **Graph Edges** | 6,751 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 5,121 ms (5.12 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/spiffe/spire.git /tmp/repro-BM-0278
smg scan /tmp/repro-BM-0278 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
