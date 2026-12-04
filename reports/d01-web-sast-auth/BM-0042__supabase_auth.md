# Benchmark Report — `BM-0042` (`supabase/auth`)

- **Repository:** [supabase/auth](https://github.com/supabase/auth)
- **Pinned Commit:** [`0c8e2523a25d`](https://github.com/supabase/auth/commit/0c8e2523a25d295cc56ad8dda3175bb0d131fcae)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 350 |
| **Symbols Indexed** | 1,762 |
| **Graph Edges** | 4,179 |
| **Entry Routes** | 138 |
| **Wall-Clock Duration** | 1,988 ms (1.99 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 11 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 8 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/supabase/auth.git /tmp/repro-BM-0042
smg scan /tmp/repro-BM-0042 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
