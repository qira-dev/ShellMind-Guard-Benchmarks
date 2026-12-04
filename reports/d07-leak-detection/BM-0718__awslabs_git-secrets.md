# Benchmark Report — `BM-0718` (`awslabs/git-secrets`)

- **Repository:** [awslabs/git-secrets](https://github.com/awslabs/git-secrets)
- **Pinned Commit:** [`7d6b970cbd3c`](https://github.com/awslabs/git-secrets/commit/7d6b970cbd3c216353cb22b383b70c150140662e)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:56:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 11 |
| **Graph Edges** | 3 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 105 ms (0.10 s) |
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
git clone --depth 1 https://github.com/awslabs/git-secrets.git /tmp/repro-BM-0718
smg scan /tmp/repro-BM-0718 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
