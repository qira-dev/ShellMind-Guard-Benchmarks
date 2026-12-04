# Benchmark Report — `BM-0163` (`portainer/portainer`)

- **Repository:** [portainer/portainer](https://github.com/portainer/portainer)
- **Pinned Commit:** [`8abe4cfc4984`](https://github.com/portainer/portainer/commit/8abe4cfc49845e3632196dc11054d5cf1c1e24c6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 282 |
| **Symbols Indexed** | 1,047 |
| **Graph Edges** | 1,080 |
| **Entry Routes** | 284 |
| **Wall-Clock Duration** | 1,481 ms (1.48 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 7 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 8 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 5 |
| `SMG-SSRF-001` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/portainer/portainer.git /tmp/repro-BM-0163
smg scan /tmp/repro-BM-0163 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
