# Benchmark Report — `BM-0696` (`jpadilla/pyjwt`)

- **Repository:** [jpadilla/pyjwt](https://github.com/jpadilla/pyjwt)
- **Pinned Commit:** [`0d231bfe088f`](https://github.com/jpadilla/pyjwt/commit/0d231bfe088fc9af9a102ad04533daa50cbb2ac5)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 12 |
| **Symbols Indexed** | 132 |
| **Graph Edges** | 89 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 241 ms (0.24 s) |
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
git clone --depth 1 https://github.com/jpadilla/pyjwt.git /tmp/repro-BM-0696
smg scan /tmp/repro-BM-0696 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
