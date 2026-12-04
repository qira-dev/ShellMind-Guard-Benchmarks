# Benchmark Report — `BM-0096` (`snyk-labs/nodejs-goof`)

- **Repository:** [snyk-labs/nodejs-goof](https://github.com/snyk-labs/nodejs-goof)
- **Pinned Commit:** [`add14ba59e98`](https://github.com/snyk-labs/nodejs-goof/commit/add14ba59e98240d9e00a235dd7d42cd61ae9912)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-36`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 54 |
| **Graph Edges** | 6 |
| **Entry Routes** | 18 |
| **Wall-Clock Duration** | 2,463 ms (2.46 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 3 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 11 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 11 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/snyk-labs/nodejs-goof.git /tmp/repro-BM-0096
smg scan /tmp/repro-BM-0096 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
