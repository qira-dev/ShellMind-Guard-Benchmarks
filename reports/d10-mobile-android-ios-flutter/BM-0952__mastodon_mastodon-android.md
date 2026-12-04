# Benchmark Report — `BM-0952` (`mastodon/mastodon-android`)

- **Repository:** [mastodon/mastodon-android](https://github.com/mastodon/mastodon-android)
- **Pinned Commit:** [`4f503d66bb5a`](https://github.com/mastodon/mastodon-android/commit/4f503d66bb5a67cd34895325ca41b5e5c6eb03dd)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 584 |
| **Symbols Indexed** | 3,321 |
| **Graph Edges** | 9,420 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,987 ms (6.99 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 8 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 5 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-MOB-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mastodon/mastodon-android.git /tmp/repro-BM-0952
smg scan /tmp/repro-BM-0952 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
