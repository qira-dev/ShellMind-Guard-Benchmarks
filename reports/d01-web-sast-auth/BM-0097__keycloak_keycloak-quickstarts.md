# Benchmark Report — `BM-0097` (`keycloak/keycloak-quickstarts`)

- **Repository:** [keycloak/keycloak-quickstarts](https://github.com/keycloak/keycloak-quickstarts)
- **Pinned Commit:** [`03002a69bbca`](https://github.com/keycloak/keycloak-quickstarts/commit/03002a69bbca820d47bf3f548b36d64dcc96973a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 223 |
| **Symbols Indexed** | 509 |
| **Graph Edges** | 216 |
| **Entry Routes** | 13 |
| **Wall-Clock Duration** | 904 ms (0.90 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 8 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 6 |
| `LOW` | 2 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |
| `SMG-SSRF-001` | 3 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-FE-TABNAB` | 2 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/keycloak/keycloak-quickstarts.git /tmp/repro-BM-0097
smg scan /tmp/repro-BM-0097 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
