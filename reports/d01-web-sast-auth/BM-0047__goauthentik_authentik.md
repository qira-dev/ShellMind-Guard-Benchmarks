# Benchmark Report — `BM-0047` (`goauthentik/authentik`)

- **Repository:** [goauthentik/authentik](https://github.com/goauthentik/authentik)
- **Pinned Commit:** [`a00bfafe700f`](https://github.com/goauthentik/authentik/commit/a00bfafe700f753728193b11d228f20df9d3a0ca)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:05:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 241 |
| **Symbols Indexed** | 832 |
| **Graph Edges** | 412 |
| **Entry Routes** | 37 |
| **Wall-Clock Duration** | 4,149 ms (4.15 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 2 |
| `SMG-AI-PICKLE-RCE` | 1 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/goauthentik/authentik.git /tmp/repro-BM-0047
smg scan /tmp/repro-BM-0047 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
