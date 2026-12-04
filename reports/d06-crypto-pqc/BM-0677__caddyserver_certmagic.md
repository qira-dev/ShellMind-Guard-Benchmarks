# Benchmark Report — `BM-0677` (`caddyserver/certmagic`)

- **Repository:** [caddyserver/certmagic](https://github.com/caddyserver/certmagic)
- **Pinned Commit:** [`a40b9dfa0521`](https://github.com/caddyserver/certmagic/commit/a40b9dfa052143f0132ed29e811d4ae166839471)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 29 |
| **Symbols Indexed** | 326 |
| **Graph Edges** | 864 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 703 ms (0.70 s) |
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
git clone --depth 1 https://github.com/caddyserver/certmagic.git /tmp/repro-BM-0677
smg scan /tmp/repro-BM-0677 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
