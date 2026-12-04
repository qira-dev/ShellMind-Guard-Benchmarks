# Benchmark Report — `BM-0085` (`apache/struts`)

- **Repository:** [apache/struts](https://github.com/apache/struts)
- **Pinned Commit:** [`fa68d83161cd`](https://github.com/apache/struts/commit/fa68d83161cd1c6823689abf9dfe14c9807ac11b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 814 |
| **Symbols Indexed** | 5,592 |
| **Graph Edges** | 12,945 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,362 ms (3.36 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 2 |
| `SMG-CFG-XXE` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/struts.git /tmp/repro-BM-0085
smg scan /tmp/repro-BM-0085 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
