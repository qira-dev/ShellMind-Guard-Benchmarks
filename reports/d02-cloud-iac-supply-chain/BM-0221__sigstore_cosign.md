# Benchmark Report — `BM-0221` (`sigstore/cosign`)

- **Repository:** [sigstore/cosign](https://github.com/sigstore/cosign)
- **Pinned Commit:** [`8d7d8498dbb5`](https://github.com/sigstore/cosign/commit/8d7d8498dbb564e1e72bb7eec469c1837ea7fdd2)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 159 |
| **Symbols Indexed** | 557 |
| **Graph Edges** | 707 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 1,810 ms (1.81 s) |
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
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sigstore/cosign.git /tmp/repro-BM-0221
smg scan /tmp/repro-BM-0221 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
