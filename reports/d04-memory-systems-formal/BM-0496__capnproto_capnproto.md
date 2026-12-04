# Benchmark Report — `BM-0496` (`capnproto/capnproto`)

- **Repository:** [capnproto/capnproto](https://github.com/capnproto/capnproto)
- **Pinned Commit:** [`fe79d1918a95`](https://github.com/capnproto/capnproto/commit/fe79d1918a95f5574e6e6f27783589f88422fe0c)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 54 |
| **Symbols Indexed** | 1,129 |
| **Graph Edges** | 5,830 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,913 ms (4.91 s) |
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
git clone --depth 1 https://github.com/capnproto/capnproto.git /tmp/repro-BM-0496
smg scan /tmp/repro-BM-0496 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
