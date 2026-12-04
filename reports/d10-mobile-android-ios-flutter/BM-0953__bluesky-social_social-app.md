# Benchmark Report — `BM-0953` (`bluesky-social/social-app`)

- **Repository:** [bluesky-social/social-app](https://github.com/bluesky-social/social-app)
- **Pinned Commit:** [`e4245599f720`](https://github.com/bluesky-social/social-app/commit/e4245599f7200daf1734c6ff3d9ee517a86564fa)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:30:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 211 |
| **Symbols Indexed** | 1,011 |
| **Graph Edges** | 712 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,261 ms (1.26 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bluesky-social/social-app.git /tmp/repro-BM-0953
smg scan /tmp/repro-BM-0953 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
