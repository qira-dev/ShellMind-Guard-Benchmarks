# Benchmark Report — `BM-0132` (`syncthing/syncthing`)

- **Repository:** [syncthing/syncthing](https://github.com/syncthing/syncthing)
- **Pinned Commit:** [`76540b6d21c8`](https://github.com/syncthing/syncthing/commit/76540b6d21c800b81bfd464459ee464b986a3bf3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-36`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 32 |
| **Symbols Indexed** | 429 |
| **Graph Edges** | 607 |
| **Entry Routes** | 63 |
| **Wall-Clock Duration** | 676 ms (0.68 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/syncthing/syncthing.git /tmp/repro-BM-0132
smg scan /tmp/repro-BM-0132 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
