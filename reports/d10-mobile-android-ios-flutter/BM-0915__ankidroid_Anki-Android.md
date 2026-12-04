# Benchmark Report — `BM-0915` (`ankidroid/Anki-Android`)

- **Repository:** [ankidroid/Anki-Android](https://github.com/ankidroid/Anki-Android)
- **Pinned Commit:** [`c911e6492030`](https://github.com/ankidroid/Anki-Android/commit/c911e649203069b5ecf5c7355f1234f0403bf5c9)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 714 |
| **Symbols Indexed** | 5,140 |
| **Graph Edges** | 8,853 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,128 ms (8.13 s) |
| **Total Findings** | **29** |
| **Confirmed / Heuristic** | 26 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 21 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 20 |
| `SMG-MOB-TLS` | 3 |
| `SMG-MOB-STORAGE` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-DOS-001` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ankidroid/Anki-Android.git /tmp/repro-BM-0915
smg scan /tmp/repro-BM-0915 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
