# Benchmark Report — `BM-0079` (`netbox-community/netbox`)

- **Repository:** [netbox-community/netbox](https://github.com/netbox-community/netbox)
- **Pinned Commit:** [`7d8775335291`](https://github.com/netbox-community/netbox/commit/7d8775335291ca3a3ebc66c9f6ec51f183c8ebff)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 241 |
| **Symbols Indexed** | 1,079 |
| **Graph Edges** | 406 |
| **Entry Routes** | 134 |
| **Wall-Clock Duration** | 2,628 ms (2.63 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/netbox-community/netbox.git /tmp/repro-BM-0079
smg scan /tmp/repro-BM-0079 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
