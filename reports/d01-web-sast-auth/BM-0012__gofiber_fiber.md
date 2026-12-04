# Benchmark Report — `BM-0012` (`gofiber/fiber`)

- **Repository:** [gofiber/fiber](https://github.com/gofiber/fiber)
- **Pinned Commit:** [`2cb1d65aa20d`](https://github.com/gofiber/fiber/commit/2cb1d65aa20db5810c248a6b054aafac2e900900)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:58:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 274 |
| **Symbols Indexed** | 2,808 |
| **Graph Edges** | 4,744 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 4,161 ms (4.16 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 26 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 14 |
| `HIGH` | 12 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 26 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gofiber/fiber.git /tmp/repro-BM-0012
smg scan /tmp/repro-BM-0012 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
