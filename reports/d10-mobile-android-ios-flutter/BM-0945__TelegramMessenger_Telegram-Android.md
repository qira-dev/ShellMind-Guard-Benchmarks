# Benchmark Report — `BM-0945` (`TelegramMessenger/Telegram-Android`)

- **Repository:** [TelegramMessenger/Telegram-Android](https://github.com/TelegramMessenger/Telegram-Android)
- **Pinned Commit:** [`7606ec2c479e`](https://github.com/TelegramMessenger/Telegram-Android/commit/7606ec2c479e52973bb7f6bee76ce30dfa925370)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:28:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 364 |
| **Symbols Indexed** | 7,414 |
| **Graph Edges** | 49,227 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 49,230 ms (49.23 s) |
| **Total Findings** | **47** |
| **Confirmed / Heuristic** | 43 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 31 |
| `MEDIUM` | 13 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 35 |
| `SMG-MOB-STORAGE` | 5 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-ZIP-001` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-SEC-APIKEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/TelegramMessenger/Telegram-Android.git /tmp/repro-BM-0945
smg scan /tmp/repro-BM-0945 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
