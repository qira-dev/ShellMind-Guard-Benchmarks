# Benchmark Report — `BM-0287` (`harvester/harvester`)

- **Repository:** [harvester/harvester](https://github.com/harvester/harvester)
- **Pinned Commit:** [`d4ff6bb0c9e7`](https://github.com/harvester/harvester/commit/d4ff6bb0c9e732c34be5bb17d99ad74fd834ccca)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 158 |
| **Symbols Indexed** | 1,190 |
| **Graph Edges** | 1,175 |
| **Entry Routes** | 16 |
| **Wall-Clock Duration** | 3,118 ms (3.12 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 3 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 3 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/harvester/harvester.git /tmp/repro-BM-0287
smg scan /tmp/repro-BM-0287 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
