# Benchmark Report — `BM-0693` (`cloudflare/redoctober`)

- **Repository:** [cloudflare/redoctober](https://github.com/cloudflare/redoctober)
- **Pinned Commit:** [`06fca39f75df`](https://github.com/cloudflare/redoctober/commit/06fca39f75df12c528b77f634a662e1e6b960636)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1 |
| **Symbols Indexed** | 28 |
| **Graph Edges** | 64 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 260 ms (0.26 s) |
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
git clone --depth 1 https://github.com/cloudflare/redoctober.git /tmp/repro-BM-0693
smg scan /tmp/repro-BM-0693 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
