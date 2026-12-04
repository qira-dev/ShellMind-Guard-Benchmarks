# Benchmark Report — `BM-0186` (`OWASP/SecurityShepherd`)

- **Repository:** [OWASP/SecurityShepherd](https://github.com/OWASP/SecurityShepherd)
- **Pinned Commit:** [`96d0fa527a24`](https://github.com/OWASP/SecurityShepherd/commit/96d0fa527a24af241862bdc18c3c6c43bf5dab39)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-45`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:31:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 184 |
| **Symbols Indexed** | 582 |
| **Graph Edges** | 1,851 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,672 ms (1.67 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 3 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-PATH-001` | 4 |
| `SMG-SQLI-001` | 4 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP/SecurityShepherd.git /tmp/repro-BM-0186
smg scan /tmp/repro-BM-0186 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
