# Benchmark Report — `BM-0665` (`wolfSSL/wolfssh`)

- **Repository:** [wolfSSL/wolfssh](https://github.com/wolfSSL/wolfssh)
- **Pinned Commit:** [`b3d53c501f82`](https://github.com/wolfSSL/wolfssh/commit/b3d53c501f82fc06469263ad3a815c2d13294e39)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 16 |
| **Symbols Indexed** | 650 |
| **Graph Edges** | 996 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,319 ms (1.32 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wolfSSL/wolfssh.git /tmp/repro-BM-0665
smg scan /tmp/repro-BM-0665 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
