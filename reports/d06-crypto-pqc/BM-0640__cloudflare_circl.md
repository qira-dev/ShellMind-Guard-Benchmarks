# Benchmark Report — `BM-0640` (`cloudflare/circl`)

- **Repository:** [cloudflare/circl](https://github.com/cloudflare/circl)
- **Pinned Commit:** [`31be93db4772`](https://github.com/cloudflare/circl/commit/31be93db4772d9482a06c44eb2ed134fdacd2a2b)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:48:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 107 |
| **Symbols Indexed** | 1,142 |
| **Graph Edges** | 2,423 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,027 ms (1.03 s) |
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
git clone --depth 1 https://github.com/cloudflare/circl.git /tmp/repro-BM-0640
smg scan /tmp/repro-BM-0640 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
