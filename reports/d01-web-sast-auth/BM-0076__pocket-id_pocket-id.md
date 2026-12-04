# Benchmark Report — `BM-0076` (`pocket-id/pocket-id`)

- **Repository:** [pocket-id/pocket-id](https://github.com/pocket-id/pocket-id)
- **Pinned Commit:** [`56e84ae4bfba`](https://github.com/pocket-id/pocket-id/commit/56e84ae4bfbad8723eb2f5ff3a8cf3e0df18b21a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 302 |
| **Symbols Indexed** | 2,287 |
| **Graph Edges** | 3,767 |
| **Entry Routes** | 324 |
| **Wall-Clock Duration** | 2,244 ms (2.24 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 21 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 31 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 16 |
| `SMG-CSRF-001` | 11 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-TLS` | 2 |
| `SMG-SQLI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pocket-id/pocket-id.git /tmp/repro-BM-0076
smg scan /tmp/repro-BM-0076 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
