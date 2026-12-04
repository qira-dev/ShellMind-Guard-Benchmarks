# Benchmark Report — `BM-0928` (`FossifyOrg/Gallery`)

- **Repository:** [FossifyOrg/Gallery](https://github.com/FossifyOrg/Gallery)
- **Pinned Commit:** [`18e69d63eca3`](https://github.com/FossifyOrg/Gallery/commit/18e69d63eca307782ebfd5faf4fb2bc24b710c30)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:25:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 116 |
| **Symbols Indexed** | 1,184 |
| **Graph Edges** | 1,809 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,974 ms (1.97 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 12 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 9 |
| `SMG-PATH-001` | 3 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FossifyOrg/Gallery.git /tmp/repro-BM-0928
smg scan /tmp/repro-BM-0928 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
