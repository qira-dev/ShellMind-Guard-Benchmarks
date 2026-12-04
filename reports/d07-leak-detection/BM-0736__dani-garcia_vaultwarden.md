# Benchmark Report — `BM-0736` (`dani-garcia/vaultwarden`)

- **Repository:** [dani-garcia/vaultwarden](https://github.com/dani-garcia/vaultwarden)
- **Pinned Commit:** [`e8ad85f774ee`](https://github.com/dani-garcia/vaultwarden/commit/e8ad85f774ee5c89350f70ec7cd525f9b60b3da4)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 27 |
| **Symbols Indexed** | 1,095 |
| **Graph Edges** | 976 |
| **Entry Routes** | 314 |
| **Wall-Clock Duration** | 1,555 ms (1.55 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 4 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 4 |
| `SMG-AUTH-PKCE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dani-garcia/vaultwarden.git /tmp/repro-BM-0736
smg scan /tmp/repro-BM-0736 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
