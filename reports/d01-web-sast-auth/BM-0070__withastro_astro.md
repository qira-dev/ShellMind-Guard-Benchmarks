# Benchmark Report — `BM-0070` (`withastro/astro`)

- **Repository:** [withastro/astro](https://github.com/withastro/astro)
- **Pinned Commit:** [`f11a768bf790`](https://github.com/withastro/astro/commit/f11a768bf790aff1ea099b579b4321631e7827dd)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 640 |
| **Symbols Indexed** | 2,544 |
| **Graph Edges** | 3,334 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 3,707 ms (3.71 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 3 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 4 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-DOS-001` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/withastro/astro.git /tmp/repro-BM-0070
smg scan /tmp/repro-BM-0070 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
