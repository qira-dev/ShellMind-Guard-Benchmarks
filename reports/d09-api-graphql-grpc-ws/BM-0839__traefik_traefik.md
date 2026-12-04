# Benchmark Report — `BM-0839` (`traefik/traefik`)

- **Repository:** [traefik/traefik](https://github.com/traefik/traefik)
- **Pinned Commit:** [`43b27758c5ff`](https://github.com/traefik/traefik/commit/43b27758c5ffc5fd92f50652fa1bcb7a4d97cf2b)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 133 |
| **Symbols Indexed** | 821 |
| **Graph Edges** | 1,504 |
| **Entry Routes** | 23 |
| **Wall-Clock Duration** | 957 ms (0.96 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 4 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/traefik/traefik.git /tmp/repro-BM-0839
smg scan /tmp/repro-BM-0839 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
