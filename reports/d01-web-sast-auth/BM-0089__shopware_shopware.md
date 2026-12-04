# Benchmark Report — `BM-0089` (`shopware/shopware`)

- **Repository:** [shopware/shopware](https://github.com/shopware/shopware)
- **Pinned Commit:** [`b94396af6ed6`](https://github.com/shopware/shopware/commit/b94396af6ed6a6a0f45fe67e9c7ab5b046ab21a0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-29`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,426 |
| **Symbols Indexed** | 6,398 |
| **Graph Edges** | 11,765 |
| **Entry Routes** | 148 |
| **Wall-Clock Duration** | 4,453 ms (4.45 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 19 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 19 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 16 |
| `SMG-IDOR-001` | 2 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/shopware/shopware.git /tmp/repro-BM-0089
smg scan /tmp/repro-BM-0089 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
