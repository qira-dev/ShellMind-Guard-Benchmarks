# Benchmark Report — `BM-0752` (`go-webauthn/webauthn`)

- **Repository:** [go-webauthn/webauthn](https://github.com/go-webauthn/webauthn)
- **Pinned Commit:** [`115b6565703e`](https://github.com/go-webauthn/webauthn/commit/115b6565703ed30f5bf54f14c6aa09f284a0634f)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 15 |
| **Symbols Indexed** | 110 |
| **Graph Edges** | 91 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 363 ms (0.36 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/go-webauthn/webauthn.git /tmp/repro-BM-0752
smg scan /tmp/repro-BM-0752 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
