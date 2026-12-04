# Benchmark Report — `BM-0755` (`AzureAD/microsoft-authentication-library-for-python`)

- **Repository:** [AzureAD/microsoft-authentication-library-for-python](https://github.com/AzureAD/microsoft-authentication-library-for-python)
- **Pinned Commit:** [`efe27a1d160c`](https://github.com/AzureAD/microsoft-authentication-library-for-python/commit/efe27a1d160cd9acf15daa3d86dd588a873b0eb6)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 24 |
| **Symbols Indexed** | 302 |
| **Graph Edges** | 347 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 756 ms (0.76 s) |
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
| `SMG-CFG-XXE` | 2 |
| `SMG-CFG-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/AzureAD/microsoft-authentication-library-for-python.git /tmp/repro-BM-0755
smg scan /tmp/repro-BM-0755 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
