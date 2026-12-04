# Benchmark Report — `BM-0068` (`keystonejs/keystone`)

- **Repository:** [keystonejs/keystone](https://github.com/keystonejs/keystone)
- **Pinned Commit:** [`805ac0892b45`](https://github.com/keystonejs/keystone/commit/805ac0892b4547d5221b0ecfd6137744c79ff1de)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 186 |
| **Symbols Indexed** | 711 |
| **Graph Edges** | 950 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,420 ms (1.42 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 3 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 5 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 4 |
| `SMG-FE-TABNAB` | 3 |
| `SMG-API-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/keystonejs/keystone.git /tmp/repro-BM-0068
smg scan /tmp/repro-BM-0068 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
