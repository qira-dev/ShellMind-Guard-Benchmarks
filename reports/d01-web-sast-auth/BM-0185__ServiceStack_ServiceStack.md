# Benchmark Report — `BM-0185` (`ServiceStack/ServiceStack`)

- **Repository:** [ServiceStack/ServiceStack](https://github.com/ServiceStack/ServiceStack)
- **Pinned Commit:** [`c170e8212598`](https://github.com/ServiceStack/ServiceStack/commit/c170e8212598c0db80f4b51134baa6054a784500)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-44`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 57 |
| **Symbols Indexed** | 603 |
| **Graph Edges** | 1,323 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 908 ms (0.91 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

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
| `SMG-AUTH-PKCE` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ServiceStack/ServiceStack.git /tmp/repro-BM-0185
smg scan /tmp/repro-BM-0185 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
