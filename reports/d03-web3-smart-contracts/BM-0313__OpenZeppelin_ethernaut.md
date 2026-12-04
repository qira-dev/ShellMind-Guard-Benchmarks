# Benchmark Report — `BM-0313` (`OpenZeppelin/ethernaut`)

- **Repository:** [OpenZeppelin/ethernaut](https://github.com/OpenZeppelin/ethernaut)
- **Pinned Commit:** [`d05643a40aa9`](https://github.com/OpenZeppelin/ethernaut/commit/d05643a40aa98c45d66247c69ffceab8f44dd8cb)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-05`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 671 |
| **Symbols Indexed** | 273 |
| **Graph Edges** | 226 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 11,537 ms (11.54 s) |
| **Total Findings** | **40** |
| **Confirmed / Heuristic** | 27 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 19 |
| `HIGH` | 11 |
| `MEDIUM` | 2 |
| `LOW` | 8 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 8 |
| `SMG-WEB3-ACCESS` | 8 |
| `SMG-WEB3-STORAGE` | 5 |
| `SMG-XSS-001` | 4 |
| `SMG-DEP-001` | 3 |
| `SMG-WEB3-REENTRANCY` | 3 |
| `SMG-WEB3-REPLAY` | 3 |
| `SMG-WEB3-UUPS-UNINIT` | 3 |
| `SMG-CICD-002` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-WEB3-ORACLE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OpenZeppelin/ethernaut.git /tmp/repro-BM-0313
smg scan /tmp/repro-BM-0313 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
