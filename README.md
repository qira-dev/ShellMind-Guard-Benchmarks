# ShellMind Guard `v3.0.9` — 1,015-Target Real-World Security Benchmark

Reproducible, zero-shortcut benchmark corpus evaluating **[ShellMind Guard `v3.0.9`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/v3.0.9)** across **1,015 real-world targets** (`957` unique public GitHub repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 execution batches (`B01`–`B17`)**.

## Live Benchmark Scorecard

| Metric | Value |
| :--- | :--- |
| **Engine Version** | `ShellMind Guard v3.0.9` (`177` rules) |
| **Binary SHA256** | `d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8` |
| **Progress** | **697 / 1,015 (68.7%)** — `697` completed, `0` errors/timeouts, `318` pending |
| **Total Source Files Scanned** | **189,165** (`1,121,449` symbols, `2,913,252` graph edges) |
| **Cumulative Scan Time** | **2343.06 s** |
| **Total Findings (All Severities)** | **13,847** (`CRITICAL`: 2,974, `HIGH`: 8,525, `MEDIUM`: 2,057, `LOW`: 291, `INFO`: 0) |
| **Zero-Finding Targets** | **205** / `697` completed |
| **Last Updated** | `2026-12-04 21:53 UTC` |

## Domain Overview (`D01`–`D11`)

| Domain | Name | Targets | Done | Files | Findings | Zero-Finding | Index |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D01` | Web / App SAST & Auth | 186 | 186/186 | 75,016 | 2,922 | 56 | [INDEX](./reports/d01-web-sast-auth/INDEX.md) |
| `D02` | Cloud, IaC, K8s, CI/CD & Supply Chain | 122 | 122/122 | 26,621 | 803 | 41 | [INDEX](./reports/d02-cloud-iac-supply-chain/INDEX.md) |
| `D03` | Web3 / Smart Contracts | 112 | 112/112 | 13,289 | 1,193 | 35 | [INDEX](./reports/d03-web3-smart-contracts/INDEX.md) |
| `D04` | Memory, Systems & Formal Core | 112 | 112/112 | 26,427 | 4,940 | 17 | [INDEX](./reports/d04-memory-systems-formal/INDEX.md) |
| `D05` | AI, LLM, ML & MCP Security | 91 | 91/91 | 34,633 | 1,194 | 26 | [INDEX](./reports/d05-ai-llm-ml-mcp/INDEX.md) |
| `D06` | Cryptography & Post-Quantum | 74 | 74/74 | 13,179 | 2,795 | 30 | [INDEX](./reports/d06-crypto-pqc/INDEX.md) |
| `D07` | Hardcoded Leak Detection | 60 | 0/60 | 0 | 0 | 0 | [INDEX](./reports/d07-leak-detection/INDEX.md) |
| `D08` | Hardware, Firmware & Embedded | 70 | 0/70 | 0 | 0 | 0 | [INDEX](./reports/d08-hardware-firmware-embedded/INDEX.md) |
| `D09` | API: GraphQL, gRPC & WebSocket | 70 | 0/70 | 0 | 0 | 0 | [INDEX](./reports/d09-api-graphql-grpc-ws/INDEX.md) |
| `D10` | Mobile: Android, iOS & Flutter | 60 | 0/60 | 0 | 0 | 0 | [INDEX](./reports/d10-mobile-android-ios-flutter/INDEX.md) |
| `D11` | Live DAST, Network, TLS & Proxy | 58 | 0/58 | 0 | 0 | 0 | [INDEX](./reports/d11-live-dast-tls/INDEX.md) |

## Execution Batch Plan (`B01`–`B17`)

| Batch | Domain | Part | Mode | Targets | Completed | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `B01` | `D01` — Web / App SAST & Auth | 1/3 | `static` | 62 | 62/62 | Done (62/62 ok) |
| `B02` | `D01` — Web / App SAST & Auth | 2/3 | `static` | 62 | 62/62 | Done (62/62 ok) |
| `B03` | `D01` — Web / App SAST & Auth | 3/3 | `static` | 62 | 62/62 | Done (62/62 ok) |
| `B04` | `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain | 1/2 | `static` | 61 | 61/61 | Done (61/61 ok) |
| `B05` | `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain | 2/2 | `static` | 61 | 61/61 | Done (61/61 ok) |
| `B06` | `D03` — Web3 / Smart Contracts | 1/2 | `static` | 56 | 56/56 | Done (56/56 ok) |
| `B07` | `D03` — Web3 / Smart Contracts | 2/2 | `static` | 56 | 56/56 | Done (56/56 ok) |
| `B08` | `D04` — Memory, Systems & Formal Core | 1/2 | `static` | 56 | 56/56 | Done (56/56 ok) |
| `B09` | `D04` — Memory, Systems & Formal Core | 2/2 | `static` | 56 | 56/56 | Done (56/56 ok) |
| `B10` | `D05` — AI, LLM, ML & MCP Security | 1/2 | `static` | 46 | 46/46 | Done (46/46 ok) |
| `B11` | `D05` — AI, LLM, ML & MCP Security | 2/2 | `static` | 45 | 45/45 | Done (45/45 ok) |
| `B12` | `D06` — Cryptography & Post-Quantum | 1/1 | `static` | 74 | 74/74 | Done (74/74 ok) |
| `B13` | `D07` — Hardcoded Leak Detection | 1/1 | `static` | 60 | 0/60 | Pending |
| `B14` | `D08` — Hardware, Firmware & Embedded | 1/1 | `static` | 70 | 0/70 | Pending |
| `B15` | `D09` — API: GraphQL, gRPC & WebSocket | 1/1 | `static` | 70 | 0/70 | Pending |
| `B16` | `D10` — Mobile: Android, iOS & Flutter | 1/1 | `static` | 60 | 0/60 | Pending |
| `B17` | `D11` — Live DAST, Network, TLS & Proxy | 1/1 | `live` | 58 | 0/58 | Pending |

## Top Triggered Rules Across Completed Targets

| Rule ID | Total Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5,519 |
| `SMG-ENG-LEAK` | 1,005 |
| `SMG-ENG-DEADLOCK` | 848 |
| `SMG-CICD-002` | 671 |
| `SMG-WEB3-SOLANA` | 466 |
| `SMG-ENG-INT` | 465 |
| `SMG-CSRF-001` | 445 |
| `SMG-FE-ERR` | 316 |
| `SMG-AUTH-001` | 280 |
| `SMG-DEP-001` | 273 |
| `SMG-PATH-001` | 244 |
| `SMG-XSS-001` | 214 |
| `SMG-CRYPTO-001` | 202 |
| `SMG-SOL-ARBITRARY-CPI` | 194 |
| `SMG-WEB3-ACCESS` | 148 |
| `SMG-CFG-DOCKER` | 145 |
| `SMG-AI-PICKLE-RCE` | 141 |
| `SMG-CFG-CRYPTO` | 129 |
| `SMG-K8S-001` | 127 |
| `SMG-CMDI-001` | 114 |

## Methodology & Responsible Disclosure

- See [`METHODOLOGY.md`](./METHODOLOGY.md) for full hardware specs, binary verification, cloning/timeout policy, and reproducibility commands.
- **Responsible Disclosure:** Individual reports publish aggregate, reproducible telemetry only (pinned commit SHA, file/symbol counts, scan time, severity & Rule-ID counts) — never raw third-party code snippets or sensitive token values.
