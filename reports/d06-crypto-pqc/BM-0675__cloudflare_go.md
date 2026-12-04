# Benchmark Report — `BM-0675` (`cloudflare/go`)

- **Repository:** [cloudflare/go](https://github.com/cloudflare/go)
- **Pinned Commit:** [`37bc41c6ff79`](https://github.com/cloudflare/go/commit/37bc41c6ff79507200a315b72834fce6ca427a7e)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 443 |
| **Graph Edges** | 1,291 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,009 ms (1.01 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 11 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 8 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 7 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-TLS` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cloudflare/go.git /tmp/repro-BM-0675
smg scan /tmp/repro-BM-0675 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
