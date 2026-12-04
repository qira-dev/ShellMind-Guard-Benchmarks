# Benchmark Report — `BM-0432` (`nlohmann/json`)

- **Repository:** [nlohmann/json](https://github.com/nlohmann/json)
- **Pinned Commit:** [`322063822f66`](https://github.com/nlohmann/json/commit/322063822f66533bb81ef8e938fd07e5f6394917)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:10:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 726 |
| **Symbols Indexed** | 5,710 |
| **Graph Edges** | 16,591 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 11,187 ms (11.19 s) |
| **Total Findings** | **21** |
| **Confirmed / Heuristic** | 1 / 20 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 20 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 20 |
| `SMG-CMDI-DESER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nlohmann/json.git /tmp/repro-BM-0432
smg scan /tmp/repro-BM-0432 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
