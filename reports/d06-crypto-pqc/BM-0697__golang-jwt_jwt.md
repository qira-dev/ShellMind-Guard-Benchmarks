# Benchmark Report — `BM-0697` (`golang-jwt/jwt`)

- **Repository:** [golang-jwt/jwt](https://github.com/golang-jwt/jwt)
- **Pinned Commit:** [`fbcecfe98dc2`](https://github.com/golang-jwt/jwt/commit/fbcecfe98dc2c57aade2cf21eea0ff1e757ae201)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 49 |
| **Symbols Indexed** | 129 |
| **Graph Edges** | 178 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 313 ms (0.31 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 11 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 11 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/golang-jwt/jwt.git /tmp/repro-BM-0697
smg scan /tmp/repro-BM-0697 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
