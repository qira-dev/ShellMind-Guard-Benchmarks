# Benchmark Report — `BM-0010` (`hashicorp/vault`)

- **Repository:** [hashicorp/vault](https://github.com/hashicorp/vault)
- **Pinned Commit:** [`e2c161924466`](https://github.com/hashicorp/vault/commit/e2c161924466c30b3f541a96a7d3d7b28e3f4589)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:57:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4,610 |
| **Symbols Indexed** | 20,144 |
| **Graph Edges** | 34,160 |
| **Entry Routes** | 1,783 |
| **Wall-Clock Duration** | 43,962 ms (43.96 s) |
| **Total Findings** | **328** |
| **Confirmed / Heuristic** | 154 / 174 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 26 |
| `HIGH` | 266 |
| `MEDIUM` | 32 |
| `LOW` | 4 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 139 |
| `SMG-ENG-DEADLOCK` | 116 |
| `SMG-AUTH-001` | 14 |
| `SMG-SEC-APIKEY` | 12 |
| `SMG-ENG-LEAK` | 7 |
| `SMG-CFG-CRYPTO` | 6 |
| `SMG-SEC-AWS` | 5 |
| `SMG-CFG-TLS` | 4 |
| `SMG-CRYPTO-001` | 4 |
| `SMG-FE-ERR` | 4 |
| `SMG-SEC-DBURI` | 4 |
| `SMG-CFG-IAC-CRYPTO` | 3 |
| `SMG-CFG-DOCKER` | 2 |
| `SMG-CFG-PROTO` | 2 |
| `SMG-CICD-001` | 2 |
| `SMG-SEC-KEY` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-FE-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/vault.git /tmp/repro-BM-0010
smg scan /tmp/repro-BM-0010 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
