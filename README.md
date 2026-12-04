# ShellMind Guard `v3.0.9` — 1,015-Target Real-World Security Benchmark

Reproducible, zero-shortcut benchmark corpus evaluating **[ShellMind Guard `v3.0.9`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/v3.0.9)** across **1,015 real-world targets** (`957` unique public GitHub repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 execution batches (`B01`–`B17`)**.

## Live Benchmark Scorecard

| Metric | Value |
| :--- | :--- |
| **Engine Version** | `ShellMind Guard v3.0.9` (`177` rules) |
| **Binary SHA256** | `d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8` |
| **Progress** | **1,015 / 1,015 (100.0%)** — `971` completed, `44` errors/timeouts, `0` pending |
| **Total Source Files Scanned** | **265,890** (`1,606,634` symbols, `4,392,737` graph edges) |
| **Cumulative Scan Time** | **3281.30 s** |
| **Total Findings (All Severities)** | **20,852** (`CRITICAL`: 4,006, `HIGH`: 12,493, `MEDIUM`: 3,993, `LOW`: 360, `INFO`: 0) |
| **Zero-Finding Targets** | **310** / `971` completed |
| **Last Updated** | `2026-12-04 22:46 UTC` |

## Domain Overview (`D01`–`D11`)

| Domain | Name | Targets | Done | Files | Findings | Zero-Finding | Index |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `D01` | Web / App SAST & Auth | 186 | 186/186 | 75,016 | 2,922 | 56 | [INDEX](./reports/d01-web-sast-auth/INDEX.md) |
| `D02` | Cloud, IaC, K8s, CI/CD & Supply Chain | 122 | 122/122 | 26,621 | 803 | 41 | [INDEX](./reports/d02-cloud-iac-supply-chain/INDEX.md) |
| `D03` | Web3 / Smart Contracts | 112 | 112/112 | 13,289 | 1,193 | 35 | [INDEX](./reports/d03-web3-smart-contracts/INDEX.md) |
| `D04` | Memory, Systems & Formal Core | 112 | 112/112 | 26,427 | 4,940 | 17 | [INDEX](./reports/d04-memory-systems-formal/INDEX.md) |
| `D05` | AI, LLM, ML & MCP Security | 91 | 91/91 | 34,633 | 1,194 | 26 | [INDEX](./reports/d05-ai-llm-ml-mcp/INDEX.md) |
| `D06` | Cryptography & Post-Quantum | 74 | 74/74 | 13,179 | 2,795 | 30 | [INDEX](./reports/d06-crypto-pqc/INDEX.md) |
| `D07` | Hardcoded Leak Detection | 60 | 60/60 | 12,818 | 1,464 | 28 | [INDEX](./reports/d07-leak-detection/INDEX.md) |
| `D08` | Hardware, Firmware & Embedded | 70 | 70/70 | 24,888 | 4,296 | 15 | [INDEX](./reports/d08-hardware-firmware-embedded/INDEX.md) |
| `D09` | API: GraphQL, gRPC & WebSocket | 70 | 70/70 | 10,120 | 472 | 40 | [INDEX](./reports/d09-api-graphql-grpc-ws/INDEX.md) |
| `D10` | Mobile: Android, iOS & Flutter | 60 | 60/60 | 28,899 | 702 | 22 | [INDEX](./reports/d10-mobile-android-ios-flutter/INDEX.md) |
| `D11` | Live DAST, Network, TLS & Proxy | 58 | 58/58 | 0 | 71 | 0 | [INDEX](./reports/d11-live-dast-tls/INDEX.md) |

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
| `B13` | `D07` — Hardcoded Leak Detection | 1/1 | `static` | 60 | 60/60 | Done (60/60 ok) |
| `B14` | `D08` — Hardware, Firmware & Embedded | 1/1 | `static` | 70 | 70/70 | Done (70/70 ok) |
| `B15` | `D09` — API: GraphQL, gRPC & WebSocket | 1/1 | `static` | 70 | 70/70 | Done (70/70 ok) |
| `B16` | `D10` — Mobile: Android, iOS & Flutter | 1/1 | `static` | 60 | 60/60 | Done (60/60 ok) |
| `B17` | `D11` — Live DAST, Network, TLS & Proxy | 1/1 | `live` | 58 | 58/58 | Done (14/58 ok) |

## Top Triggered Rules Across Completed Targets

| Rule ID | Total Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 7,597 |
| `SMG-ENG-LEAK` | 1,366 |
| `SMG-ENG-DEADLOCK` | 1,050 |
| `SMG-SEC-APIKEY` | 969 |
| `SMG-ENG-INT` | 874 |
| `SMG-HW-STACK` | 858 |
| `SMG-CICD-002` | 811 |
| `SMG-WEB3-SOLANA` | 466 |
| `SMG-CSRF-001` | 448 |
| `SMG-FE-ERR` | 362 |
| `SMG-DEP-001` | 350 |
| `SMG-PATH-001` | 318 |
| `SMG-AUTH-001` | 304 |
| `SMG-MOB-IPC` | 292 |
| `SMG-HW-LINKER` | 243 |
| `SMG-CRYPTO-001` | 239 |
| `SMG-XSS-001` | 217 |
| `SMG-SEC-AWS` | 204 |
| `SMG-SOL-ARBITRARY-CPI` | 194 |
| `SMG-MOB-STORAGE` | 191 |

## Methodology & Responsible Disclosure

- See [`METHODOLOGY.md`](./METHODOLOGY.md) for full hardware specs, binary verification, cloning/timeout policy, and reproducibility commands.
- **Responsible Disclosure:** Individual reports publish aggregate, reproducible telemetry only (pinned commit SHA, file/symbol counts, scan time, severity & Rule-ID counts) — never raw third-party code snippets or sensitive token values.
