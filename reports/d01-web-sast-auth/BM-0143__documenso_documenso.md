# Benchmark Report — `BM-0143` (`documenso/documenso`)

- **Repository:** [documenso/documenso](https://github.com/documenso/documenso)
- **Pinned Commit:** [`c1ab97e72991`](https://github.com/documenso/documenso/commit/c1ab97e729916bab8794be59ac16c0e0598ae0a8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:26:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 919 |
| **Symbols Indexed** | 1,530 |
| **Graph Edges** | 704 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,972 ms (9.97 s) |
| **Total Findings** | **31** |
| **Confirmed / Heuristic** | 18 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 8 |
| `MEDIUM` | 2 |
| `LOW` | 21 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-TABNAB` | 12 |
| `SMG-FE-ERR` | 10 |
| `SMG-XSS-001` | 4 |
| `SMG-STATE-001` | 3 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/documenso/documenso.git /tmp/repro-BM-0143
smg scan /tmp/repro-BM-0143 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
