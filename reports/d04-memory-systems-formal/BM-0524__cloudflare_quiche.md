# Benchmark Report — `BM-0524` (`cloudflare/quiche`)

- **Repository:** [cloudflare/quiche](https://github.com/cloudflare/quiche)
- **Pinned Commit:** [`499e8a288288`](https://github.com/cloudflare/quiche/commit/499e8a28828880b43b9c1b4d4a8f9a85c5a98e39)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 65 |
| **Symbols Indexed** | 1,859 |
| **Graph Edges** | 3,417 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,168 ms (7.17 s) |
| **Total Findings** | **47** |
| **Confirmed / Heuristic** | 0 / 47 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 47 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 47 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cloudflare/quiche.git /tmp/repro-BM-0524
smg scan /tmp/repro-BM-0524 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
