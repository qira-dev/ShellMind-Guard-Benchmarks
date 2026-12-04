# Benchmark Report — `BM-0352` (`euler-xyz/euler-vault-kit`)

- **Repository:** [euler-xyz/euler-vault-kit](https://github.com/euler-xyz/euler-vault-kit)
- **Pinned Commit:** [`93a1de491531`](https://github.com/euler-xyz/euler-vault-kit/commit/93a1de491531e54cbbcf0e5c8cacfe558f924867)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:59:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 62 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 232 ms (0.23 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 4 |
| `SMG-WEB3-ERC4626-INFLATION` | 3 |
| `SMG-WEB3-ORACLE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/euler-xyz/euler-vault-kit.git /tmp/repro-BM-0352
smg scan /tmp/repro-BM-0352 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
