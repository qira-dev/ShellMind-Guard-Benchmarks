# Benchmark Report — `BM-0708` (`Infisical/infisical`)

- **Repository:** [Infisical/infisical](https://github.com/Infisical/infisical)
- **Pinned Commit:** [`4aedf2dca6df`](https://github.com/Infisical/infisical/commit/4aedf2dca6dfb1ff261d0eca30fa0e54f8992760)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:55:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,868 |
| **Symbols Indexed** | 3,756 |
| **Graph Edges** | 4,015 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 28,940 ms (28.94 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 2 |
| `SMG-CFG-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Infisical/infisical.git /tmp/repro-BM-0708
smg scan /tmp/repro-BM-0708 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
