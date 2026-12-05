# D06 — Cryptography & Post-Quantum

- **Engine:** ShellMind Guard `v3.0.9`
- **Progress:** 74 / 74 (`74` ok, `0` failed/timeout)
- **Files Scanned:** 13,179 | **Total Findings:** 2,795 | **Zero-Finding Targets:** 30
- **Updated:** 2026-12-05 02:50 UTC

| ID | Batch | Target | Commit | Files | Time | Findings | Report |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `BM-0624` | `B12` | `C2SP/wycheproof` | `c0cfeee0` | 85 | 283 ms | 2 | [Report](./BM-0624__C2SP_wycheproof.md) |
| `BM-0625` | `B12` | `chromium/badssl.com` | `bfc80f7c` | 245 | 325 ms | 15 | [Report](./BM-0625__chromium_badssl.com.md) |
| `BM-0626` | `B12` | `mozilla/ssl-config-generator` | `99178dca` | 11 | 126 ms | 0 | [Report](./BM-0626__mozilla_ssl-config-generator.md) |
| `BM-0627` | `B12` | `testssl/testssl.sh` | `7592b6a6` | 37 | 394 ms | 8 | [Report](./BM-0627__testssl_testssl.sh.md) |
| `BM-0628` | `B12` | `open-quantum-safe/liboqs` | `c6afe364` | 5,797 | 44.20 s | 1512 | [Report](./BM-0628__open-quantum-safe_liboqs.md) |
| `BM-0629` | `B12` | `google/boringssl` | `28b35f3b` | 388 | 5.17 s | 3 | [Report](./BM-0629__google_boringssl.md) |
| `BM-0630` | `B12` | `rustls/rustls` | `1a35084b` | 305 | 3.26 s | 77 | [Report](./BM-0630__rustls_rustls.md) |
| `BM-0631` | `B12` | `RustCrypto/hashes` | `13ef7915` | 218 | 845 ms | 23 | [Report](./BM-0631__RustCrypto_hashes.md) |
| `BM-0632` | `B12` | `RustCrypto/signatures` | `69d25bc5` | 170 | 1.07 s | 28 | [Report](./BM-0632__RustCrypto_signatures.md) |
| `BM-0633` | `B12` | `jedisct1/libsodium` | `8524e1f3` | 487 | 2.48 s | 48 | [Report](./BM-0633__jedisct1_libsodium.md) |
| `BM-0634` | `B12` | `FiloSottile/age` | `27282b6f` | 41 | 638 ms | 5 | [Report](./BM-0634__FiloSottile_age.md) |
| `BM-0635` | `B12` | `pq-crystals/kyber` | `3edd5af5` | 70 | 564 ms | 9 | [Report](./BM-0635__pq-crystals_kyber.md) |
| `BM-0636` | `B12` | `wolfSSL/wolfssl` | `31b69197` | 453 | 23.75 s | 155 | [Report](./BM-0636__wolfSSL_wolfssl.md) |
| `BM-0637` | `B12` | `Mbed-TLS/mbedtls` | `ae4c2b25` | 48 | 1.37 s | 38 | [Report](./BM-0637__Mbed-TLS_mbedtls.md) |
| `BM-0638` | `B12` | `gnutls/gnutls` | `1c8c7eab` | 510 | 6.97 s | 100 | [Report](./BM-0638__gnutls_gnutls.md) |
| `BM-0639` | `B12` | `aws/aws-lc` | `5f092fe7` | 276 | 3.65 s | 2 | [Report](./BM-0639__aws_aws-lc.md) |
| `BM-0640` | `B12` | `cloudflare/circl` | `31be93db` | 107 | 1.03 s | 0 | [Report](./BM-0640__cloudflare_circl.md) |
| `BM-0641` | `B12` | `dalek-cryptography/curve25519-dalek` | `015e476f` | 59 | 2.43 s | 0 | [Report](./BM-0641__dalek-cryptography_curve25519-dalek.md) |
| `BM-0642` | `B12` | `signalapp/libsignal` | `d6127470` | 41 | 764 ms | 0 | [Report](./BM-0642__signalapp_libsignal.md) |
| `BM-0643` | `B12` | `zkcrypto/bls12_381` | `24f6b89c` | 42 | 760 ms | 4 | [Report](./BM-0643__zkcrypto_bls12_381.md) |
| `BM-0644` | `B12` | `Consensys/gnark-crypto` | `f708dfb8` | 115 | 1.30 s | 0 | [Report](./BM-0644__Consensys_gnark-crypto.md) |
| `BM-0645` | `B12` | `golang/crypto` | `d9f41beb` | 45 | 916 ms | 3 | [Report](./BM-0645__golang_crypto.md) |
| `BM-0646` | `B12` | `pyca/cryptography` | `36b661e4` | 120 | 1.53 s | 3 | [Report](./BM-0646__pyca_cryptography.md) |
| `BM-0647` | `B12` | `bcgit/bc-java` | `118a29d9` | 529 | 5.31 s | 0 | [Report](./BM-0647__bcgit_bc-java.md) |
| `BM-0648` | `B12` | `libressl/portable` | `faaa1b47` | 0 | 20 ms | 0 | [Report](./BM-0648__libressl_portable.md) |
| `BM-0649` | `B12` | `gpg/libgcrypt` | `0b612678` | 180 | 4.03 s | 61 | [Report](./BM-0649__gpg_libgcrypt.md) |
| `BM-0650` | `B12` | `randombit/botan` | `2bf33f9e` | 425 | 5.18 s | 1 | [Report](./BM-0650__randombit_botan.md) |
| `BM-0651` | `B12` | `weidai11/cryptopp` | `5873a73a` | 488 | 8.56 s | 100 | [Report](./BM-0651__weidai11_cryptopp.md) |
| `BM-0652` | `B12` | `tink-crypto/tink-go` | `f9e7db55` | 156 | 1.45 s | 0 | [Report](./BM-0652__tink-crypto_tink-go.md) |
| `BM-0653` | `B12` | `RustCrypto/AEADs` | `1ad33160` | 3 | 109 ms | 0 | [Report](./BM-0653__RustCrypto_AEADs.md) |
| `BM-0654` | `B12` | `RustCrypto/elliptic-curves` | `d2313581` | 41 | 2.48 s | 0 | [Report](./BM-0654__RustCrypto_elliptic-curves.md) |
| `BM-0655` | `B12` | `RustCrypto/RSA` | `90fb1871` | 46 | 459 ms | 1 | [Report](./BM-0655__RustCrypto_RSA.md) |
| `BM-0656` | `B12` | `RustCrypto/KEMs` | `b26db85a` | 10 | 209 ms | 0 | [Report](./BM-0656__RustCrypto_KEMs.md) |
| `BM-0657` | `B12` | `pq-crystals/dilithium` | `d35ba3fe` | 37 | 275 ms | 7 | [Report](./BM-0657__pq-crystals_dilithium.md) |
| `BM-0658` | `B12` | `open-quantum-safe/oqs-provider` | `bad5f866` | 13 | 673 ms | 5 | [Report](./BM-0658__open-quantum-safe_oqs-provider.md) |
| `BM-0659` | `B12` | `cloudflare/cfssl` | `e67926cc` | 9 | 302 ms | 0 | [Report](./BM-0659__cloudflare_cfssl.md) |
| `BM-0660` | `B12` | `smallstep/certificates` | `06260755` | 92 | 1.20 s | 6 | [Report](./BM-0660__smallstep_certificates.md) |
| `BM-0661` | `B12` | `letsencrypt/boulder` | `e244c9b0` | 4 | 506 ms | 0 | [Report](./BM-0661__letsencrypt_boulder.md) |
| `BM-0662` | `B12` | `aws/s2n-tls` | `176512ae` | 274 | 1.82 s | 2 | [Report](./BM-0662__aws_s2n-tls.md) |
| `BM-0663` | `B12` | `quictls/openssl` | `854e83a0` | 57 | 2.40 s | 32 | [Report](./BM-0663__quictls_openssl.md) |
| `BM-0664` | `B12` | `h2o/picotls` | `e999a3d9` | 24 | 1.95 s | 36 | [Report](./BM-0664__h2o_picotls.md) |
| `BM-0665` | `B12` | `wolfSSL/wolfssh` | `b3d53c50` | 16 | 1.32 s | 3 | [Report](./BM-0665__wolfSSL_wolfssh.md) |
| `BM-0666` | `B12` | `RustCrypto/traits` | `6c1eab1e` | 31 | 278 ms | 0 | [Report](./BM-0666__RustCrypto_traits.md) |
| `BM-0667` | `B12` | `RustCrypto/password-hashes` | `b26f94fc` | 19 | 594 ms | 17 | [Report](./BM-0667__RustCrypto_password-hashes.md) |
| `BM-0668` | `B12` | `RustCrypto/formats` | `b90098f2` | 43 | 268 ms | 0 | [Report](./BM-0668__RustCrypto_formats.md) |
| `BM-0669` | `B12` | `dalek-cryptography/ed25519-dalek` | `c1d6fef6` | 0 | 17 ms | 0 | [Report](./BM-0669__dalek-cryptography_ed25519-dalek.md) |
| `BM-0670` | `B12` | `dalek-cryptography/x25519-dalek` | `2ddda073` | 2 | 124 ms | 0 | [Report](./BM-0670__dalek-cryptography_x25519-dalek.md) |
| `BM-0671` | `B12` | `BLAKE3-team/BLAKE3` | `3d2992d4` | 47 | 1.38 s | 67 | [Report](./BM-0671__BLAKE3-team_BLAKE3.md) |
| `BM-0672` | `B12` | `P-H-C/phc-winner-argon2` | `f57e61e1` | 19 | 464 ms | 6 | [Report](./BM-0672__P-H-C_phc-winner-argon2.md) |
| `BM-0673` | `B12` | `open-quantum-safe/liboqs-python` | `7bda5845` | 4 | 223 ms | 0 | [Report](./BM-0673__open-quantum-safe_liboqs-python.md) |
| `BM-0674` | `B12` | `PQClean/PQClean` | `0586a824` | 38 | 258 ms | 0 | [Report](./BM-0674__PQClean_PQClean.md) |
| `BM-0675` | `B12` | `cloudflare/go` | `37bc41c6` | 30 | 1.01 s | 12 | [Report](./BM-0675__cloudflare_go.md) |
| `BM-0676` | `B12` | `FiloSottile/mkcert` | `1c1dc4ed` | 12 | 198 ms | 0 | [Report](./BM-0676__FiloSottile_mkcert.md) |
| `BM-0677` | `B12` | `caddyserver/certmagic` | `a40b9dfa` | 29 | 703 ms | 0 | [Report](./BM-0677__caddyserver_certmagic.md) |
| `BM-0678` | `B12` | `go-acme/lego` | `7133f73f` | 24 | 198 ms | 0 | [Report](./BM-0678__go-acme_lego.md) |
| `BM-0679` | `B12` | `panva/jose` | `6c38c86f` | 47 | 394 ms | 1 | [Report](./BM-0679__panva_jose.md) |
| `BM-0680` | `B12` | `RustCrypto/block-ciphers` | `9a84f2f8` | 27 | 262 ms | 5 | [Report](./BM-0680__RustCrypto_block-ciphers.md) |
| `BM-0681` | `B12` | `RustCrypto/stream-ciphers` | `6ed73d67` | 13 | 232 ms | 30 | [Report](./BM-0681__RustCrypto_stream-ciphers.md) |
| `BM-0682` | `B12` | `RustCrypto/MACs` | `753c4b6c` | 7 | 138 ms | 0 | [Report](./BM-0682__RustCrypto_MACs.md) |
| `BM-0683` | `B12` | `RustCrypto/KDFs` | `75efa88f` | 3 | 153 ms | 0 | [Report](./BM-0683__RustCrypto_KDFs.md) |
| `BM-0684` | `B12` | `RustCrypto/utils` | `35a6396e` | 6 | 301 ms | 2 | [Report](./BM-0684__RustCrypto_utils.md) |
| `BM-0685` | `B12` | `dalek-cryptography/subtle` | `369e7463` | 1 | 195 ms | 0 | [Report](./BM-0685__dalek-cryptography_subtle.md) |
| `BM-0686` | `B12` | `orion-rs/orion` | `5ae85399` | 103 | 1.60 s | 1 | [Report](./BM-0686__orion-rs_orion.md) |
| `BM-0687` | `B12` | `rpgp/rpgp` | `45e2b685` | 28 | 382 ms | 0 | [Report](./BM-0687__rpgp_rpgp.md) |
| `BM-0688` | `B12` | `ProtonMail/gopenpgp` | `dcc4859a` | 28 | 396 ms | 0 | [Report](./BM-0688__ProtonMail_gopenpgp.md) |
| `BM-0689` | `B12` | `google/go-tpm` | `c3959989` | 48 | 840 ms | 0 | [Report](./BM-0689__google_go-tpm.md) |
| `BM-0690` | `B12` | `tpm2-software/tpm2-tss` | `d6aec030` | 138 | 1.47 s | 97 | [Report](./BM-0690__tpm2-software_tpm2-tss.md) |
| `BM-0691` | `B12` | `OpenSC/OpenSC` | `d0571189` | 166 | 4.43 s | 212 | [Report](./BM-0691__OpenSC_OpenSC.md) |
| `BM-0692` | `B12` | `Yubico/yubihsm-shell` | `6195c1b6` | 23 | 714 ms | 40 | [Report](./BM-0692__Yubico_yubihsm-shell.md) |
| `BM-0693` | `B12` | `cloudflare/redoctober` | `06fca39f` | 1 | 260 ms | 0 | [Report](./BM-0693__cloudflare_redoctober.md) |
| `BM-0694` | `B12` | `aws/aws-encryption-sdk-python` | `ba0e2352` | 42 | 472 ms | 0 | [Report](./BM-0694__aws_aws-encryption-sdk-python.md) |
| `BM-0695` | `B12` | `auth0/node-jsonwebtoken` | `b924272f` | 65 | 193 ms | 4 | [Report](./BM-0695__auth0_node-jsonwebtoken.md) |
| `BM-0696` | `B12` | `jpadilla/pyjwt` | `0d231bfe` | 12 | 241 ms | 1 | [Report](./BM-0696__jpadilla_pyjwt.md) |
| `BM-0697` | `B12` | `golang-jwt/jwt` | `fbcecfe9` | 49 | 313 ms | 11 | [Report](./BM-0697__golang-jwt_jwt.md) |
