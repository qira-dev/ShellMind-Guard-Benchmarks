# Benchmark Report — `BM-0446` (`caddyserver/caddy`)

- **Repository:** [caddyserver/caddy](https://github.com/caddyserver/caddy)
- **Pinned Commit:** [`23ef0d17ecbf`](https://github.com/caddyserver/caddy/commit/23ef0d17ecbf79da414e48e2918886d4d1356d34)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:14:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 122 |
| **Symbols Indexed** | 1,327 |
| **Graph Edges** | 2,354 |
| **Entry Routes** | 35 |
| **Wall-Clock Duration** | 1,906 ms (1.91 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 2 |
| `SMG-CFG-COOKIE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/caddyserver/caddy.git /tmp/repro-BM-0446
smg scan /tmp/repro-BM-0446 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
