# ShellMind Guard `v3.0.9` — 1,015-Target Real-World Security Benchmark

Reproducible, zero-shortcut benchmark corpus evaluating **[ShellMind Guard `v3.0.9`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/v3.0.9)** across **1,015 real-world targets** (`957` unique public GitHub repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 execution batches (`B01`–`B17`)**.

## Live Benchmark Scorecard

| Metric | Value |
| :--- | :--- |
| **Engine Version** | `ShellMind Guard v3.0.9` (`177` rules) |
| **Binary SHA256** | `d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8` |
| **Progress** | **124 / 1,015 (12.2%)** — `124` completed, `0` errors/timeouts, `891` pending |
| **Total Source Files Scanned** | **55,771** (`265,129` symbols, `1,360,557` graph edges) |
| **Cumulative Scan Time** | **478.85 s** |
| **Total Findings (All Severities)** | **2,494** (`CRITICAL`: 286, `HIGH`: 1,607, `MEDIUM`: 516, `LOW`: 85, `INFO`: 0) |
| **Zero-Finding Targets** | **31** / `124` completed |
| **Last Updated** | `2026-12-04 20:16 UTC` |

## Domain Overview (`D01`–`D11`)

| Domain | Name | Targets | Done | Files | Findings | Zero-Finding | Index |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D01` | Web / App SAST & Auth | 186 | 124/186 | 55,771 | 2,494 | 31 | [INDEX](./reports/d01-web-sast-auth/INDEX.md) |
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
| `B02` | `D01` — Web / App SAST & Auth | 2/3 | `static` | 62 | 62/62 | Done (62/62 ok) |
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
| `SMG-CSRF-001` | 264 |
| `SMG-DEP-001` | 209 |
| `SMG-XSS-001` | 189 |
| `SMG-CICD-002` | 161 |
| `SMG-ENG-DEADLOCK` | 147 |
| `SMG-AUTH-001` | 145 |
| `SMG-ENG-LEAK` | 143 |
| `SMG-FE-ERR` | 135 |
| `SMG-CRYPTO-001` | 128 |
| `SMG-PATH-001` | 107 |
| `SMG-CFG-CRYPTO` | 93 |
| `SMG-SQLI-001` | 71 |
| `SMG-SSRF-REDIRECT` | 55 |
| `SMG-CMDI-001` | 54 |
| `SMG-CMDI-DESER` | 49 |
| `SMG-CFG-COOKIE` | 41 |
| `SMG-CFG-DOCKER` | 41 |
| `SMG-CFG-XXE` | 39 |
| `SMG-STATE-001` | 35 |
| `SMG-AI-PICKLE-RCE` | 33 |

## Methodology & Responsible Disclosure

- See [`METHODOLOGY.md`](./METHODOLOGY.md) for full hardware specs, binary verification, cloning/timeout policy, and reproducibility commands.
- **Responsible Disclosure:** Individual reports publish aggregate, reproducible telemetry only (pinned commit SHA, file/symbol counts, scan time, severity & Rule-ID counts) — never raw third-party code snippets or sensitive token values.
