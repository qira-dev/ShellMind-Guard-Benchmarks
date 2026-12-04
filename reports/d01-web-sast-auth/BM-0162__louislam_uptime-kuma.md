# Benchmark Report — `BM-0162` (`louislam/uptime-kuma`)

- **Repository:** [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma)
- **Pinned Commit:** [`55afdf01c2d7`](https://github.com/louislam/uptime-kuma/commit/55afdf01c2d769fb874c1b96efb995bbce68bef5)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 247 |
| **Symbols Indexed** | 847 |
| **Graph Edges** | 786 |
| **Entry Routes** | 34 |
| **Wall-Clock Duration** | 1,374 ms (1.37 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 17 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 17 |
| `MEDIUM` | 15 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 10 |
| `SMG-SSRF-001` | 6 |
| `SMG-ENG-LEAK` | 5 |
| `SMG-CRYPTO-001` | 4 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-CFG-TLS` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-CORS` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/louislam/uptime-kuma.git /tmp/repro-BM-0162
smg scan /tmp/repro-BM-0162 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
