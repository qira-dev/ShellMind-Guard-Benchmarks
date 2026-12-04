# Benchmark Report — `BM-0104` (`nextauthjs/next-auth`)

- **Repository:** [nextauthjs/next-auth](https://github.com/nextauthjs/next-auth)
- **Pinned Commit:** [`a1a16a5a7780`](https://github.com/nextauthjs/next-auth/commit/a1a16a5a7780488c7449feece410033f445d0b31)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:14:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 147 |
| **Symbols Indexed** | 320 |
| **Graph Edges** | 167 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,460 ms (3.46 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 8 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 14 |
| `MEDIUM` | 0 |
| `LOW` | 3 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-XSS-001` | 7 |
| `SMG-CFG-JWT-LOGIC` | 4 |
| `SMG-FE-ERR` | 3 |
| `SMG-AUTH-PKCE` | 2 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nextauthjs/next-auth.git /tmp/repro-BM-0104
smg scan /tmp/repro-BM-0104 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
