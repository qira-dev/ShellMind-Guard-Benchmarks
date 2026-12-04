# Benchmark Report — `BM-0726` (`googleapis/google-cloud-go`)

- **Repository:** [googleapis/google-cloud-go](https://github.com/googleapis/google-cloud-go)
- **Pinned Commit:** [`a5e9ef8833d0`](https://github.com/googleapis/google-cloud-go/commit/a5e9ef8833d0277614fee11fcd23441b4c531b0e)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 71 |
| **Symbols Indexed** | 406 |
| **Graph Edges** | 656 |
| **Entry Routes** | 11 |
| **Wall-Clock Duration** | 1,024 ms (1.02 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-PKCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/googleapis/google-cloud-go.git /tmp/repro-BM-0726
smg scan /tmp/repro-BM-0726 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
