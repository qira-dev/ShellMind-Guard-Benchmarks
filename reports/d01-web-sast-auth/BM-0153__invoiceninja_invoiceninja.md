# Benchmark Report — `BM-0153` (`invoiceninja/invoiceninja`)

- **Repository:** [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja)
- **Pinned Commit:** [`40a67c460687`](https://github.com/invoiceninja/invoiceninja/commit/40a67c46068791a36990b208e1f189a3cf83e392)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 618 |
| **Symbols Indexed** | 4,772 |
| **Graph Edges** | 6,225 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,076 ms (5.08 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-PKCE` | 2 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/invoiceninja/invoiceninja.git /tmp/repro-BM-0153
smg scan /tmp/repro-BM-0153 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
