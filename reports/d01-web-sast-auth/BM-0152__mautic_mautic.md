# Benchmark Report — `BM-0152` (`mautic/mautic`)

- **Repository:** [mautic/mautic](https://github.com/mautic/mautic)
- **Pinned Commit:** [`75ff0d78da3b`](https://github.com/mautic/mautic/commit/75ff0d78da3ba8ff98a8c76c6efe01dd57807783)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 158 |
| **Symbols Indexed** | 751 |
| **Graph Edges** | 849 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,155 ms (1.16 s) |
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
git clone --depth 1 https://github.com/mautic/mautic.git /tmp/repro-BM-0152
smg scan /tmp/repro-BM-0152 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
