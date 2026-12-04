# Benchmark Report — `BM-0037` (`n8n-io/n8n`)

- **Repository:** [n8n-io/n8n](https://github.com/n8n-io/n8n)
- **Pinned Commit:** [`0f614731c175`](https://github.com/n8n-io/n8n/commit/0f614731c175ab9f04c7c62c2cb0c51ffafefcb6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:03:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,218 |
| **Symbols Indexed** | 21,328 |
| **Graph Edges** | 29,446 |
| **Entry Routes** | 1,053 |
| **Wall-Clock Duration** | 27,835 ms (27.84 s) |
| **Total Findings** | **67** |
| **Confirmed / Heuristic** | 29 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 64 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-STATE-001` | 33 |
| `SMG-AUTH-001` | 10 |
| `SMG-CFG-CORS` | 6 |
| `SMG-CFG-CRYPTO` | 5 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-DOS-001` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-SSRF-REDIRECT` | 2 |
| `SMG-CFG-COOKIE` | 1 |
| `SMG-CFG-PROTO` | 1 |
| `SMG-CSRF-001` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/n8n-io/n8n.git /tmp/repro-BM-0037
smg scan /tmp/repro-BM-0037 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
