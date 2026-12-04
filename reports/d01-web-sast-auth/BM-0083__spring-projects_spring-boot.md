# Benchmark Report — `BM-0083` (`spring-projects/spring-boot`)

- **Repository:** [spring-projects/spring-boot](https://github.com/spring-projects/spring-boot)
- **Pinned Commit:** [`95d5c2990298`](https://github.com/spring-projects/spring-boot/commit/95d5c2990298404e74842a485a9062541c86a712)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 0 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 194 ms (0.19 s) |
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
git clone --depth 1 https://github.com/spring-projects/spring-boot.git /tmp/repro-BM-0083
smg scan /tmp/repro-BM-0083 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
