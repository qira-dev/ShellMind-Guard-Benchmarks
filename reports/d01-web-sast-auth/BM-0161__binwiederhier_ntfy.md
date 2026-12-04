# Benchmark Report — `BM-0161` (`binwiederhier/ntfy`)

- **Repository:** [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy)
- **Pinned Commit:** [`cacadbb89d7e`](https://github.com/binwiederhier/ntfy/commit/cacadbb89d7e9914b3df2a5ec835e3f746f4a7a3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 39 |
| **Symbols Indexed** | 435 |
| **Graph Edges** | 908 |
| **Entry Routes** | 21 |
| **Wall-Clock Duration** | 1,006 ms (1.01 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/binwiederhier/ntfy.git /tmp/repro-BM-0161
smg scan /tmp/repro-BM-0161 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
