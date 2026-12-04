# Benchmark Report — `BM-0911` (`ProtonMail/android-mail`)

- **Repository:** [ProtonMail/android-mail](https://github.com/ProtonMail/android-mail)
- **Pinned Commit:** [`b8cb8a8d3bbf`](https://github.com/ProtonMail/android-mail/commit/b8cb8a8d3bbf7a1290dda13218aa3d1ff96825bb)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 397 |
| **Symbols Indexed** | 1,048 |
| **Graph Edges** | 972 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,949 ms (1.95 s) |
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
| `SMG-MOB-IPC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ProtonMail/android-mail.git /tmp/repro-BM-0911
smg scan /tmp/repro-BM-0911 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
