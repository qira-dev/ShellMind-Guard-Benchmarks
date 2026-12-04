# Benchmark Report — `BM-0045` (`authelia/authelia`)

- **Repository:** [authelia/authelia](https://github.com/authelia/authelia)
- **Pinned Commit:** [`f2cfc5ac6ca7`](https://github.com/authelia/authelia/commit/f2cfc5ac6ca77ac61ab73633433a7b2bd0d9241c)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 112 |
| **Symbols Indexed** | 1,006 |
| **Graph Edges** | 1,240 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 1,013 ms (1.01 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/authelia/authelia.git /tmp/repro-BM-0045
smg scan /tmp/repro-BM-0045 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
