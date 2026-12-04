# Benchmark Report — `BM-0009` (`vercel/next.js`)

- **Repository:** [vercel/next.js](https://github.com/vercel/next.js)
- **Pinned Commit:** [`b235f788087e`](https://github.com/vercel/next.js/commit/b235f788087e28d9a3ce62b9a0a2784d54d01a90)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:57:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 531 |
| **Symbols Indexed** | 3,075 |
| **Graph Edges** | 4,390 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 10,807 ms (10.81 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 6 / 18 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 7 |
| `MEDIUM` | 4 |
| `LOW` | 13 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 17 |
| `SMG-SSRF-001` | 3 |
| `SMG-CFG-PROTO` | 2 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/vercel/next.js.git /tmp/repro-BM-0009
smg scan /tmp/repro-BM-0009 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
