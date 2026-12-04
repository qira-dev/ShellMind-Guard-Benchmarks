# Benchmark Report — `BM-0719` (`praetorian-inc/noseyparker`)

- **Repository:** [praetorian-inc/noseyparker](https://github.com/praetorian-inc/noseyparker)
- **Pinned Commit:** [`2e6e7f36ce36`](https://github.com/praetorian-inc/noseyparker/commit/2e6e7f36ce36619852532bbe698d8cb7a26d2da7)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 35 |
| **Symbols Indexed** | 194 |
| **Graph Edges** | 143 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 304 ms (0.30 s) |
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
git clone --depth 1 https://github.com/praetorian-inc/noseyparker.git /tmp/repro-BM-0719
smg scan /tmp/repro-BM-0719 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
