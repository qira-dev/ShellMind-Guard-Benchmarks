# Benchmark Report — `BM-0046` (`mattermost/mattermost`)

- **Repository:** [mattermost/mattermost](https://github.com/mattermost/mattermost)
- **Pinned Commit:** [`a3c9fb48870b`](https://github.com/mattermost/mattermost/commit/a3c9fb48870bc680a9be30b21c9dc61b67d2d066)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 479 |
| **Symbols Indexed** | 6,983 |
| **Graph Edges** | 16,182 |
| **Entry Routes** | 1,058 |
| **Wall-Clock Duration** | 13,089 ms (13.09 s) |
| **Total Findings** | **21** |
| **Confirmed / Heuristic** | 15 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 20 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 9 |
| `SMG-XSS-001` | 4 |
| `SMG-CFG-TLS` | 2 |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-SSRF-001` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mattermost/mattermost.git /tmp/repro-BM-0046
smg scan /tmp/repro-BM-0046 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
