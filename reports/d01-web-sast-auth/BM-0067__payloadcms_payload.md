# Benchmark Report — `BM-0067` (`payloadcms/payload`)

- **Repository:** [payloadcms/payload](https://github.com/payloadcms/payload)
- **Pinned Commit:** [`facb5ef09e5c`](https://github.com/payloadcms/payload/commit/facb5ef09e5c5c8b34c577a8b45e493d645576d6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 885 |
| **Symbols Indexed** | 1,534 |
| **Graph Edges** | 2,674 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,330 ms (4.33 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 8 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-PATH-001` | 5 |
| `SMG-CFG-PROTO` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-FE-ERR` | 1 |
| `SMG-STATE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/payloadcms/payload.git /tmp/repro-BM-0067
smg scan /tmp/repro-BM-0067 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
