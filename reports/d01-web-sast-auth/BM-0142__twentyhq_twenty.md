# Benchmark Report — `BM-0142` (`twentyhq/twenty`)

- **Repository:** [twentyhq/twenty](https://github.com/twentyhq/twenty)
- **Pinned Commit:** [`7feaaa19d693`](https://github.com/twentyhq/twenty/commit/7feaaa19d6931857d9164339fce4d462a93553f4)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:25:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 11,493 |
| **Symbols Indexed** | 19,410 |
| **Graph Edges** | 17,232 |
| **Entry Routes** | 156 |
| **Wall-Clock Duration** | 51,805 ms (51.80 s) |
| **Total Findings** | **88** |
| **Confirmed / Heuristic** | 29 / 59 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 79 |
| `MEDIUM` | 1 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 48 |
| `SMG-IDOR-001` | 10 |
| `SMG-STATE-001` | 9 |
| `SMG-ZIP-001` | 4 |
| `SMG-AUTH-001` | 3 |
| `SMG-CFG-TLS` | 3 |
| `SMG-RACE-001` | 3 |
| `SMG-SQLI-MASS` | 2 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-JWT-LOGIC` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-FE-TABNAB` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/twentyhq/twenty.git /tmp/repro-BM-0142
smg scan /tmp/repro-BM-0142 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
