# Benchmark Report — `BM-0829` (`dolevf/Damn-Vulnerable-GraphQL-Application`)

- **Repository:** [dolevf/Damn-Vulnerable-GraphQL-Application](https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application)
- **Pinned Commit:** [`a961308c02d1`](https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application/commit/a961308c02d1fb462b192681c336b0739e432da7)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-02`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 28 |
| **Symbols Indexed** | 347 |
| **Graph Edges** | 215 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 2,616 ms (2.62 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 3 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 8 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 7 |
| `SMG-DEP-001` | 6 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-API-001` | 1 |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application.git /tmp/repro-BM-0829
smg scan /tmp/repro-BM-0829 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
