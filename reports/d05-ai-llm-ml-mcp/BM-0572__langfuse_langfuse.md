# Benchmark Report — `BM-0572` (`langfuse/langfuse`)

- **Repository:** [langfuse/langfuse](https://github.com/langfuse/langfuse)
- **Pinned Commit:** [`3f5a1bec99be`](https://github.com/langfuse/langfuse/commit/3f5a1bec99be5aadb5b46d95e91bd380faf77052)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:35:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 882 |
| **Symbols Indexed** | 4,303 |
| **Graph Edges** | 5,765 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,215 ms (6.21 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-PROTO` | 1 |
| `SMG-FE-TABNAB` | 1 |
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/langfuse/langfuse.git /tmp/repro-BM-0572
smg scan /tmp/repro-BM-0572 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
