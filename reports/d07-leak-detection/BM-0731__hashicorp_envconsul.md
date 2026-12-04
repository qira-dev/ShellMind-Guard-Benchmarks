# Benchmark Report — `BM-0731` (`hashicorp/envconsul`)

- **Repository:** [hashicorp/envconsul](https://github.com/hashicorp/envconsul)
- **Pinned Commit:** [`f7f25c07678c`](https://github.com/hashicorp/envconsul/commit/f7f25c07678c3ffc8e690d2d1f82adb0182a4b97)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 22 |
| **Symbols Indexed** | 87 |
| **Graph Edges** | 211 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,505 ms (1.50 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/envconsul.git /tmp/repro-BM-0731
smg scan /tmp/repro-BM-0731 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
