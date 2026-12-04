# Benchmark Report — `BM-0579` (`NVIDIA/garak`)

- **Repository:** [NVIDIA/garak](https://github.com/NVIDIA/garak)
- **Pinned Commit:** [`fba37d69117d`](https://github.com/NVIDIA/garak/commit/fba37d69117dd7d6c56ed75567e058c10a498f60)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W3`, `W3-D05-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:37:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 79 |
| **Symbols Indexed** | 562 |
| **Graph Edges** | 877 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,946 ms (1.95 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/NVIDIA/garak.git /tmp/repro-BM-0579
smg scan /tmp/repro-BM-0579 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
