# Benchmark Report — `BM-0478` (`webmproject/libwebp`)

- **Repository:** [webmproject/libwebp](https://github.com/webmproject/libwebp)
- **Pinned Commit:** [`7d2ef0b3c2fa`](https://github.com/webmproject/libwebp/commit/7d2ef0b3c2fa2a04d9419c3030b0fb4e8043a280)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 93 |
| **Symbols Indexed** | 1,350 |
| **Graph Edges** | 1,270 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,103 ms (2.10 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/webmproject/libwebp.git /tmp/repro-BM-0478
smg scan /tmp/repro-BM-0478 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
