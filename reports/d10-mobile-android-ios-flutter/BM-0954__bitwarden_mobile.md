# Benchmark Report — `BM-0954` (`bitwarden/mobile`)

- **Repository:** [bitwarden/mobile](https://github.com/bitwarden/mobile)
- **Pinned Commit:** [`b543459f8d71`](https://github.com/bitwarden/mobile/commit/b543459f8d71324aa11914da1e6f6ad3d7abce54)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:30:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 666 |
| **Symbols Indexed** | 2,014 |
| **Graph Edges** | 3,336 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,868 ms (3.87 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bitwarden/mobile.git /tmp/repro-BM-0954
smg scan /tmp/repro-BM-0954 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
