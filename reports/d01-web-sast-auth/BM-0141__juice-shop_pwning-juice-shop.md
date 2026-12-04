# Benchmark Report — `BM-0141` (`juice-shop/pwning-juice-shop`)

- **Repository:** [juice-shop/pwning-juice-shop](https://github.com/juice-shop/pwning-juice-shop)
- **Pinned Commit:** [`dc079b784a28`](https://github.com/juice-shop/pwning-juice-shop/commit/dc079b784a28ac66b3fc447a2b37c0517264f370)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-45`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 12 |
| **Symbols Indexed** | 1 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 266 ms (0.27 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/juice-shop/pwning-juice-shop.git /tmp/repro-BM-0141
smg scan /tmp/repro-BM-0141 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
