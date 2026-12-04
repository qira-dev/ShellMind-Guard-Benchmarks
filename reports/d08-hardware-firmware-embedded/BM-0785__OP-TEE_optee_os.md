# Benchmark Report — `BM-0785` (`OP-TEE/optee_os`)

- **Repository:** [OP-TEE/optee_os](https://github.com/OP-TEE/optee_os)
- **Pinned Commit:** [`d92053d2b7a0`](https://github.com/OP-TEE/optee_os/commit/d92053d2b7a00b22c06284de998a94754d881b63)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 363 |
| **Symbols Indexed** | 2,036 |
| **Graph Edges** | 2,207 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,411 ms (2.41 s) |
| **Total Findings** | **39** |
| **Confirmed / Heuristic** | 4 / 35 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 13 |
| `MEDIUM` | 22 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 22 |
| `SMG-MEM-BOUNDS` | 13 |
| `SMG-ENG-INT` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OP-TEE/optee_os.git /tmp/repro-BM-0785
smg scan /tmp/repro-BM-0785 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
