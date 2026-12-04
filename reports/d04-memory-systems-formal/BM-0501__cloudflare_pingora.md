# Benchmark Report — `BM-0501` (`cloudflare/pingora`)

- **Repository:** [cloudflare/pingora](https://github.com/cloudflare/pingora)
- **Pinned Commit:** [`4aa2e5ab612c`](https://github.com/cloudflare/pingora/commit/4aa2e5ab612c3a488bbc5a5f6f9ff83aa08b94d0)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 122 |
| **Symbols Indexed** | 2,447 |
| **Graph Edges** | 2,454 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,906 ms (2.91 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 2 |
| `SMG-CONC-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cloudflare/pingora.git /tmp/repro-BM-0501
smg scan /tmp/repro-BM-0501 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
