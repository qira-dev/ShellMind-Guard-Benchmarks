# Benchmark Report — `BM-0659` (`cloudflare/cfssl`)

- **Repository:** [cloudflare/cfssl](https://github.com/cloudflare/cfssl)
- **Pinned Commit:** [`e67926cc38c8`](https://github.com/cloudflare/cfssl/commit/e67926cc38c87f38a7c11a2d77d6d46b72163b3b)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 9 |
| **Symbols Indexed** | 74 |
| **Graph Edges** | 48 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 302 ms (0.30 s) |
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
git clone --depth 1 https://github.com/cloudflare/cfssl.git /tmp/repro-BM-0659
smg scan /tmp/repro-BM-0659 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
