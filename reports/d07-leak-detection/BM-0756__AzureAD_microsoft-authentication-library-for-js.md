# Benchmark Report — `BM-0756` (`AzureAD/microsoft-authentication-library-for-js`)

- **Repository:** [AzureAD/microsoft-authentication-library-for-js](https://github.com/AzureAD/microsoft-authentication-library-for-js)
- **Pinned Commit:** [`70dc77357d6c`](https://github.com/AzureAD/microsoft-authentication-library-for-js/commit/70dc77357d6cd6682e2e899963b0c2f160085329)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 78 |
| **Symbols Indexed** | 275 |
| **Graph Edges** | 262 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 582 ms (0.58 s) |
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
git clone --depth 1 https://github.com/AzureAD/microsoft-authentication-library-for-js.git /tmp/repro-BM-0756
smg scan /tmp/repro-BM-0756 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
