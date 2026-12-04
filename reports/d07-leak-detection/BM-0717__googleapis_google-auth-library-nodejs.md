# Benchmark Report — `BM-0717` (`googleapis/google-auth-library-nodejs`)

- **Repository:** [googleapis/google-auth-library-nodejs](https://github.com/googleapis/google-auth-library-nodejs)
- **Pinned Commit:** [`a95b8272197f`](https://github.com/googleapis/google-auth-library-nodejs/commit/a95b8272197f35453d1647eed85be475d51474c9)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 226 |
| **Graph Edges** | 223 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 490 ms (0.49 s) |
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
git clone --depth 1 https://github.com/googleapis/google-auth-library-nodejs.git /tmp/repro-BM-0717
smg scan /tmp/repro-BM-0717 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
