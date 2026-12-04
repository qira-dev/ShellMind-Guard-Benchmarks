# Benchmark Report — `BM-0634` (`FiloSottile/age`)

- **Repository:** [FiloSottile/age](https://github.com/FiloSottile/age)
- **Pinned Commit:** [`27282b6f4fee`](https://github.com/FiloSottile/age/commit/27282b6f4feedd127d810e21e119d1ca61fcbadb)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:47:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 299 |
| **Graph Edges** | 460 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 638 ms (0.64 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 1 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FiloSottile/age.git /tmp/repro-BM-0634
smg scan /tmp/repro-BM-0634 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
