# Benchmark Report — `BM-0307` (`ansible/ansible`)

- **Repository:** [ansible/ansible](https://github.com/ansible/ansible)
- **Pinned Commit:** [`439ded179564`](https://github.com/ansible/ansible/commit/439ded179564fd24b76b811545d57002da06a64e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-29`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 21 |
| **Symbols Indexed** | 245 |
| **Graph Edges** | 221 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 542 ms (0.54 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-XXE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ansible/ansible.git /tmp/repro-BM-0307
smg scan /tmp/repro-BM-0307 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
