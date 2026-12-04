# Benchmark Report — `BM-0912` (`immich-app/immich`)

- **Repository:** [immich-app/immich](https://github.com/immich-app/immich)
- **Pinned Commit:** [`a703878dd770`](https://github.com/immich-app/immich/commit/a703878dd77033f004c065951ab13622e35190bf)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 622 |
| **Symbols Indexed** | 3,127 |
| **Graph Edges** | 6,298 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,095 ms (7.09 s) |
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
git clone --depth 1 https://github.com/immich-app/immich.git /tmp/repro-BM-0912
smg scan /tmp/repro-BM-0912 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
