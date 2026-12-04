# Benchmark Report — `BM-0155` (`grokability/snipe-it`)

- **Repository:** [grokability/snipe-it](https://github.com/grokability/snipe-it)
- **Pinned Commit:** [`b9dd911281eb`](https://github.com/grokability/snipe-it/commit/b9dd911281ebce6d61552dd6491084abb166fe6b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 119 |
| **Symbols Indexed** | 902 |
| **Graph Edges** | 418 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,347 ms (2.35 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SQLI-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/grokability/snipe-it.git /tmp/repro-BM-0155
smg scan /tmp/repro-BM-0155 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
