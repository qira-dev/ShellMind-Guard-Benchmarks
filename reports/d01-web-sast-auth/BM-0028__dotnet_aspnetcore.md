# Benchmark Report — `BM-0028` (`dotnet/aspnetcore`)

- **Repository:** [dotnet/aspnetcore](https://github.com/dotnet/aspnetcore)
- **Pinned Commit:** [`d9f12370740b`](https://github.com/dotnet/aspnetcore/commit/d9f12370740b5a2a09b9f878d7ce77bf9c02dbb3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 510 |
| **Symbols Indexed** | 1,064 |
| **Graph Edges** | 887 |
| **Entry Routes** | 35 |
| **Wall-Clock Duration** | 1,676 ms (1.68 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 3 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-001` | 3 |
| `SMG-AUTH-PKCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dotnet/aspnetcore.git /tmp/repro-BM-0028
smg scan /tmp/repro-BM-0028 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
