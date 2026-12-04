# Benchmark Report — `BM-0688` (`ProtonMail/gopenpgp`)

- **Repository:** [ProtonMail/gopenpgp](https://github.com/ProtonMail/gopenpgp)
- **Pinned Commit:** [`dcc4859aba4c`](https://github.com/ProtonMail/gopenpgp/commit/dcc4859aba4cd912c7562a534912fc8fc688e04b)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 28 |
| **Symbols Indexed** | 341 |
| **Graph Edges** | 701 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 396 ms (0.40 s) |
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
git clone --depth 1 https://github.com/ProtonMail/gopenpgp.git /tmp/repro-BM-0688
smg scan /tmp/repro-BM-0688 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
