# Benchmark Report — `BM-0078` (`zulip/zulip`)

- **Repository:** [zulip/zulip](https://github.com/zulip/zulip)
- **Pinned Commit:** [`5c6cea493d0d`](https://github.com/zulip/zulip/commit/5c6cea493d0d39c0b553e6926fd58e25c00ccce0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:11:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 245 |
| **Symbols Indexed** | 2,732 |
| **Graph Edges** | 3,201 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,536 ms (3.54 s) |
| **Total Findings** | **30** |
| **Confirmed / Heuristic** | 26 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 26 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 20 |
| `SMG-PATH-001` | 3 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-XSS-001` | 2 |
| `SMG-AI-PICKLE-RCE` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-SQLI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zulip/zulip.git /tmp/repro-BM-0078
smg scan /tmp/repro-BM-0078 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
