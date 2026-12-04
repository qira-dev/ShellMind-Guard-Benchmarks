# Benchmark Report — `BM-0753` (`MasterKale/SimpleWebAuthn`)

- **Repository:** [MasterKale/SimpleWebAuthn](https://github.com/MasterKale/SimpleWebAuthn)
- **Pinned Commit:** [`01d1a640d5de`](https://github.com/MasterKale/SimpleWebAuthn/commit/01d1a640d5ded4fced0b45a9d806fd0ff44ad244)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W5`, `W5-D07-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 85 |
| **Symbols Indexed** | 149 |
| **Graph Edges** | 179 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 549 ms (0.55 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/MasterKale/SimpleWebAuthn.git /tmp/repro-BM-0753
smg scan /tmp/repro-BM-0753 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
