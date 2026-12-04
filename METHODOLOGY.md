# ShellMind Guard `v3.0.9` — 1,015-Target Benchmark Methodology

This document defines the exact, reproducible engineering protocol used to benchmark **[ShellMind Guard `v3.0.9`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/v3.0.9)** across all **1,015 real-world targets** (`957` unique public Git repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 sequential execution batches (`B01`–`B17`)**.

## 1. Frozen Engine & Hardware Fingerprint

| Parameter | Exact Value |
| :--- | :--- |
| **Scanner** | `ShellMind Guard` (`smg 3.0.9`, 177 rules, 18 languages) |
| **Binary SHA256** | `d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8` |
| **CPU** | Intel Core i5-6500 @ 3.20 GHz (4 cores) |
| **Memory** | 15 GiB RAM |
| **Storage** | NVMe SSD (ephemeral clones isolated under `~/.cache/smg_bench_tmp`, removed immediately after each scan) |
| **Execution Mode** | Strictly sequential (`1` repository or `1` container at a time) to guarantee uncontended wall-clock latency measurements |

## 2. Static Repository Protocol (`B01`–`B16` — 957 Unique Repos)

For every repository in `manifest/master_manifest.json`:

1. **Isolated Shallow Clone:** Cloned with `git clone --depth 1` (respecting `sparse_paths` where configured for multi-gigabyte monorepos).
2. **Exact Commit Pinning:** The resolved `HEAD` commit SHA (`git rev-parse HEAD`) and branch/ref are recorded in both `data/results.jsonl` and the repository's individual `.md` report so any third party can reproduce the exact scan on the exact snapshot.
3. **Unmodified `v3.0.9` Invocation:**
   ```bash
   smg scan <repo_dir> --json
   ```
   - Per-repository timeout: `600s` (10 minutes) — zero artificial file-count truncation or shortcuts.
   - Zero custom ignore overrides or per-repo rule disabling; every repository runs against the exact default `v3.0.9` rule catalog (`177` rules).
4. **Structured Telemetry Capture:**
   - Wall-clock duration (`ms`), files scanned, symbols, graph edges, routes, exit code, severity distribution (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `INFO`), confidence distribution (`Confirmed`, `Heuristic`), and per-Rule-ID counts.
5. **Immediate Disk Hygiene:** The cloned working tree is removed immediately in a `finally` block after telemetry extraction and report generation.

## 3. Live DAST & TLS Protocol (`B17` — 58 Targets)

- **Live TLS / BadSSL Matrix:** Executed via `smg tls <host:port> --json` (pure-Rust `rustls` + leaf X.509 validation + RFC 10024 `X25519MLKEM768` PQC probe + weak-DHE prime bit-length probe).
- **Local Docker DAST Targets:** Executed strictly `1` container at a time against loopback `127.0.0.1` via `smg dast <url> --json`, with guaranteed `docker rm -f` teardown after every run.

## 4. Responsible Disclosure & Ethical Reporting Policy

Scanning 957 real-world open-source repositories inevitably uncovers genuine security issues in third-party projects. To remain 100% ethical and compliant with Coordinated Vulnerability Disclosure (CVD):

- **No raw third-party code snippets, exploit payloads, or sensitive token values** are published in this repository.
- Every per-repository Markdown report publishes **aggregate, reproducible telemetry only**: pinned commit SHA, scan timing, file/symbol/edge counts, severity distribution, Rule-ID frequency breakdown, and the exact `smg v3.0.9` CLI command so maintainers and researchers can independently reproduce and triage findings locally.

## 5. Resumability & Determinism

- All completed runs are persisted atomically to `data/results.jsonl` (one JSON object per target).
- `scripts/run_batch.py` automatically skips completed `ok` targets on resume (unless `--force` is passed) and regenerates `README.md`, `reports/<domain>/INDEX.md`, and `data/summary.json` via `scripts/rebuild_dashboard.py` after every batch.
