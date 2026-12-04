# Benchmark Report — `BM-0098` (`logto-io/logto`)

- **Repository:** [logto-io/logto](https://github.com/logto-io/logto)
- **Pinned Commit:** [`85d15c2b413e`](https://github.com/logto-io/logto/commit/85d15c2b413e85a237dd08b30c81094e215d5d38)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:14:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 712 |
| **Symbols Indexed** | 2,417 |
| **Graph Edges** | 2,208 |
| **Entry Routes** | 259 |
| **Wall-Clock Duration** | 8,601 ms (8.60 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 26 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 22 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 18 |
| `SMG-CFG-COOKIE` | 4 |
| `SMG-PATH-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/logto-io/logto.git /tmp/repro-BM-0098
smg scan /tmp/repro-BM-0098 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
