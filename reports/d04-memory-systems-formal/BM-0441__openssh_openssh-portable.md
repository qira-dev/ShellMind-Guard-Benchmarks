# Benchmark Report — `BM-0441` (`openssh/openssh-portable`)

- **Repository:** [openssh/openssh-portable](https://github.com/openssh/openssh-portable)
- **Pinned Commit:** [`7eb0ba1cbe23`](https://github.com/openssh/openssh-portable/commit/7eb0ba1cbe23449ea2c52d8117f214a571b3af0c)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:12:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 593 |
| **Symbols Indexed** | 4,061 |
| **Graph Edges** | 12,040 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 12,012 ms (12.01 s) |
| **Total Findings** | **125** |
| **Confirmed / Heuristic** | 47 / 78 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 40 |
| `HIGH` | 42 |
| `MEDIUM` | 43 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 55 |
| `SMG-ENG-LEAK` | 50 |
| `SMG-ENG-INT` | 8 |
| `SMG-CMDI-001` | 7 |
| `SMG-PATH-001` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openssh/openssh-portable.git /tmp/repro-BM-0441
smg scan /tmp/repro-BM-0441 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
