# Benchmark Report — `BM-0810` (`rust-embedded/embedded-hal`)

- **Repository:** [rust-embedded/embedded-hal](https://github.com/rust-embedded/embedded-hal)
- **Pinned Commit:** [`41f29f6bfced`](https://github.com/rust-embedded/embedded-hal/commit/41f29f6bfced1cae0cbe712ba96ee32c075b3125)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 6 |
| **Symbols Indexed** | 62 |
| **Graph Edges** | 38 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 295 ms (0.29 s) |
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
git clone --depth 1 https://github.com/rust-embedded/embedded-hal.git /tmp/repro-BM-0810
smg scan /tmp/repro-BM-0810 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
