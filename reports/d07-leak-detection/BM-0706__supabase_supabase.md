# Benchmark Report — `BM-0706` (`supabase/supabase`)

- **Repository:** [supabase/supabase](https://github.com/supabase/supabase)
- **Pinned Commit:** [`d27060ca6338`](https://github.com/supabase/supabase/commit/d27060ca63381c7d420fe408ace509558dbc0697)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:55:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 58 |
| **Symbols Indexed** | 190 |
| **Graph Edges** | 251 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 338 ms (0.34 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 9 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-001` | 4 |
| `SMG-CFG-DOCKER` | 3 |
| `SMG-SEC-STRIPE` | 2 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/supabase/supabase.git /tmp/repro-BM-0706
smg scan /tmp/repro-BM-0706 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
