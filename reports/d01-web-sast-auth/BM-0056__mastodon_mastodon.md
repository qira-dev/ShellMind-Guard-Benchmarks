# Benchmark Report — `BM-0056` (`mastodon/mastodon`)

- **Repository:** [mastodon/mastodon](https://github.com/mastodon/mastodon)
- **Pinned Commit:** [`230877f62396`](https://github.com/mastodon/mastodon/commit/230877f62396a1fdc0b0f71fa6fd56a0f56e1ef8)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 458 |
| **Symbols Indexed** | 2,578 |
| **Graph Edges** | 975 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,707 ms (1.71 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 9 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 10 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 7 |
| `SMG-SQLI-MASS` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mastodon/mastodon.git /tmp/repro-BM-0056
smg scan /tmp/repro-BM-0056 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
