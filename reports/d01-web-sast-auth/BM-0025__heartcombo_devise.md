# Benchmark Report — `BM-0025` (`heartcombo/devise`)

- **Repository:** [heartcombo/devise](https://github.com/heartcombo/devise)
- **Pinned Commit:** [`05811fb8366e`](https://github.com/heartcombo/devise/commit/05811fb8366edd08874111d0f6fb44543e1c91ef)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 588 |
| **Graph Edges** | 172 |
| **Entry Routes** | 20 |
| **Wall-Clock Duration** | 470 ms (0.47 s) |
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
git clone --depth 1 https://github.com/heartcombo/devise.git /tmp/repro-BM-0025
smg scan /tmp/repro-BM-0025 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
