# Benchmark Report — `BM-0748` (`IBM/detect-secrets`)

- **Repository:** [IBM/detect-secrets](https://github.com/IBM/detect-secrets)
- **Pinned Commit:** [`f4b775c5c7ad`](https://github.com/IBM/detect-secrets/commit/f4b775c5c7adcebba29eb6d8bd3f641181ee4bfe)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 54 |
| **Symbols Indexed** | 278 |
| **Graph Edges** | 252 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 522 ms (0.52 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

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
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/IBM/detect-secrets.git /tmp/repro-BM-0748
smg scan /tmp/repro-BM-0748 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
