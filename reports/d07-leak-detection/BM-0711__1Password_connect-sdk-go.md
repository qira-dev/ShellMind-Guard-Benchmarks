# Benchmark Report — `BM-0711` (`1Password/connect-sdk-go`)

- **Repository:** [1Password/connect-sdk-go](https://github.com/1Password/connect-sdk-go)
- **Pinned Commit:** [`fd5648e3413c`](https://github.com/1Password/connect-sdk-go/commit/fd5648e3413c97b7eea15f4cc64e54ac2865bc90)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 16 |
| **Symbols Indexed** | 62 |
| **Graph Edges** | 96 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 259 ms (0.26 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/1Password/connect-sdk-go.git /tmp/repro-BM-0711
smg scan /tmp/repro-BM-0711 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
