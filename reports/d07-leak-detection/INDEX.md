# D07 — Hardcoded Leak Detection

- **Engine:** ShellMind Guard `v3.0.9`
- **Progress:** 60 / 60 (`60` ok, `0` failed/timeout)
- **Files Scanned:** 12,818 | **Total Findings:** 1,464 | **Zero-Finding Targets:** 28
- **Updated:** 2026-12-04 22:00 UTC

| ID | Batch | Target | Commit | Files | Time | Findings | Report |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `BM-0698` | `B13` | `gitleaks/gitleaks` | `5f6ec56c` | 200 | 802 ms | 99 | [Report](./BM-0698__gitleaks_gitleaks.md) |
| `BM-0699` | `B13` | `trufflesecurity/trufflehog` | `f0e85943` | 1,427 | 9.06 s | 19 | [Report](./BM-0699__trufflesecurity_trufflehog.md) |
| `BM-0700` | `B13` | `Yelp/detect-secrets` | `5e141933` | 126 | 451 ms | 9 | [Report](./BM-0700__Yelp_detect-secrets.md) |
| `BM-0701` | `B13` | `Samsung/CredSweeper` | `14b7e95a` | 242 | 1.84 s | 1048 | [Report](./BM-0701__Samsung_CredSweeper.md) |
| `BM-0702` | `B13` | `kubernetes/kubernetes` | `6892fb29` | 2,344 | 10.53 s | 5 | [Report](./BM-0702__kubernetes_kubernetes.md) |
| `BM-0703` | `B13` | `aws/aws-sdk-go-v2` | `1426a866` | 26 | 258 ms | 1 | [Report](./BM-0703__aws_aws-sdk-go-v2.md) |
| `BM-0704` | `B13` | `stripe/stripe-node` | `f4d501c7` | 365 | 14.26 s | 6 | [Report](./BM-0704__stripe_stripe-node.md) |
| `BM-0705` | `B13` | `stripe/stripe-python` | `659aa57b` | 1,703 | 14.97 s | 8 | [Report](./BM-0705__stripe_stripe-python.md) |
| `BM-0706` | `B13` | `supabase/supabase` | `d27060ca` | 58 | 338 ms | 10 | [Report](./BM-0706__supabase_supabase.md) |
| `BM-0707` | `B13` | `hashicorp/terraform-provider-aws` | `68ba7818` | 80 | 1.17 s | 0 | [Report](./BM-0707__hashicorp_terraform-provider-aws.md) |
| `BM-0708` | `B13` | `Infisical/infisical` | `4aedf2dc` | 1,868 | 28.94 s | 3 | [Report](./BM-0708__Infisical_infisical.md) |
| `BM-0709` | `B13` | `external-secrets/external-secrets` | `a7f3a6d0` | 0 | 18 ms | 0 | [Report](./BM-0709__external-secrets_external-secrets.md) |
| `BM-0710` | `B13` | `getsops/sops` | `e122fc94` | 99 | 1.34 s | 4 | [Report](./BM-0710__getsops_sops.md) |
| `BM-0711` | `B13` | `1Password/connect-sdk-go` | `fd5648e3` | 16 | 259 ms | 2 | [Report](./BM-0711__1Password_connect-sdk-go.md) |
| `BM-0712` | `B13` | `bitwarden/clients` | `0125688a` | 259 | 791 ms | 0 | [Report](./BM-0712__bitwarden_clients.md) |
| `BM-0713` | `B13` | `boto/botocore` | `eafc5e20` | 3 | 533 ms | 0 | [Report](./BM-0713__boto_botocore.md) |
| `BM-0714` | `B13` | `octokit/octokit.js` | `fa21b9e7` | 23 | 194 ms | 2 | [Report](./BM-0714__octokit_octokit.js.md) |
| `BM-0715` | `B13` | `twilio/twilio-node` | `7866e5e4` | 10 | 209 ms | 1 | [Report](./BM-0715__twilio_twilio-node.md) |
| `BM-0716` | `B13` | `slackapi/node-slack-sdk` | `c0f9d60f` | 439 | 1.54 s | 0 | [Report](./BM-0716__slackapi_node-slack-sdk.md) |
| `BM-0717` | `B13` | `googleapis/google-auth-library-nodejs` | `a95b8272` | 30 | 490 ms | 1 | [Report](./BM-0717__googleapis_google-auth-library-nodejs.md) |
| `BM-0718` | `B13` | `awslabs/git-secrets` | `7d6b970c` | 4 | 105 ms | 0 | [Report](./BM-0718__awslabs_git-secrets.md) |
| `BM-0719` | `B13` | `praetorian-inc/noseyparker` | `2e6e7f36` | 35 | 304 ms | 0 | [Report](./BM-0719__praetorian-inc_noseyparker.md) |
| `BM-0720` | `B13` | `DopplerHQ/cli` | `4af248f8` | 41 | 985 ms | 0 | [Report](./BM-0720__DopplerHQ_cli.md) |
| `BM-0721` | `B13` | `bitnami/sealed-secrets` | `53625dfe` | 11 | 241 ms | 0 | [Report](./BM-0721__bitnami_sealed-secrets.md) |
| `BM-0722` | `B13` | `cyberark/conjur` | `bfc444df` | 119 | 746 ms | 3 | [Report](./BM-0722__cyberark_conjur.md) |
| `BM-0723` | `B13` | `openbao/openbao` | `46655ee5` | 433 | 8.19 s | 60 | [Report](./BM-0723__openbao_openbao.md) |
| `BM-0724` | `B13` | `akeylesslabs/akeyless-go` | `fd8c36fc` | 7 | 226 ms | 0 | [Report](./BM-0724__akeylesslabs_akeyless-go.md) |
| `BM-0725` | `B13` | `Azure/azure-sdk-for-go` | `9e08a35c` | 46 | 1.25 s | 1 | [Report](./BM-0725__Azure_azure-sdk-for-go.md) |
| `BM-0726` | `B13` | `googleapis/google-cloud-go` | `a5e9ef88` | 71 | 1.02 s | 1 | [Report](./BM-0726__googleapis_google-cloud-go.md) |
| `BM-0727` | `B13` | `sendgrid/sendgrid-nodejs` | `498e2329` | 5 | 172 ms | 0 | [Report](./BM-0727__sendgrid_sendgrid-nodejs.md) |
| `BM-0728` | `B13` | `mailgun/mailgun-go` | `a41768b0` | 113 | 4.33 s | 1 | [Report](./BM-0728__mailgun_mailgun-go.md) |
| `BM-0729` | `B13` | `OWASP/wrongsecrets` | `b3e65ac4` | 151 | 584 ms | 2 | [Report](./BM-0729__OWASP_wrongsecrets.md) |
| `BM-0730` | `B13` | `hashicorp/vault-secrets-operator` | `ade4f948` | 15 | 412 ms | 0 | [Report](./BM-0730__hashicorp_vault-secrets-operator.md) |
| `BM-0731` | `B13` | `hashicorp/envconsul` | `f7f25c07` | 22 | 1.50 s | 3 | [Report](./BM-0731__hashicorp_envconsul.md) |
| `BM-0732` | `B13` | `tellerops/teller` | `bee4b3f0` | 0 | 21 ms | 0 | [Report](./BM-0732__tellerops_teller.md) |
| `BM-0733` | `B13` | `segmentio/chamber` | `5f93f5f3` | 8 | 250 ms | 0 | [Report](./BM-0733__segmentio_chamber.md) |
| `BM-0734` | `B13` | `GoogleCloudPlatform/berglas` | `d0c72a0e` | 22 | 295 ms | 1 | [Report](./BM-0734__GoogleCloudPlatform_berglas.md) |
| `BM-0735` | `B13` | `keepassxreboot/keepassxc` | `2bc4c186` | 79 | 878 ms | 0 | [Report](./BM-0735__keepassxreboot_keepassxc.md) |
| `BM-0736` | `B13` | `dani-garcia/vaultwarden` | `e8ad85f7` | 27 | 1.55 s | 6 | [Report](./BM-0736__dani-garcia_vaultwarden.md) |
| `BM-0737` | `B13` | `passbolt/passbolt_api` | `87281294` | 88 | 432 ms | 0 | [Report](./BM-0737__passbolt_passbolt_api.md) |
| `BM-0738` | `B13` | `git-ecosystem/git-credential-manager` | `ccf360b6` | 0 | 37 ms | 0 | [Report](./BM-0738__git-ecosystem_git-credential-manager.md) |
| `BM-0739` | `B13` | `zalando/zally` | `6846db56` | 203 | 540 ms | 3 | [Report](./BM-0739__zalando_zally.md) |
| `BM-0740` | `B13` | `stripe/stripe-go` | `15bcf99d` | 631 | 22.00 s | 1 | [Report](./BM-0740__stripe_stripe-go.md) |
| `BM-0741` | `B13` | `aws/aws-sdk-js-v3` | `55525194` | 20 | 120 ms | 0 | [Report](./BM-0741__aws_aws-sdk-js-v3.md) |
| `BM-0742` | `B13` | `octokit/octokit.rb` | `6d02a4b5` | 83 | 478 ms | 0 | [Report](./BM-0742__octokit_octokit.rb.md) |
| `BM-0743` | `B13` | `PyGithub/PyGithub` | `30aacf6c` | 183 | 3.16 s | 2 | [Report](./BM-0743__PyGithub_PyGithub.md) |
| `BM-0744` | `B13` | `gitleaks/gitleaks-action` | `bcfb9cce` | 4 | 202 ms | 0 | [Report](./BM-0744__gitleaks_gitleaks-action.md) |
| `BM-0745` | `B13` | `aws/aws-secretsmanager-caching-python` | `b66d1a98` | 8 | 205 ms | 0 | [Report](./BM-0745__aws_aws-secretsmanager-caching-python.md) |
| `BM-0746` | `B13` | `secretlint/secretlint` | `1ef7689b` | 619 | 1.47 s | 151 | [Report](./BM-0746__secretlint_secretlint.md) |
| `BM-0747` | `B13` | `GitGuardian/ggshield` | `014f6084` | 71 | 598 ms | 2 | [Report](./BM-0747__GitGuardian_ggshield.md) |
| `BM-0748` | `B13` | `IBM/detect-secrets` | `f4b775c5` | 54 | 522 ms | 3 | [Report](./BM-0748__IBM_detect-secrets.md) |
| `BM-0749` | `B13` | `hashicorp/vault-k8s` | `64c68e73` | 11 | 446 ms | 0 | [Report](./BM-0749__hashicorp_vault-k8s.md) |
| `BM-0750` | `B13` | `bank-vaults/bank-vaults` | `1f70cabc` | 0 | 16 ms | 0 | [Report](./BM-0750__bank-vaults_bank-vaults.md) |
| `BM-0751` | `B13` | `1Password/onepassword-operator` | `8557e7f1` | 0 | 18 ms | 0 | [Report](./BM-0751__1Password_onepassword-operator.md) |
| `BM-0752` | `B13` | `go-webauthn/webauthn` | `115b6565` | 15 | 363 ms | 0 | [Report](./BM-0752__go-webauthn_webauthn.md) |
| `BM-0753` | `B13` | `MasterKale/SimpleWebAuthn` | `01d1a640` | 85 | 549 ms | 0 | [Report](./BM-0753__MasterKale_SimpleWebAuthn.md) |
| `BM-0754` | `B13` | `duo-labs/py_webauthn` | `c9ba2b7d` | 54 | 325 ms | 0 | [Report](./BM-0754__duo-labs_py_webauthn.md) |
| `BM-0755` | `B13` | `AzureAD/microsoft-authentication-library-for-python` | `efe27a1d` | 24 | 756 ms | 3 | [Report](./BM-0755__AzureAD_microsoft-authentication-library-for-python.md) |
| `BM-0756` | `B13` | `AzureAD/microsoft-authentication-library-for-js` | `70dc7735` | 78 | 582 ms | 0 | [Report](./BM-0756__AzureAD_microsoft-authentication-library-for-js.md) |
| `BM-0757` | `B13` | `googleapis/google-auth-library-python` | `2ea24b03` | 60 | 784 ms | 3 | [Report](./BM-0757__googleapis_google-auth-library-python.md) |
