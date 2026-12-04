# Benchmark Report — `BM-0018` (`actix/actix-web`)

- **Repository:** [actix/actix-web](https://github.com/actix/actix-web)
- **Pinned Commit:** [`7cc312d66b93`](https://github.com/actix/actix-web/commit/7cc312d66b93bf574bc7866a79d300a90bf34ca4)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 367 |
| **Symbols Indexed** | 3,044 |
| **Graph Edges** | 3,468 |
| **Entry Routes** | 71 |
| **Wall-Clock Duration** | 3,252 ms (3.25 s) |
| **Total Findings** | **49** |
| **Confirmed / Heuristic** | 0 / 49 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 48 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 48 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/actix/actix-web.git /tmp/repro-BM-0018
smg scan /tmp/repro-BM-0018 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
