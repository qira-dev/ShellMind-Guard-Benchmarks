# Benchmark Report — `BM-0813` (`smoltcp-rs/smoltcp`)

- **Repository:** [smoltcp-rs/smoltcp](https://github.com/smoltcp-rs/smoltcp)
- **Pinned Commit:** [`7de37764f793`](https://github.com/smoltcp-rs/smoltcp/commit/7de37764f793ad70c44096d746f9f8715496709b)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 95 |
| **Symbols Indexed** | 1,951 |
| **Graph Edges** | 3,716 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,631 ms (4.63 s) |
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
git clone --depth 1 https://github.com/smoltcp-rs/smoltcp.git /tmp/repro-BM-0813
smg scan /tmp/repro-BM-0813 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
