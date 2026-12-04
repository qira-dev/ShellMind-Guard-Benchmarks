# Benchmark Report — `BM-0052` (`micronaut-projects/micronaut-security`)

- **Repository:** [micronaut-projects/micronaut-security](https://github.com/micronaut-projects/micronaut-security)
- **Pinned Commit:** [`03ad90c8dcf0`](https://github.com/micronaut-projects/micronaut-security/commit/03ad90c8dcf09f02d1cde807360fc4099b7ed41f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,018 |
| **Symbols Indexed** | 2,409 |
| **Graph Edges** | 2,139 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 2,927 ms (2.93 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/micronaut-projects/micronaut-security.git /tmp/repro-BM-0052
smg scan /tmp/repro-BM-0052 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
