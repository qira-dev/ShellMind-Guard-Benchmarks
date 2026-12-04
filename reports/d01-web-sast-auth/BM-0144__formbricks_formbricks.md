# Benchmark Report — `BM-0144` (`formbricks/formbricks`)

- **Repository:** [formbricks/formbricks](https://github.com/formbricks/formbricks)
- **Pinned Commit:** [`03865b2ff3f2`](https://github.com/formbricks/formbricks/commit/03865b2ff3f2108164d294c9013cccb337015850)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:26:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 751 |
| **Symbols Indexed** | 1,775 |
| **Graph Edges** | 2,095 |
| **Entry Routes** | 9 |
| **Wall-Clock Duration** | 4,589 ms (4.59 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 3 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/formbricks/formbricks.git /tmp/repro-BM-0144
smg scan /tmp/repro-BM-0144 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
