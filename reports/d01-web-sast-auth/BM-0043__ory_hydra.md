# Benchmark Report — `BM-0043` (`ory/hydra`)

- **Repository:** [ory/hydra](https://github.com/ory/hydra)
- **Pinned Commit:** [`4174065ffb05`](https://github.com/ory/hydra/commit/4174065ffb052799890f7480f5360a877a67ffc1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 130 |
| **Symbols Indexed** | 263 |
| **Graph Edges** | 255 |
| **Entry Routes** | 23 |
| **Wall-Clock Duration** | 549 ms (0.55 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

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
| `SMG-CFG-JWT-LOGIC` | 1 |
| `SMG-SEC-JWT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ory/hydra.git /tmp/repro-BM-0043
smg scan /tmp/repro-BM-0043 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
