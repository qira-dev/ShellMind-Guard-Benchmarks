# Benchmark Report — `BM-0710` (`getsops/sops`)

- **Repository:** [getsops/sops](https://github.com/getsops/sops)
- **Pinned Commit:** [`e122fc94e6ff`](https://github.com/getsops/sops/commit/e122fc94e6ff8ba1c121d4beaacfaf8f941adea3)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W2`, `W2-D07-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 99 |
| **Symbols Indexed** | 556 |
| **Graph Edges** | 559 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 1,341 ms (1.34 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-DEP-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/getsops/sops.git /tmp/repro-BM-0710
smg scan /tmp/repro-BM-0710 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
