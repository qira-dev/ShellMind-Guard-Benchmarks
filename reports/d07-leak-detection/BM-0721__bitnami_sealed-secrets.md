# Benchmark Report — `BM-0721` (`bitnami/sealed-secrets`)

- **Repository:** [bitnami/sealed-secrets](https://github.com/bitnami/sealed-secrets)
- **Pinned Commit:** [`53625dfe02d8`](https://github.com/bitnami/sealed-secrets/commit/53625dfe02d8e807122f08f53fd6d9ee774b131b)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 11 |
| **Symbols Indexed** | 80 |
| **Graph Edges** | 81 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 241 ms (0.24 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bitnami/sealed-secrets.git /tmp/repro-BM-0721
smg scan /tmp/repro-BM-0721 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
