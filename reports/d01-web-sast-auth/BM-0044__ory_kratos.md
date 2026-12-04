# Benchmark Report — `BM-0044` (`ory/kratos`)

- **Repository:** [ory/kratos](https://github.com/ory/kratos)
- **Pinned Commit:** [`b86338da04a0`](https://github.com/ory/kratos/commit/b86338da04a040247a07f46100a86dcfb3875909)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 749 |
| **Symbols Indexed** | 1,276 |
| **Graph Edges** | 1,504 |
| **Entry Routes** | 61 |
| **Wall-Clock Duration** | 1,797 ms (1.80 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ory/kratos.git /tmp/repro-BM-0044
smg scan /tmp/repro-BM-0044 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
