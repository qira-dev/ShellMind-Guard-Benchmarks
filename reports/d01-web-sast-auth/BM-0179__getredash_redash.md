# Benchmark Report — `BM-0179` (`getredash/redash`)

- **Repository:** [getredash/redash](https://github.com/getredash/redash)
- **Pinned Commit:** [`4b6a2fad4c30`](https://github.com/getredash/redash/commit/4b6a2fad4c304960cc3a3c97d38184a86f6335fc)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-38`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 208 |
| **Graph Edges** | 167 |
| **Entry Routes** | 20 |
| **Wall-Clock Duration** | 246 ms (0.25 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 3 |
| `SMG-SSRF-REDIRECT` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/getredash/redash.git /tmp/repro-BM-0179
smg scan /tmp/repro-BM-0179 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
