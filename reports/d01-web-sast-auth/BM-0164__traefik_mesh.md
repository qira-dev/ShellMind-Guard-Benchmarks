# Benchmark Report — `BM-0164` (`traefik/mesh`)

- **Repository:** [traefik/mesh](https://github.com/traefik/mesh)
- **Pinned Commit:** [`9a344c91b6f6`](https://github.com/traefik/mesh/commit/9a344c91b6f6f7e3f2e0bd3346650f40c48df472)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 22 |
| **Symbols Indexed** | 237 |
| **Graph Edges** | 286 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 307 ms (0.31 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/traefik/mesh.git /tmp/repro-BM-0164
smg scan /tmp/repro-BM-0164 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
