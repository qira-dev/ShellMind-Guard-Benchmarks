# Benchmark Report — `BM-0100` (`FusionAuth/fusionauth-java-client`)

- **Repository:** [FusionAuth/fusionauth-java-client](https://github.com/FusionAuth/fusionauth-java-client)
- **Pinned Commit:** [`8492dbfede5f`](https://github.com/FusionAuth/fusionauth-java-client/commit/8492dbfede5f8b038151d8701481c508ce64280c)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:14:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 706 |
| **Symbols Indexed** | 1,787 |
| **Graph Edges** | 1,899 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,232 ms (3.23 s) |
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
git clone --depth 1 https://github.com/FusionAuth/fusionauth-java-client.git /tmp/repro-BM-0100
smg scan /tmp/repro-BM-0100 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
