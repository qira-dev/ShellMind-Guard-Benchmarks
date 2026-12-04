# Benchmark Report — `BM-0701` (`Samsung/CredSweeper`)

- **Repository:** [Samsung/CredSweeper](https://github.com/Samsung/CredSweeper)
- **Pinned Commit:** [`14b7e95a94f3`](https://github.com/Samsung/CredSweeper/commit/14b7e95a94f3826b96be24303a0153c53582887a)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-04`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:54:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 242 |
| **Symbols Indexed** | 641 |
| **Graph Edges** | 315 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,840 ms (1.84 s) |
| **Total Findings** | **1,048** |
| **Confirmed / Heuristic** | 1 / 1,046 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 1 |
| `MEDIUM` | 1,045 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-APIKEY` | 749 |
| `SMG-SEC-AWS` | 187 |
| `SMG-SEC-STRIPE` | 64 |
| `SMG-DEP-001` | 31 |
| `SMG-SEC-GITHUB` | 14 |
| `SMG-AI-PICKLE-MALICIOUS-OPCODE` | 1 |
| `SMG-CMDI-DESER` | 1 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Samsung/CredSweeper.git /tmp/repro-BM-0701
smg scan /tmp/repro-BM-0701 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
