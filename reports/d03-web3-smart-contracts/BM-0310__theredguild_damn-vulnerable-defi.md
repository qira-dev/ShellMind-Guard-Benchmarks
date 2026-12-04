# Benchmark Report — `BM-0310` (`theredguild/damn-vulnerable-defi`)

- **Repository:** [theredguild/damn-vulnerable-defi](https://github.com/theredguild/damn-vulnerable-defi)
- **Pinned Commit:** [`64fddf9f96de`](https://github.com/theredguild/damn-vulnerable-defi/commit/64fddf9f96de2782f8868898d68673acb295119c)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 84 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 507 ms (0.51 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 11 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 4 |
| `SMG-WEB3-ROUNDING` | 3 |
| `SMG-CICD-001` | 2 |
| `SMG-WEB3-ORACLE` | 2 |
| `SMG-WEB3-ERC4626-INFLATION` | 1 |
| `SMG-WEB3-FLASHLOAN-AUTH` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/theredguild/damn-vulnerable-defi.git /tmp/repro-BM-0310
smg scan /tmp/repro-BM-0310 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
