# Benchmark Report — `BM-0647` (`bcgit/bc-java`)

- **Repository:** [bcgit/bc-java](https://github.com/bcgit/bc-java)
- **Pinned Commit:** [`118a29d930da`](https://github.com/bcgit/bc-java/commit/118a29d930da975e9c7e72126dfbd92c10fdd26f)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 529 |
| **Symbols Indexed** | 3,607 |
| **Graph Edges** | 8,460 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,312 ms (5.31 s) |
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
git clone --depth 1 https://github.com/bcgit/bc-java.git /tmp/repro-BM-0647
smg scan /tmp/repro-BM-0647 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
