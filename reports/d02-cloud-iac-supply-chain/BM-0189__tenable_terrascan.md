# Benchmark Report — `BM-0189` (`tenable/terrascan`)

- **Repository:** [tenable/terrascan](https://github.com/tenable/terrascan)
- **Pinned Commit:** [`dafb3e0ad728`](https://github.com/tenable/terrascan/commit/dafb3e0ad72812fbecfc36d33e8bd4347f12b114)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-03`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,263 |
| **Symbols Indexed** | 865 |
| **Graph Edges** | 1,122 |
| **Entry Routes** | 15 |
| **Wall-Clock Duration** | 2,693 ms (2.69 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 1 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tenable/terrascan.git /tmp/repro-BM-0189
smg scan /tmp/repro-BM-0189 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
