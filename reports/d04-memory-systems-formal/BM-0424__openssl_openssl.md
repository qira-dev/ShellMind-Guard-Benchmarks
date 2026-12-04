# Benchmark Report — `BM-0424` (`openssl/openssl`)

- **Repository:** [openssl/openssl](https://github.com/openssl/openssl)
- **Pinned Commit:** [`29472e59c9f6`](https://github.com/openssl/openssl/commit/29472e59c9f62a858ea8cfc3a044d0154104da75)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:08:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 394 |
| **Symbols Indexed** | 6,844 |
| **Graph Edges** | 8,620 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 10,835 ms (10.84 s) |
| **Total Findings** | **58** |
| **Confirmed / Heuristic** | 3 / 55 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 55 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 58 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openssl/openssl.git /tmp/repro-BM-0424
smg scan /tmp/repro-BM-0424 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
