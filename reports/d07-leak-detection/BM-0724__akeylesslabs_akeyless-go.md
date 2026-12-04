# Benchmark Report — `BM-0724` (`akeylesslabs/akeyless-go`)

- **Repository:** [akeylesslabs/akeyless-go](https://github.com/akeylesslabs/akeyless-go)
- **Pinned Commit:** [`fd8c36fce70d`](https://github.com/akeylesslabs/akeyless-go/commit/fd8c36fce70d5237f5b8d9ac553336dfdad11e95)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 1 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 226 ms (0.23 s) |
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
git clone --depth 1 https://github.com/akeylesslabs/akeyless-go.git /tmp/repro-BM-0724
smg scan /tmp/repro-BM-0724 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
