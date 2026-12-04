# Benchmark Report — `BM-0699` (`trufflesecurity/trufflehog`)

- **Repository:** [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog)
- **Pinned Commit:** [`f0e85943d890`](https://github.com/trufflesecurity/trufflehog/commit/f0e85943d890fd2dd7752fa050cad4749bf4a954)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-02`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,427 |
| **Symbols Indexed** | 7,374 |
| **Graph Edges** | 47,247 |
| **Entry Routes** | 46 |
| **Wall-Clock Duration** | 9,062 ms (9.06 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 12 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 8 |
| `MEDIUM` | 4 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 6 |
| `SMG-CFG-DOCKER` | 3 |
| `SMG-CFG-TLS` | 3 |
| `SMG-AUTH-PKCE` | 2 |
| `SMG-CMDI-001` | 2 |
| `SMG-CICD-001` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/trufflesecurity/trufflehog.git /tmp/repro-BM-0699
smg scan /tmp/repro-BM-0699 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
