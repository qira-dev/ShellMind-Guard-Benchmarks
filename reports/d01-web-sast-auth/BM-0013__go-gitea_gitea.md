# Benchmark Report — `BM-0013` (`go-gitea/gitea`)

- **Repository:** [go-gitea/gitea](https://github.com/go-gitea/gitea)
- **Pinned Commit:** [`a779453857b1`](https://github.com/go-gitea/gitea/commit/a779453857b1d956ce5a78fc7d66f63011d092f2)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:58:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 881 |
| **Symbols Indexed** | 7,564 |
| **Graph Edges** | 13,547 |
| **Entry Routes** | 1,244 |
| **Wall-Clock Duration** | 10,438 ms (10.44 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 13 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 14 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 8 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-CRYPTO-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/go-gitea/gitea.git /tmp/repro-BM-0013
smg scan /tmp/repro-BM-0013 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
