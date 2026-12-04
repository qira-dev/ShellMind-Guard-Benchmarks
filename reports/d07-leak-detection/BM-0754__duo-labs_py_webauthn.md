# Benchmark Report — `BM-0754` (`duo-labs/py_webauthn`)

- **Repository:** [duo-labs/py_webauthn](https://github.com/duo-labs/py_webauthn)
- **Pinned Commit:** [`c9ba2b7dad6b`](https://github.com/duo-labs/py_webauthn/commit/c9ba2b7dad6b76bec89e44c76c8ed81fc43287bb)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 54 |
| **Symbols Indexed** | 54 |
| **Graph Edges** | 81 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 325 ms (0.33 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/duo-labs/py_webauthn.git /tmp/repro-BM-0754
smg scan /tmp/repro-BM-0754 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
