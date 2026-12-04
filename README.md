# ShellMind Guard `v3.0.9` — 1,015-Target Real-World Security Benchmark

Reproducible, zero-shortcut benchmark corpus evaluating **[ShellMind Guard `v3.0.9`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/v3.0.9)** across **1,015 real-world targets** (`957` unique public GitHub repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 execution batches (`B01`–`B17`)**.

## Live Benchmark Scorecard

| Metric | Value |
| :--- | :--- |
| **Engine Version** | `ShellMind Guard v3.0.9` (`177` rules) |
| **Binary SHA256** | `d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8` |
| **Progress** | **62 / 1,015 (6.1%)** — `62` completed, `0` errors/timeouts, `953` pending |
| **Total Source Files Scanned** | **37,644** (`172,807` symbols, `1,201,186` graph edges) |
| **Cumulative Scan Time** | **321.24 s** |
| **Total Findings (All Severities)** | **1,924** (`CRITICAL`: 231, `HIGH`: 1,210, `MEDIUM`: 414, `LOW`: 69, `INFO`: 0) |
| **Zero-Finding Targets** | **11** / `62` completed |
| **Last Updated** | `2026-12-04 20:07 UTC` |

## Domain Overview (`D01`–`D11`)

| Domain | Name | Targets | Done | Files | Findings | Zero-Finding | Index |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D01` | Web / App SAST & Auth | 186 | 62/186 | 37,644 | 1,924 | 11 | [INDEX](./reports/d01-web-sast-auth/INDEX.md) |
| `D02` | Cloud, IaC, K8s, CI/CD & Supply Chain | 122 | 0/122 | 0 | 0 | 0 | [INDEX](./reports/d02-cloud-iac-supply-chain/INDEX.md) |
| `D03` | Web3 / Smart Contracts | 112 | 0/112 | 0 | 0 | 0 | [INDEX](./reports/d03-web3-smart-contracts/INDEX.md) |
| `D04` | Memory, Systems & Formal Core | 112 | 0/112 | 0 | 0 | 0 | [INDEX](./reports/d04-memory-systems-formal/INDEX.md) |
| `D05` | AI, LLM, ML & MCP Security | 91 | 0/91 | 0 | 0 | 0 | [INDEX](./reports/d05-ai-llm-ml-mcp/INDEX.md) |
| `D06` | Cryptography & Post-Quantum | 74 | 0/74 | 0 | 0 | 0 | [INDEX](./reports/d06-crypto-pqc/INDEX.md) |
| `D07` | Hardcoded Leak Detection | 60 | 0/60 | 0 | 0 | 0 | [INDEX](./reports/d07-leak-detection/INDEX.md) |
| `D08` | Hardware, Firmware & Embedded | 70 | 0/70 | 0 | 0 | 0 | [INDEX](./reports/d08-hardware-firmware-embedded/INDEX.md) |
| `D09` | API: GraphQL, gRPC & WebSocket | 70 | 0/70 | 0 | 0 | 0 | [INDEX](./reports/d09-api-graphql-grpc-ws/INDEX.md) |
| `D10` | Mobile: Android, iOS & Flutter | 60 | 0/60 | 0 | 0 | 0 | [INDEX](./reports/d10-mobile-android-ios-flutter/INDEX.md) |
| `D11` | Live DAST, Network, TLS & Proxy | 58 | 0/58 | 0 | 0 | 0 | [INDEX](./reports/d11-live-dast-tls/INDEX.md) |

## Execution Batch Plan (`B01`–`B17`)

| Batch | Domain | Part | Mode | Targets | Completed | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `B01` | `D01` — Web / App SAST & Auth | 1/3 | `static` | 62 | 62/62 | Done (62/62 ok) |
| `B02` | `D01` — Web / App SAST & Auth | 2/3 | `static` | 62 | 0/62 | Pending |
| `B03` | `D01` — Web / App SAST & Auth | 3/3 | `static` | 62 | 0/62 | Pending |
| `B04` | `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain | 1/2 | `static` | 61 | 0/61 | Pending |
| `B05` | `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain | 2/2 | `static` | 61 | 0/61 | Pending |
| `B06` | `D03` — Web3 / Smart Contracts | 1/2 | `static` | 56 | 0/56 | Pending |
| `B07` | `D03` — Web3 / Smart Contracts | 2/2 | `static` | 56 | 0/56 | Pending |
| `B08` | `D04` — Memory, Systems & Formal Core | 1/2 | `static` | 56 | 0/56 | Pending |
| `B09` | `D04` — Memory, Systems & Formal Core | 2/2 | `static` | 56 | 0/56 | Pending |
| `B10` | `D05` — AI, LLM, ML & MCP Security | 1/2 | `static` | 46 | 0/46 | Pending |
| `B11` | `D05` — AI, LLM, ML & MCP Security | 2/2 | `static` | 45 | 0/45 | Pending |
| `B12` | `D06` — Cryptography & Post-Quantum | 1/1 | `static` | 74 | 0/74 | Pending |
| `B13` | `D07` — Hardcoded Leak Detection | 1/1 | `static` | 60 | 0/60 | Pending |
| `B14` | `D08` — Hardware, Firmware & Embedded | 1/1 | `static` | 70 | 0/70 | Pending |
| `B15` | `D09` — API: GraphQL, gRPC & WebSocket | 1/1 | `static` | 70 | 0/70 | Pending |
| `B16` | `D10` — Mobile: Android, iOS & Flutter | 1/1 | `static` | 60 | 0/60 | Pending |
| `B17` | `D11` — Live DAST, Network, TLS & Proxy | 1/1 | `live` | 58 | 0/58 | Pending |

## Top Triggered Rules Across Completed Targets

| Rule ID | Total Count |
| :--- | :---: |
| `SMG-XSS-001` | 167 |
| `SMG-DEP-001` | 164 |
| `SMG-CICD-002` | 155 |
| `SMG-ENG-DEADLOCK` | 145 |
| `SMG-ENG-LEAK` | 140 |
| `SMG-CSRF-001` | 131 |
| `SMG-CRYPTO-001` | 122 |
| `SMG-FE-ERR` | 101 |
| `SMG-AUTH-001` | 90 |
| `SMG-PATH-001` | 84 |
| `SMG-CFG-CRYPTO` | 83 |
| `SMG-SQLI-001` | 56 |
| `SMG-CMDI-001` | 52 |
| `SMG-SSRF-REDIRECT` | 47 |
| `SMG-CMDI-DESER` | 39 |
| `SMG-STATE-001` | 34 |
| `SMG-CFG-XXE` | 33 |
| `SMG-AI-PICKLE-RCE` | 28 |
| `SMG-CFG-COOKIE` | 28 |
| `SMG-SQLI-MASS` | 23 |

## Methodology & Responsible Disclosure

- See [`METHODOLOGY.md`](./METHODOLOGY.md) for full hardware specs, binary verification, cloning/timeout policy, and reproducibility commands.
- **Responsible Disclosure:** Individual reports publish aggregate, reproducible telemetry only (pinned commit SHA, file/symbol counts, scan time, severity & Rule-ID counts) — never raw third-party code snippets or sensitive token values.
