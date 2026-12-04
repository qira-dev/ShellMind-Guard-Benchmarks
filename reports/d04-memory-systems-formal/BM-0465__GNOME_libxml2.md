# Benchmark Report — `BM-0465` (`GNOME/libxml2`)

- **Repository:** [GNOME/libxml2](https://github.com/GNOME/libxml2)
- **Pinned Commit:** [`9efd021b6b7a`](https://github.com/GNOME/libxml2/commit/9efd021b6b7a7d8fba15386aadf83a5632725463)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 240 |
| **Symbols Indexed** | 3,468 |
| **Graph Edges** | 8,859 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,702 ms (6.70 s) |
| **Total Findings** | **47** |
| **Confirmed / Heuristic** | 12 / 35 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 32 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 35 |
| `SMG-ENG-LEAK` | 6 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-ENG-INT` | 2 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/GNOME/libxml2.git /tmp/repro-BM-0465
smg scan /tmp/repro-BM-0465 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
