# Benchmark Report — `BM-0105` (`lucia-auth/lucia`)

- **Repository:** [lucia-auth/lucia](https://github.com/lucia-auth/lucia)
- **Pinned Commit:** [`e1ef2bc66a07`](https://github.com/lucia-auth/lucia/commit/e1ef2bc66a070f61813ed03d25c1ba8061c4d9f0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 0 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 875 ms (0.88 s) |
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
git clone --depth 1 https://github.com/lucia-auth/lucia.git /tmp/repro-BM-0105
smg scan /tmp/repro-BM-0105 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
