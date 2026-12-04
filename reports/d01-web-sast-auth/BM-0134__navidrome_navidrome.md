# Benchmark Report — `BM-0134` (`navidrome/navidrome`)

- **Repository:** [navidrome/navidrome](https://github.com/navidrome/navidrome)
- **Pinned Commit:** [`de1aabed1437`](https://github.com/navidrome/navidrome/commit/de1aabed1437ce61f776c46fe5cf200a0a68009d)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-38`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:24:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 153 |
| **Symbols Indexed** | 892 |
| **Graph Edges** | 1,889 |
| **Entry Routes** | 184 |
| **Wall-Clock Duration** | 1,971 ms (1.97 s) |
| **Total Findings** | **28** |
| **Confirmed / Heuristic** | 2 / 26 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 28 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 26 |
| `SMG-CFG-CRYPTO` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/navidrome/navidrome.git /tmp/repro-BM-0134
smg scan /tmp/repro-BM-0134 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
