# D01 — Web / App SAST & Auth

- **Engine:** ShellMind Guard `v3.0.9`
- **Progress:** 62 / 186 (`62` ok, `0` failed/timeout)
- **Files Scanned:** 37,644 | **Total Findings:** 1,924 | **Zero-Finding Targets:** 11
- **Updated:** 2026-12-04 20:07 UTC

| ID | Batch | Target | Commit | Files | Time | Findings | Report |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| `BM-0001` | `B01` | `OWASP-Benchmark/BenchmarkPython` | `f1291485` | 1,258 | 5.20 s | 313 | [Report](./BM-0001__OWASP-Benchmark_BenchmarkPython.md) |
| `BM-0002` | `B01` | `we45/Vulnerable-Flask-App` | `b6a4f97a` | 9 | 204 ms | 12 | [Report](./BM-0002__we45_Vulnerable-Flask-App.md) |
| `BM-0003` | `B01` | `tiangolo/fastapi` | `8e36534d` | 718 | 3.02 s | 44 | [Report](./BM-0003__tiangolo_fastapi.md) |
| `BM-0004` | `B01` | `django/django` | `6627fe51` | 152 | 1.70 s | 8 | [Report](./BM-0004__django_django.md) |
| `BM-0005` | `B01` | `juice-shop/juice-shop` | `bbcf2697` | 677 | 6.67 s | 58 | [Report](./BM-0005__juice-shop_juice-shop.md) |
| `BM-0006` | `B01` | `OWASP/NodeGoat` | `c5cb68a7` | 61 | 684 ms | 23 | [Report](./BM-0006__OWASP_NodeGoat.md) |
| `BM-0007` | `B01` | `expressjs/express` | `43fca52d` | 152 | 745 ms | 0 | [Report](./BM-0007__expressjs_express.md) |
| `BM-0008` | `B01` | `grafana/grafana` | `d5220098` | 693 | 5.67 s | 32 | [Report](./BM-0008__grafana_grafana.md) |
| `BM-0009` | `B01` | `vercel/next.js` | `b235f788` | 531 | 10.81 s | 24 | [Report](./BM-0009__vercel_next.js.md) |
| `BM-0010` | `B01` | `hashicorp/vault` | `e2c16192` | 4,610 | 43.96 s | 328 | [Report](./BM-0010__hashicorp_vault.md) |
| `BM-0011` | `B01` | `gin-gonic/gin` | `eb4d4b52` | 72 | 632 ms | 5 | [Report](./BM-0011__gin-gonic_gin.md) |
| `BM-0012` | `B01` | `gofiber/fiber` | `2cb1d65a` | 274 | 4.16 s | 26 | [Report](./BM-0012__gofiber_fiber.md) |
| `BM-0013` | `B01` | `go-gitea/gitea` | `a7794538` | 881 | 10.44 s | 14 | [Report](./BM-0013__go-gitea_gitea.md) |
| `BM-0014` | `B01` | `OWASP-Benchmark/BenchmarkJava` | `cf1a3e95` | 2,820 | 12.89 s | 243 | [Report](./BM-0014__OWASP-Benchmark_BenchmarkJava.md) |
| `BM-0015` | `B01` | `WebGoat/WebGoat` | `65e84bfd` | 635 | 20.75 s | 50 | [Report](./BM-0015__WebGoat_WebGoat.md) |
| `BM-0016` | `B01` | `spring-projects/spring-security` | `e600dcdc` | 3,300 | 23.75 s | 26 | [Report](./BM-0016__spring-projects_spring-security.md) |
| `BM-0017` | `B01` | `keycloak/keycloak` | `c41e335a` | 1,632 | 12.49 s | 14 | [Report](./BM-0017__keycloak_keycloak.md) |
| `BM-0018` | `B01` | `actix/actix-web` | `7cc312d6` | 367 | 3.25 s | 49 | [Report](./BM-0018__actix_actix-web.md) |
| `BM-0019` | `B01` | `tokio-rs/axum` | `42236ec2` | 405 | 4.23 s | 26 | [Report](./BM-0019__tokio-rs_axum.md) |
| `BM-0020` | `B01` | `rwf2/Rocket` | `0ca096f7` | 566 | 10.03 s | 10 | [Report](./BM-0020__rwf2_Rocket.md) |
| `BM-0021` | `B01` | `digininja/DVWA` | `502ac150` | 195 | 732 ms | 45 | [Report](./BM-0021__digininja_DVWA.md) |
| `BM-0022` | `B01` | `laravel/framework` | `1b57d01a` | 308 | 2.25 s | 2 | [Report](./BM-0022__laravel_framework.md) |
| `BM-0023` | `B01` | `symfony/security-http` | `3c58abdb` | 192 | 614 ms | 0 | [Report](./BM-0023__symfony_security-http.md) |
| `BM-0024` | `B01` | `OWASP/railsgoat` | `f5951f13` | 124 | 1.33 s | 18 | [Report](./BM-0024__OWASP_railsgoat.md) |
| `BM-0025` | `B01` | `heartcombo/devise` | `05811fb8` | 152 | 470 ms | 2 | [Report](./BM-0025__heartcombo_devise.md) |
| `BM-0026` | `B01` | `sinatra/sinatra` | `2e3f7913` | 89 | 487 ms | 8 | [Report](./BM-0026__sinatra_sinatra.md) |
| `BM-0027` | `B01` | `jerryhoff/WebGoat.NET` | `1c6cab19` | 169 | 985 ms | 4 | [Report](./BM-0027__jerryhoff_WebGoat.NET.md) |
| `BM-0028` | `B01` | `dotnet/aspnetcore` | `d9f12370` | 510 | 1.68 s | 4 | [Report](./BM-0028__dotnet_aspnetcore.md) |
| `BM-0029` | `B01` | `nestjs/nest` | `18326f41` | 425 | 1.74 s | 0 | [Report](./BM-0029__nestjs_nest.md) |
| `BM-0030` | `B01` | `fastify/fastify` | `34402707` | 139 | 1.46 s | 1 | [Report](./BM-0030__fastify_fastify.md) |
| `BM-0031` | `B01` | `sveltejs/kit` | `e05a2ac5` | 379 | 2.38 s | 3 | [Report](./BM-0031__sveltejs_kit.md) |
| `BM-0032` | `B01` | `remix-run/react-router` | `84134255` | 76 | 3.25 s | 16 | [Report](./BM-0032__remix-run_react-router.md) |
| `BM-0033` | `B01` | `honojs/hono` | `717dc17c` | 270 | 1.20 s | 1 | [Report](./BM-0033__honojs_hono.md) |
| `BM-0034` | `B01` | `adonisjs/core` | `75708040` | 150 | 706 ms | 3 | [Report](./BM-0034__adonisjs_core.md) |
| `BM-0035` | `B01` | `strapi/strapi` | `231b9848` | 688 | 4.07 s | 3 | [Report](./BM-0035__strapi_strapi.md) |
| `BM-0036` | `B01` | `directus/directus` | `2395bac5` | 872 | 3.96 s | 55 | [Report](./BM-0036__directus_directus.md) |
| `BM-0037` | `B01` | `n8n-io/n8n` | `0f614731` | 3,218 | 27.84 s | 67 | [Report](./BM-0037__n8n-io_n8n.md) |
| `BM-0038` | `B01` | `nocodb/nocodb` | `a9399419` | 1,478 | 24.91 s | 72 | [Report](./BM-0038__nocodb_nocodb.md) |
| `BM-0039` | `B01` | `calcom/cal.com` | `ae027bb7` | 439 | 1.63 s | 3 | [Report](./BM-0039__calcom_cal.com.md) |
| `BM-0040` | `B01` | `labstack/echo` | `59aacddc` | 58 | 696 ms | 0 | [Report](./BM-0040__labstack_echo.md) |
| `BM-0041` | `B01` | `go-chi/chi` | `c64ed7d6` | 64 | 345 ms | 0 | [Report](./BM-0041__go-chi_chi.md) |
| `BM-0042` | `B01` | `supabase/auth` | `0c8e2523` | 350 | 1.99 s | 12 | [Report](./BM-0042__supabase_auth.md) |
| `BM-0043` | `B01` | `ory/hydra` | `4174065f` | 130 | 549 ms | 2 | [Report](./BM-0043__ory_hydra.md) |
| `BM-0044` | `B01` | `ory/kratos` | `b86338da` | 749 | 1.80 s | 2 | [Report](./BM-0044__ory_kratos.md) |
| `BM-0045` | `B01` | `authelia/authelia` | `f2cfc5ac` | 112 | 1.01 s | 1 | [Report](./BM-0045__authelia_authelia.md) |
| `BM-0046` | `B01` | `mattermost/mattermost` | `a3c9fb48` | 479 | 13.09 s | 21 | [Report](./BM-0046__mattermost_mattermost.md) |
| `BM-0047` | `B01` | `goauthentik/authentik` | `a00bfafe` | 241 | 4.15 s | 4 | [Report](./BM-0047__goauthentik_authentik.md) |
| `BM-0048` | `B01` | `pallets/flask` | `49943b5a` | 24 | 411 ms | 1 | [Report](./BM-0048__pallets_flask.md) |
| `BM-0049` | `B01` | `encode/starlette` | `3b1f01ec` | 36 | 436 ms | 0 | [Report](./BM-0049__encode_starlette.md) |
| `BM-0050` | `B01` | `saleor/saleor` | `f2f4d444` | 431 | 1.22 s | 0 | [Report](./BM-0050__saleor_saleor.md) |
| `BM-0051` | `B01` | `quarkusio/quarkus` | `ffc3bce5` | 341 | 2.83 s | 1 | [Report](./BM-0051__quarkusio_quarkus.md) |
| `BM-0052` | `B01` | `micronaut-projects/micronaut-security` | `03ad90c8` | 1,018 | 2.93 s | 3 | [Report](./BM-0052__micronaut-projects_micronaut-security.md) |
| `BM-0053` | `B01` | `ktorio/ktor` | `9ea65992` | 342 | 1.67 s | 0 | [Report](./BM-0053__ktorio_ktor.md) |
| `BM-0054` | `B01` | `vapor/vapor` | `098aabfe` | 175 | 1.28 s | 0 | [Report](./BM-0054__vapor_vapor.md) |
| `BM-0055` | `B01` | `discourse/discourse` | `f35705ef` | 188 | 2.77 s | 134 | [Report](./BM-0055__discourse_discourse.md) |
| `BM-0056` | `B01` | `mastodon/mastodon` | `230877f6` | 458 | 1.71 s | 10 | [Report](./BM-0056__mastodon_mastodon.md) |
| `BM-0057` | `B01` | `wordpress/wordpress-develop` | `95c9c299` | 168 | 7.17 s | 101 | [Report](./BM-0057__wordpress_wordpress-develop.md) |
| `BM-0058` | `B01` | `nextcloud/server` | `bb9413c2` | 91 | 536 ms | 1 | [Report](./BM-0058__nextcloud_server.md) |
| `BM-0059` | `B01` | `phoenixframework/phoenix` | `bbbf31dd` | 0 | 17 ms | 0 | [Report](./BM-0059__phoenixframework_phoenix.md) |
| `BM-0060` | `B01` | `bitwarden/server` | `0e8ae55e` | 2,304 | 7.32 s | 14 | [Report](./BM-0060__bitwarden_server.md) |
| `BM-0061` | `B01` | `pocketbase/pocketbase` | `7f2773ec` | 116 | 2.27 s | 5 | [Report](./BM-0061__pocketbase_pocketbase.md) |
| `BM-0062` | `B01` | `gogs/gogs` | `43bf2190` | 83 | 2.09 s | 0 | [Report](./BM-0062__gogs_gogs.md) |
| `BM-0063` | `B02` | `TryGhost/Ghost` | `-` | - | - | pending | - |
| `BM-0064` | `B02` | `outline/outline` | `-` | - | - | pending | - |
| `BM-0065` | `B02` | `appwrite/appwrite` | `-` | - | - | pending | - |
| `BM-0066` | `B02` | `medusajs/medusa` | `-` | - | - | pending | - |
| `BM-0067` | `B02` | `payloadcms/payload` | `-` | - | - | pending | - |
| `BM-0068` | `B02` | `keystonejs/keystone` | `-` | - | - | pending | - |
| `BM-0069` | `B02` | `nuxt/nuxt` | `-` | - | - | pending | - |
| `BM-0070` | `B02` | `withastro/astro` | `-` | - | - | pending | - |
| `BM-0071` | `B02` | `elysiajs/elysia` | `-` | - | - | pending | - |
| `BM-0072` | `B02` | `trpc/trpc` | `-` | - | - | pending | - |
| `BM-0073` | `B02` | `casdoor/casdoor` | `-` | - | - | pending | - |
| `BM-0074` | `B02` | `dexidp/dex` | `-` | - | - | pending | - |
| `BM-0075` | `B02` | `zitadel/zitadel` | `-` | - | - | pending | - |
| `BM-0076` | `B02` | `pocket-id/pocket-id` | `-` | - | - | pending | - |
| `BM-0077` | `B02` | `paperless-ngx/paperless-ngx` | `-` | - | - | pending | - |
| `BM-0078` | `B02` | `zulip/zulip` | `-` | - | - | pending | - |
| `BM-0079` | `B02` | `netbox-community/netbox` | `-` | - | - | pending | - |
| `BM-0080` | `B02` | `getsentry/sentry` | `-` | - | - | pending | - |
| `BM-0081` | `B02` | `wagtail/wagtail` | `-` | - | - | pending | - |
| `BM-0082` | `B02` | `encode/django-rest-framework` | `-` | - | - | pending | - |
| `BM-0083` | `B02` | `spring-projects/spring-boot` | `-` | - | - | pending | - |
| `BM-0084` | `B02` | `apache/shiro` | `-` | - | - | pending | - |
| `BM-0085` | `B02` | `apache/struts` | `-` | - | - | pending | - |
| `BM-0086` | `B02` | `drupal/drupal` | `-` | - | - | pending | - |
| `BM-0087` | `B02` | `moodle/moodle` | `-` | - | - | pending | - |
| `BM-0088` | `B02` | `matomo-org/matomo` | `-` | - | - | pending | - |
| `BM-0089` | `B02` | `shopware/shopware` | `-` | - | - | pending | - |
| `BM-0090` | `B02` | `forem/forem` | `-` | - | - | pending | - |
| `BM-0091` | `B02` | `jellyfin/jellyfin` | `-` | - | - | pending | - |
| `BM-0092` | `B02` | `nopSolutions/nopCommerce` | `-` | - | - | pending | - |
| `BM-0093` | `B02` | `OrchardCMS/OrchardCore` | `-` | - | - | pending | - |
| `BM-0094` | `B02` | `dart-lang/shelf` | `-` | - | - | pending | - |
| `BM-0095` | `B02` | `adeyosemanputra/pygoat` | `-` | - | - | pending | - |
| `BM-0096` | `B02` | `snyk-labs/nodejs-goof` | `-` | - | - | pending | - |
| `BM-0097` | `B02` | `keycloak/keycloak-quickstarts` | `-` | - | - | pending | - |
| `BM-0098` | `B02` | `logto-io/logto` | `-` | - | - | pending | - |
| `BM-0099` | `B02` | `supertokens/supertokens-core` | `-` | - | - | pending | - |
| `BM-0100` | `B02` | `FusionAuth/fusionauth-java-client` | `-` | - | - | pending | - |
| `BM-0101` | `B02` | `apache/casbin` | `-` | - | - | pending | - |
| `BM-0102` | `B02` | `apache/casbin-node-casbin` | `-` | - | - | pending | - |
| `BM-0103` | `B02` | `better-auth/better-auth` | `-` | - | - | pending | - |
| `BM-0104` | `B02` | `nextauthjs/next-auth` | `-` | - | - | pending | - |
| `BM-0105` | `B02` | `lucia-auth/lucia` | `-` | - | - | pending | - |
| `BM-0106` | `B02` | `expressjs/csurf` | `-` | - | - | pending | - |
| `BM-0107` | `B02` | `helmetjs/helmet` | `-` | - | - | pending | - |
| `BM-0108` | `B02` | `koajs/koa` | `-` | - | - | pending | - |
| `BM-0109` | `B02` | `hapijs/hapi` | `-` | - | - | pending | - |
| `BM-0110` | `B02` | `feathersjs/feathers` | `-` | - | - | pending | - |
| `BM-0111` | `B02` | `meteor/meteor` | `-` | - | - | pending | - |
| `BM-0112` | `B02` | `parse-community/parse-server` | `-` | - | - | pending | - |
| `BM-0113` | `B02` | `parse-community/parse-dashboard` | `-` | - | - | pending | - |
| `BM-0114` | `B02` | `RocketChat/Rocket.Chat` | `-` | - | - | pending | - |
| `BM-0115` | `B02` | `chatwoot/chatwoot` | `-` | - | - | pending | - |
| `BM-0116` | `B02` | `redmine/redmine` | `-` | - | - | pending | - |
| `BM-0117` | `B02` | `activeadmin/activeadmin` | `-` | - | - | pending | - |
| `BM-0118` | `B02` | `sinatra/mustermann` | `-` | - | - | pending | - |
| `BM-0119` | `B02` | `rails/rails` | `-` | - | - | pending | - |
| `BM-0120` | `B02` | `pallets/werkzeug` | `-` | - | - | pending | - |
| `BM-0121` | `B02` | `tornadoweb/tornado` | `-` | - | - | pending | - |
| `BM-0122` | `B02` | `aio-libs/aiohttp` | `-` | - | - | pending | - |
| `BM-0123` | `B02` | `sanic-org/sanic` | `-` | - | - | pending | - |
| `BM-0124` | `B02` | `litestar-org/litestar` | `-` | - | - | pending | - |
| `BM-0125` | `B03` | `bottlepy/bottle` | `-` | - | - | pending | - |
| `BM-0126` | `B03` | `home-assistant/core` | `-` | - | - | pending | - |
| `BM-0127` | `B03` | `apache/airflow` | `-` | - | - | pending | - |
| `BM-0128` | `B03` | `PrefectHQ/prefect` | `-` | - | - | pending | - |
| `BM-0129` | `B03` | `gofiber/contrib` | `-` | - | - | pending | - |
| `BM-0130` | `B03` | `beego/beego` | `-` | - | - | pending | - |
| `BM-0131` | `B03` | `revel/revel` | `-` | - | - | pending | - |
| `BM-0132` | `B03` | `syncthing/syncthing` | `-` | - | - | pending | - |
| `BM-0133` | `B03` | `photoprism/photoprism` | `-` | - | - | pending | - |
| `BM-0134` | `B03` | `navidrome/navidrome` | `-` | - | - | pending | - |
| `BM-0135` | `B03` | `filebrowser/filebrowser` | `-` | - | - | pending | - |
| `BM-0136` | `B03` | `codeigniter4/CodeIgniter4` | `-` | - | - | pending | - |
| `BM-0137` | `B03` | `cakephp/cakephp` | `-` | - | - | pending | - |
| `BM-0138` | `B03` | `yiisoft/yii2` | `-` | - | - | pending | - |
| `BM-0139` | `B03` | `PrestaShop/PrestaShop` | `-` | - | - | pending | - |
| `BM-0140` | `B03` | `joomla/joomla-cms` | `-` | - | - | pending | - |
| `BM-0141` | `B03` | `juice-shop/pwning-juice-shop` | `-` | - | - | pending | - |
| `BM-0142` | `B03` | `twentyhq/twenty` | `-` | - | - | pending | - |
| `BM-0143` | `B03` | `documenso/documenso` | `-` | - | - | pending | - |
| `BM-0144` | `B03` | `formbricks/formbricks` | `-` | - | - | pending | - |
| `BM-0145` | `B03` | `dubinc/dub.link` | `-` | - | - | pending | - |
| `BM-0146` | `B03` | `umami-software/umami` | `-` | - | - | pending | - |
| `BM-0147` | `B03` | `plausible/analytics` | `-` | - | - | pending | - |
| `BM-0148` | `B03` | `requarks/wiki` | `-` | - | - | pending | - |
| `BM-0149` | `B03` | `BookStackApp/BookStack` | `-` | - | - | pending | - |
| `BM-0150` | `B03` | `flarum/framework` | `-` | - | - | pending | - |
| `BM-0151` | `B03` | `pimcore/pimcore` | `-` | - | - | pending | - |
| `BM-0152` | `B03` | `mautic/mautic` | `-` | - | - | pending | - |
| `BM-0153` | `B03` | `invoiceninja/invoiceninja` | `-` | - | - | pending | - |
| `BM-0154` | `B03` | `firefly-iii/firefly-iii` | `-` | - | - | pending | - |
| `BM-0155` | `B03` | `grokability/snipe-it` | `-` | - | - | pending | - |
| `BM-0156` | `B03` | `usememos/memos` | `-` | - | - | pending | - |
| `BM-0157` | `B03` | `plankanban/planka` | `-` | - | - | pending | - |
| `BM-0158` | `B03` | `hedgedoc/hedgedoc` | `-` | - | - | pending | - |
| `BM-0159` | `B03` | `miniflux/v2` | `-` | - | - | pending | - |
| `BM-0160` | `B03` | `gotify/server` | `-` | - | - | pending | - |
| `BM-0161` | `B03` | `binwiederhier/ntfy` | `-` | - | - | pending | - |
| `BM-0162` | `B03` | `louislam/uptime-kuma` | `-` | - | - | pending | - |
| `BM-0163` | `B03` | `portainer/portainer` | `-` | - | - | pending | - |
| `BM-0164` | `B03` | `traefik/mesh` | `-` | - | - | pending | - |
| `BM-0165` | `B03` | `oauth2-proxy/oauth2-proxy` | `-` | - | - | pending | - |
| `BM-0166` | `B03` | `pomerium/pomerium` | `-` | - | - | pending | - |
| `BM-0167` | `B03` | `kanidm/kanidm` | `-` | - | - | pending | - |
| `BM-0168` | `B03` | `poem-web/poem` | `-` | - | - | pending | - |
| `BM-0169` | `B03` | `SeaQL/sea-orm` | `-` | - | - | pending | - |
| `BM-0170` | `B03` | `diesel-rs/diesel` | `-` | - | - | pending | - |
| `BM-0171` | `B03` | `transact-rs/sqlx` | `-` | - | - | pending | - |
| `BM-0172` | `B03` | `odoo/odoo` | `-` | - | - | pending | - |
| `BM-0173` | `B03` | `frappe/frappe` | `-` | - | - | pending | - |
| `BM-0174` | `B03` | `inventree/InvenTree` | `-` | - | - | pending | - |
| `BM-0175` | `B03` | `django-cms/django-cms` | `-` | - | - | pending | - |
| `BM-0176` | `B03` | `indico/indico` | `-` | - | - | pending | - |
| `BM-0177` | `B03` | `apache/superset` | `-` | - | - | pending | - |
| `BM-0178` | `B03` | `metabase/metabase` | `-` | - | - | pending | - |
| `BM-0179` | `B03` | `getredash/redash` | `-` | - | - | pending | - |
| `BM-0180` | `B03` | `penpot/penpot` | `-` | - | - | pending | - |
| `BM-0181` | `B03` | `jhipster/generator-jhipster` | `-` | - | - | pending | - |
| `BM-0182` | `B03` | `dropwizard/dropwizard` | `-` | - | - | pending | - |
| `BM-0183` | `B03` | `eclipse-vertx/vert.x` | `-` | - | - | pending | - |
| `BM-0184` | `B03` | `micronaut-projects/micronaut-core` | `-` | - | - | pending | - |
| `BM-0185` | `B03` | `ServiceStack/ServiceStack` | `-` | - | - | pending | - |
| `BM-0186` | `B03` | `OWASP/SecurityShepherd` | `-` | - | - | pending | - |
