# Benchmark Report — `BM-0080` (`getsentry/sentry`)

- **Repository:** [getsentry/sentry](https://github.com/getsentry/sentry)
- **Pinned Commit:** [`4e160e60a5c2`](https://github.com/getsentry/sentry/commit/4e160e60a5c2d8c544221129310a88f40d232873)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 267 |
| **Symbols Indexed** | 1,353 |
| **Graph Edges** | 1,116 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,750 ms (1.75 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-CSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/getsentry/sentry.git /tmp/repro-BM-0080
smg scan /tmp/repro-BM-0080 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
