# Benchmark Report — `BM-0298` (`cdxgen/cdxgen`)

- **Repository:** [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen)
- **Pinned Commit:** [`8bb1f9154855`](https://github.com/cdxgen/cdxgen/commit/8bb1f9154855620a8c1a5a6623603a3f9ab6b7ee)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,198 |
| **Symbols Indexed** | 8,774 |
| **Graph Edges** | 15,353 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 31,671 ms (31.67 s) |
| **Total Findings** | **66** |
| **Confirmed / Heuristic** | 10 / 56 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 49 |
| `LOW` | 5 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-GITHUB` | 29 |
| `SMG-SEC-APIKEY` | 10 |
| `SMG-CRYPTO-001` | 9 |
| `SMG-FE-ERR` | 5 |
| `SMG-SEC-DBURI` | 5 |
| `SMG-SEC-STRIPE` | 4 |
| `SMG-DOS-001` | 2 |
| `SMG-CFG-TLS` | 1 |
| `SMG-SEC-AWS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cdxgen/cdxgen.git /tmp/repro-BM-0298
smg scan /tmp/repro-BM-0298 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
