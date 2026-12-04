# Benchmark Report — `BM-0017` (`keycloak/keycloak`)

- **Repository:** [keycloak/keycloak](https://github.com/keycloak/keycloak)
- **Pinned Commit:** [`c41e335a8ef7`](https://github.com/keycloak/keycloak/commit/c41e335a8ef722a0842e8ce2a9c91b62190f4bd5)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:00:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,632 |
| **Symbols Indexed** | 12,518 |
| **Graph Edges** | 39,981 |
| **Entry Routes** | 497 |
| **Wall-Clock Duration** | 12,493 ms (12.49 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 11 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 14 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 9 |
| `SMG-AUTH-PKCE` | 3 |
| `SMG-CFG-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/keycloak/keycloak.git /tmp/repro-BM-0017
smg scan /tmp/repro-BM-0017 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
