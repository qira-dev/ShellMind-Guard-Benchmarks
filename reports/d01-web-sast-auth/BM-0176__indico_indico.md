# Benchmark Report — `BM-0176` (`indico/indico`)

- **Repository:** [indico/indico](https://github.com/indico/indico)
- **Pinned Commit:** [`5e523ddb61fc`](https://github.com/indico/indico/commit/5e523ddb61fc144c617b3f0e070eb22b759860d9)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-35`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:29:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 354 |
| **Symbols Indexed** | 1,957 |
| **Graph Edges** | 1,149 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 3,009 ms (3.01 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 16 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 11 |
| `MEDIUM` | 2 |
| `LOW` | 6 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-TABNAB` | 6 |
| `SMG-XSS-001` | 5 |
| `SMG-FE-ERR` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-SSRF-REDIRECT` | 2 |
| `SMG-CFG-PROTO` | 1 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/indico/indico.git /tmp/repro-BM-0176
smg scan /tmp/repro-BM-0176 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
