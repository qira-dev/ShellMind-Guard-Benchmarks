# Benchmark Report — `BM-0808` (`fwupd/fwupd`)

- **Repository:** [fwupd/fwupd](https://github.com/fwupd/fwupd)
- **Pinned Commit:** [`adfb5c7b4b4a`](https://github.com/fwupd/fwupd/commit/adfb5c7b4b4a796abfc32f7e02f13e89063eced0)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 769 |
| **Symbols Indexed** | 5,787 |
| **Graph Edges** | 12,473 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,670 ms (8.67 s) |
| **Total Findings** | **20** |
| **Confirmed / Heuristic** | 4 / 16 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 17 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 16 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-CFG-XXE` | 1 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fwupd/fwupd.git /tmp/repro-BM-0808
smg scan /tmp/repro-BM-0808 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
