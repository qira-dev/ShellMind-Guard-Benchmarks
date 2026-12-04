# Benchmark Report — `BM-0747` (`GitGuardian/ggshield`)

- **Repository:** [GitGuardian/ggshield](https://github.com/GitGuardian/ggshield)
- **Pinned Commit:** [`014f60840865`](https://github.com/GitGuardian/ggshield/commit/014f608408655163e2002045563a4df24251a9ff)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 71 |
| **Symbols Indexed** | 525 |
| **Graph Edges** | 431 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 598 ms (0.60 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/GitGuardian/ggshield.git /tmp/repro-BM-0747
smg scan /tmp/repro-BM-0747 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
