# Benchmark Report — `BM-0769` (`coreboot/coreboot`)

- **Repository:** [coreboot/coreboot](https://github.com/coreboot/coreboot)
- **Pinned Commit:** [`aeaf118229d6`](https://github.com/coreboot/coreboot/commit/aeaf118229d6906c208412150b240ab6e8576a1f)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:05:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 180 |
| **Symbols Indexed** | 1,246 |
| **Graph Edges** | 1,656 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,406 ms (2.41 s) |
| **Total Findings** | **43** |
| **Confirmed / Heuristic** | 19 / 24 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 19 |
| `HIGH` | 24 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 33 |
| `SMG-ENG-INT` | 7 |
| `SMG-CMDI-001` | 2 |
| `SMG-HW-BOOT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/coreboot/coreboot.git /tmp/repro-BM-0769
smg scan /tmp/repro-BM-0769 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
