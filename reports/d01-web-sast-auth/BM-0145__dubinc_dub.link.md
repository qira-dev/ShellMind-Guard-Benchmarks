# Benchmark Report — `BM-0145` (`dubinc/dub.link`)

- **Repository:** [dubinc/dub.link](https://github.com/dubinc/dub.link)
- **Pinned Commit:** [`d491d094ff6d`](https://github.com/dubinc/dub.link/commit/d491d094ff6d0285916338ce9df27a21690df4e8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:26:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 140 |
| **Symbols Indexed** | 80 |
| **Graph Edges** | 39 |
| **Entry Routes** | 23 |
| **Wall-Clock Duration** | 654 ms (0.65 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 4 |
| `SMG-CFG-CORS` | 2 |
| `SMG-RACE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dubinc/dub.link.git /tmp/repro-BM-0145
smg scan /tmp/repro-BM-0145 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
