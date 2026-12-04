# Benchmark Report — `BM-0032` (`remix-run/react-router`)

- **Repository:** [remix-run/react-router](https://github.com/remix-run/react-router)
- **Pinned Commit:** [`841342556282`](https://github.com/remix-run/react-router/commit/841342556282fb20f62083de94ed1cedd97b290b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 76 |
| **Symbols Indexed** | 788 |
| **Graph Edges** | 1,612 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,254 ms (3.25 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 5 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 7 |
| `LOW` | 4 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 11 |
| `SMG-XSS-001` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/remix-run/react-router.git /tmp/repro-BM-0032
smg scan /tmp/repro-BM-0032 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
