# Benchmark Report — `BM-0064` (`outline/outline`)

- **Repository:** [outline/outline](https://github.com/outline/outline)
- **Pinned Commit:** [`43eca25a1e42`](https://github.com/outline/outline/commit/43eca25a1e42cdd6aa5a643ffb8cab5c29fc257f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:09:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 812 |
| **Symbols Indexed** | 2,352 |
| **Graph Edges** | 2,088 |
| **Entry Routes** | 22 |
| **Wall-Clock Duration** | 4,792 ms (4.79 s) |
| **Total Findings** | **28** |
| **Confirmed / Heuristic** | 25 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 21 |
| `MEDIUM` | 6 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-XSS-001` | 9 |
| `SMG-CFG-COOKIE` | 4 |
| `SMG-CFG-CORS` | 4 |
| `SMG-CFG-TLS` | 4 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-CFG-JWT-LOGIC` | 1 |
| `SMG-FE-TABNAB` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/outline/outline.git /tmp/repro-BM-0064
smg scan /tmp/repro-BM-0064 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
