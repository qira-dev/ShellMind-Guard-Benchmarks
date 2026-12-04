# Benchmark Report — `BM-0440` (`haproxy/haproxy`)

- **Repository:** [haproxy/haproxy](https://github.com/haproxy/haproxy)
- **Pinned Commit:** [`8844e24995df`](https://github.com/haproxy/haproxy/commit/8844e24995df18e86320eaf8e81674e66495ef42)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:12:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 262 |
| **Symbols Indexed** | 7,317 |
| **Graph Edges** | 14,256 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 16,443 ms (16.44 s) |
| **Total Findings** | **328** |
| **Confirmed / Heuristic** | 49 / 279 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 33 |
| `HIGH` | 172 |
| `MEDIUM` | 123 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 157 |
| `SMG-ENG-LEAK` | 136 |
| `SMG-ENG-INT` | 31 |
| `SMG-CMDI-001` | 2 |
| `SMG-PATH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/haproxy/haproxy.git /tmp/repro-BM-0440
smg scan /tmp/repro-BM-0440 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
