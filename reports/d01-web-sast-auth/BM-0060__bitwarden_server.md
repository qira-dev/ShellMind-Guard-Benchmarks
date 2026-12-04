# Benchmark Report — `BM-0060` (`bitwarden/server`)

- **Repository:** [bitwarden/server](https://github.com/bitwarden/server)
- **Pinned Commit:** [`0e8ae55ec463`](https://github.com/bitwarden/server/commit/0e8ae55ec4630cb4f23ffc721da1782f84f5a1b7)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-32`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:07:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,304 |
| **Symbols Indexed** | 3,967 |
| **Graph Edges** | 3,728 |
| **Entry Routes** | 587 |
| **Wall-Clock Duration** | 7,322 ms (7.32 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 12 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 10 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-IDOR-001` | 8 |
| `SMG-RACE-001` | 3 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bitwarden/server.git /tmp/repro-BM-0060
smg scan /tmp/repro-BM-0060 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
