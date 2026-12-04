# Benchmark Report — `BM-0744` (`gitleaks/gitleaks-action`)

- **Repository:** [gitleaks/gitleaks-action](https://github.com/gitleaks/gitleaks-action)
- **Pinned Commit:** [`bcfb9cce6353`](https://github.com/gitleaks/gitleaks-action/commit/bcfb9cce635345aac9996cedc19b2de8e01b894f)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 9 |
| **Graph Edges** | 3 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 202 ms (0.20 s) |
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
git clone --depth 1 https://github.com/gitleaks/gitleaks-action.git /tmp/repro-BM-0744
smg scan /tmp/repro-BM-0744 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
