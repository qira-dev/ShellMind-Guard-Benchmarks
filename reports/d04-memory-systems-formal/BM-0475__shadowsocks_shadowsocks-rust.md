# Benchmark Report — `BM-0475` (`shadowsocks/shadowsocks-rust`)

- **Repository:** [shadowsocks/shadowsocks-rust](https://github.com/shadowsocks/shadowsocks-rust)
- **Pinned Commit:** [`e697eb292b66`](https://github.com/shadowsocks/shadowsocks-rust/commit/e697eb292b66e1e3977c4e7dbd2026ca7842ef1e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 669 |
| **Graph Edges** | 459 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 710 ms (0.71 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/shadowsocks/shadowsocks-rust.git /tmp/repro-BM-0475
smg scan /tmp/repro-BM-0475 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
