# Benchmark Report — `BM-0023` (`symfony/security-http`)

- **Repository:** [symfony/security-http](https://github.com/symfony/security-http)
- **Pinned Commit:** [`3c58abdb515c`](https://github.com/symfony/security-http/commit/3c58abdb515c0a9f613c95b0cc85ee7846bbb1ce)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 192 |
| **Symbols Indexed** | 729 |
| **Graph Edges** | 553 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 614 ms (0.61 s) |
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
git clone --depth 1 https://github.com/symfony/security-http.git /tmp/repro-BM-0023
smg scan /tmp/repro-BM-0023 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
