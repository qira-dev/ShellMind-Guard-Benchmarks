# Benchmark Report — `BM-0393` (`CetusProtocol/cetus-clmm-interface`)

- **Repository:** [CetusProtocol/cetus-clmm-interface](https://github.com/CetusProtocol/cetus-clmm-interface)
- **Pinned Commit:** [`cdc396e86b6a`](https://github.com/CetusProtocol/cetus-clmm-interface/commit/cdc396e86b6a5a36e3961facf27e33d192a318cb)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 65 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 120 ms (0.12 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 11 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-MOVE` | 9 |
| `SMG-MOVE-ABILITY-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/CetusProtocol/cetus-clmm-interface.git /tmp/repro-BM-0393
smg scan /tmp/repro-BM-0393 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
