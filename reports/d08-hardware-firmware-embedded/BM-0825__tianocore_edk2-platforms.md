# Benchmark Report — `BM-0825` (`tianocore/edk2-platforms`)

- **Repository:** [tianocore/edk2-platforms](https://github.com/tianocore/edk2-platforms)
- **Pinned Commit:** [`107b4f844248`](https://github.com/tianocore/edk2-platforms/commit/107b4f8442488915c8a7b45666aead787aa27ca4)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 208 |
| **Symbols Indexed** | 941 |
| **Graph Edges** | 763 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,099 ms (2.10 s) |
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
git clone --depth 1 https://github.com/tianocore/edk2-platforms.git /tmp/repro-BM-0825
smg scan /tmp/repro-BM-0825 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
