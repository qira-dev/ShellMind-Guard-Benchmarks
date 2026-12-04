# Benchmark Report — `BM-0019` (`tokio-rs/axum`)

- **Repository:** [tokio-rs/axum](https://github.com/tokio-rs/axum)
- **Pinned Commit:** [`42236ec2c233`](https://github.com/tokio-rs/axum/commit/42236ec2c233195154e22a454ba76af4cf7e35ac)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 405 |
| **Symbols Indexed** | 1,705 |
| **Graph Edges** | 1,220 |
| **Entry Routes** | 133 |
| **Wall-Clock Duration** | 4,234 ms (4.23 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 4 / 22 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 21 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 25 |
| `SMG-AUTH-PKCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tokio-rs/axum.git /tmp/repro-BM-0019
smg scan /tmp/repro-BM-0019 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
