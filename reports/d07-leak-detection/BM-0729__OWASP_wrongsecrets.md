# Benchmark Report — `BM-0729` (`OWASP/wrongsecrets`)

- **Repository:** [OWASP/wrongsecrets](https://github.com/OWASP/wrongsecrets)
- **Pinned Commit:** [`b3e65ac4b505`](https://github.com/OWASP/wrongsecrets/commit/b3e65ac4b505eb7d70f6819938ae6b9d9a164e81)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-12`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 151 |
| **Symbols Indexed** | 362 |
| **Graph Edges** | 318 |
| **Entry Routes** | 24 |
| **Wall-Clock Duration** | 584 ms (0.58 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MCP-TOOL-POISONING` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/wrongsecrets.git /tmp/repro-BM-0729
smg scan /tmp/repro-BM-0729 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
