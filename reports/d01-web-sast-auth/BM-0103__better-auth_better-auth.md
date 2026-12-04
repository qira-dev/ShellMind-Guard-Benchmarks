# Benchmark Report — `BM-0103` (`better-auth/better-auth`)

- **Repository:** [better-auth/better-auth](https://github.com/better-auth/better-auth)
- **Pinned Commit:** [`e87420a8f01b`](https://github.com/better-auth/better-auth/commit/e87420a8f01b80044bbb69c6e88bd530bc396c58)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:14:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 283 |
| **Symbols Indexed** | 768 |
| **Graph Edges** | 1,208 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,625 ms (3.62 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 1 / 12 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 12 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 11 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-SEC-DBURI` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/better-auth/better-auth.git /tmp/repro-BM-0103
smg scan /tmp/repro-BM-0103 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
