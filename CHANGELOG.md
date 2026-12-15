## Red Hat Quay Release Notes

[Red Hat Customer Portal](https://access.redhat.com/documentation/en-us/red_hat_quay/3.18/html/red_hat_quay_release_notes/index)


<a name="v3.18.5"></a>
## [v3.18.5] - 2026-12-15
### NO-ISSUE: Fix(Cve)
- [a70105ad0](https://github.com/quay/quay/commit/a70105ad0c9775148857107c009ef2f391d8efe1): CVE-2026-102278 - sync brace-expansion with master ([#8230](https://github.com/quay/quay/issues/8230))
### [Redhat-3.18] NO-ISSUE: Chore(Build)
- [2690d16f8](https://github.com/quay/quay/commit/2690d16f8b3819052183d46a88cfd4e9d2e1d98f): remove unused RPM lockfile ([#8286](https://github.com/quay/quay/issues/8286))
### [Redhat-3.18] NO-ISSUE: Chore(Release)
- [29826a80c](https://github.com/quay/quay/commit/29826a80c1501136ddb45b471695ccd4ef836c79): remove stray CHANGELOG.mdn ([#8256](https://github.com/quay/quay/issues/8256))
### [Redhat-3.18] NO-ISSUE: Fix(Build)
- [dded73fec](https://github.com/quay/quay/commit/dded73fec5e4a5857a560f11e4fe1a0e75460d23): set QUAY_VERSION from ART BUILD_VERSION ([#8261](https://github.com/quay/quay/issues/8261))
### [Redhat-3.18] NO-ISSUE: Fix(Ci)
- [cf4d3bc93](https://github.com/quay/quay/commit/cf4d3bc93a738100252d75c04e476df5bc4a95f3): skip preinstalled tools in playwright runner build ([#8344](https://github.com/quay/quay/issues/8344))
### [Redhat-3.18] NO-ISSUE: Test(E2e)
- [028f7fa9b](https://github.com/quay/quay/commit/028f7fa9b7311db9095d25a9bc2eeec2036699c7): add per-test traceparent to every new context ([#8331](https://github.com/quay/quay/issues/8331))
### [Redhat-3.18] NO-ISSUE: Test(Playwright)
- [dc004748c](https://github.com/quay/quay/commit/dc004748c7b0817b9a730d1e5d1d20a31881f515): accept OCI media types in failing V2 manifest tests ([#8353](https://github.com/quay/quay/issues/8353))
- [a2deb1cf0](https://github.com/quay/quay/commit/a2deb1cf02049fb5f802e15b6c077b382f8c5ba9): refresh readonlyPage session like superuserPage ([#8309](https://github.com/quay/quay/issues/8309))
### [Redhat-3.18] PROJQUAY-14480: Deps
- [9f9b04ea7](https://github.com/quay/quay/commit/9f9b04ea7538ee0384deb361513b60fe3bb67834): update registry.access.redhat.com/ubi9/go-toolset to v9.8-1794208260 and golang.org/x/net to v0.60.0 ([#8295](https://github.com/quay/quay/issues/8295))
### [Redhat-3.18] PROJQUAY-14506: Chore(Changelog)
- [6a1924c5d](https://github.com/quay/quay/commit/6a1924c5dfe0ab44765bdcae418557fcb8e1bf1e): prepare v3.18.4 release notes ([#8244](https://github.com/quay/quay/issues/8244))
### [Redhat-3.18] PROJQUAY-14539: Fix(Cve)
- [f7ad47450](https://github.com/quay/quay/commit/f7ad474507aa95987c5775c069aa338c39ce93cc): CVE-2026-119025 - bump open to 11.0.0 ([#8215](https://github.com/quay/quay/issues/8215))
### [Redhat-3.18] PROJQUAY-14631: Fix(Cve)
- [380444ffc](https://github.com/quay/quay/commit/380444ffc76b5891084648487a053e91455c883b): bump python deps ([#8368](https://github.com/quay/quay/issues/8368))
### [Redhat-3.18] PROJQUAY-14645: Fix(Cve)
- [469e995b9](https://github.com/quay/quay/commit/469e995b90341e0c2a53318a2d4f0fd0b999cf51): bump JS dependencies for multiple CVEs ([#8354](https://github.com/quay/quay/issues/8354))
### [Redhat-3.18] PROJQUAY-14758: Fix(Proxy_cache)
- [252559ed4](https://github.com/quay/quay/commit/252559ed4f30827b49cc548a40a9a504f6fcec1a): Resolve racing conditions during creation of repositories and tags ([#8240](https://github.com/quay/quay/issues/8240))
### [Redhat-3.18] PROJQUAY-14782: Fix(Gc)
- [b24350185](https://github.com/quay/quay/commit/b24350185479f8c845b3632a7aa4e4767929d304): prevent namespace GC from creating zombie namespaces ([#8290](https://github.com/quay/quay/issues/8290))
### [Redhat-3.18] PROJQUAY-14783: Fix(Build)
- [253644f40](https://github.com/quay/quay/commit/253644f4058a6fe537858c2d10498ae7cac05580): ship tools/ in the image ([#8291](https://github.com/quay/quay/issues/8291))
### [Redhat-3.18] PROJQUAY-14789: Fix(Gc)
- [47384f4e2](https://github.com/quay/quay/commit/47384f4e293b0bbfad809495b22be5e4a6955e39): Remove caching jobs from the queue table if repo gets deleted ([#8293](https://github.com/quay/quay/issues/8293))
### [Redhat-3.18] PROJQUAY-14848: Fix(Api)
- [331084a72](https://github.com/quay/quay/commit/331084a72c678611a7df77a3d1e6b4ae1402b104): allow only one Reject quota limit on create and update ([#8306](https://github.com/quay/quay/issues/8306))
### [Redhat-3.18] PROJQUAY-14854: Fix(Ui)
- [41eebef31](https://github.com/quay/quay/commit/41eebef31a54af2e3eb24e84495113e4aad2ae8a): keep labels modal read-only until labels load ([#8314](https://github.com/quay/quay/issues/8314))
### [Redhat-3.18] PROJQUAY-14860: Fix(Buildman)
- [b4518abdd](https://github.com/quay/quay/commit/b4518abdd2da061baebde89c3ceba2e8962b95a1): keep work checker running when a build fails to schedule ([#8327](https://github.com/quay/quay/issues/8327))
### [Redhat-3.18] PROJQUAY-14905: Fix(Cve)
- [ee4e002cb](https://github.com/quay/quay/commit/ee4e002cb94d0c35626e438987b7031d236d983c): bump pypdf to 7.1.1 ([#8394](https://github.com/quay/quay/issues/8394))
### [Redhat-3.18] PROJQUAY-14997: Fix(Ui)
- [6586477be](https://github.com/quay/quay/commit/6586477be3a39fbd424f07902726cb57367ce3e9): load tag history on demand and search server-side ([#8369](https://github.com/quay/quay/issues/8369))
### [Redhat-3.18] PROJQUAY-15043: Fix
- [69397e338](https://github.com/quay/quay/commit/69397e3383cd81e555458fbd0fb4ff25c00dde7a): invalidate v2 cache on manifest deletion ([#6765](https://github.com/quay/quay/issues/6765)) ([#8388](https://github.com/quay/quay/issues/8388))
### [Redhat-3.18] PROJQUAY-15052: Fix(Registry)
- [f10685c31](https://github.com/quay/quay/commit/f10685c3196e595df2b42d66252c4fb1bc808491): validate OCI manifests before writing them to the database ([#8400](https://github.com/quay/quay/issues/8400))
### [Redhat-3.18] QUAYIO-1826: Feat(Gc)
- [fcd6238cc](https://github.com/quay/quay/commit/fcd6238cc42611b4588a3146a1835681fa790d21): add configurable grace period for namespace deletion ([#8288](https://github.com/quay/quay/issues/8288))

<a name="v3.18.4"></a>
## [v3.18.4] - 2026-11-23
### [Redhat-3.18] NO-ISSUE: Chore(Ci)
- [004035f1c](https://github.com/quay/quay/commit/004035f1c10731e433d1786bdf0b5f7dc99f54a9): validate rpm lockfile with hermeto fetch and offline install ([#8178](https://github.com/quay/quay/issues/8178))
- [11ce3f4f6](https://github.com/quay/quay/commit/11ce3f4f6afae13198757047f9c5c4bd24749b6a): remove fullsend integration ([#8129](https://github.com/quay/quay/issues/8129)) ([#8146](https://github.com/quay/quay/issues/8146))
### [Redhat-3.18] NO-ISSUE: Feat(Tracing)
- [b3af8ea71](https://github.com/quay/quay/commit/b3af8ea71a329d0e9af8186583cb2b0ab08b6049): span GlobalLock acquire ([#8143](https://github.com/quay/quay/issues/8143))
### [Redhat-3.18] NO-ISSUE: Fix(CI)
- [91461e853](https://github.com/quay/quay/commit/91461e8539dc86bc23f896cf441e752f10563ad8): Make sure CI doesn't fail if only tracebacks are logged ([#8158](https://github.com/quay/quay/issues/8158))
### [Redhat-3.18] NO-ISSUE: Fix(Ci)
- [235d928c1](https://github.com/quay/quay/commit/235d928c12da9ebf7c6031a8de9a41a46c2d818d): pin oc-mirror download to stable-4.22 ([#8094](https://github.com/quay/quay/issues/8094))
### [Redhat-3.18] NO-ISSUE: Test(Playwright)
- [d70ca6726](https://github.com/quay/quay/commit/d70ca67265315882c8814dac625b2c0fd18543ac): scope token revoke assertion to table row ([#8152](https://github.com/quay/quay/issues/8152))
- [c9e89f285](https://github.com/quay/quay/commit/c9e89f285212d02c55ae29d0148f5bba65878ba2): use auth-aware users in notification badge spec ([#8019](https://github.com/quay/quay/issues/8019))
### [Redhat-3.18] NO-ISSUE: Test(Registry)
- [586e44f53](https://github.com/quay/quay/commit/586e44f53e0f497537c4228289d745b47f5618f9): import registry app in endpoint security tests ([#8074](https://github.com/quay/quay/issues/8074))
### [Redhat-3.18] PROJQUAY-14029: Fix(Cve): CVE-2026-114616
- [50f19a18d](https://github.com/quay/quay/commit/50f19a18db8e42ed5a6f0d82af96d3f23294d65e): Bump Authlib to 1.9.1 ([#7971](https://github.com/quay/quay/issues/7971))
### [Redhat-3.18] PROJQUAY-14236: Chore(Deps)
- [f6ad7f091](https://github.com/quay/quay/commit/f6ad7f09149d888037138df758c77cdb25e9832f): update Python dependency pins ([#8002](https://github.com/quay/quay/issues/8002))
### [Redhat-3.18] PROJQUAY-14236: Fix(Deps)
- [30fbd196e](https://github.com/quay/quay/commit/30fbd196e9c54300b2da5c86cc8d99a4def0dd74): remove unintended setuptools build requirements ([#8055](https://github.com/quay/quay/issues/8055))
### [Redhat-3.18] PROJQUAY-14309: Fix(Cve)
- [82469b562](https://github.com/quay/quay/commit/82469b56254a92dc1431731898f1a5b3770981c0): bump azure-core to 1.38.0 ([#8089](https://github.com/quay/quay/issues/8089))
### [Redhat-3.18] PROJQUAY-14411: Fix(Web)
- [022d58216](https://github.com/quay/quay/commit/022d58216616fedddf2a7f5242b6fd843d93b890): bump react-query to 4.42 to fix stuck messages spinner ([#8064](https://github.com/quay/quay/issues/8064))
### [Redhat-3.18] PROJQUAY-14415: Fix(Storage)
- [b5880edc2](https://github.com/quay/quay/commit/b5880edc249d0ac02cfe3af99d81f17739bef01f): disable default boto checksums for GCS ([#8076](https://github.com/quay/quay/issues/8076))
### [Redhat-3.18] PROJQUAY-14536: Fix
- [8050352c8](https://github.com/quay/quay/commit/8050352c8100bab2fb798c2d3f2121ab8c177398): Allow the use of proxy servers during streaming of blobs ([#8161](https://github.com/quay/quay/issues/8161))
### [Redhat-3.18] PROJQUAY-14582: Fix(Quota)
- [5eebf9bc6](https://github.com/quay/quay/commit/5eebf9bc662aa382d19db666fe886a9a0bde8a49): return no quota report for a missing namespace ([#8188](https://github.com/quay/quay/issues/8188))

<a name="v3.18.3"></a>
## [v3.18.3] - 2026-11-06
### NO-ISSUE: Fix(Keyserver)
- [04614dd4e](https://github.com/quay/quay/commit/04614dd4e4ebb649a7eda0e44c0e00302ee22cd9): add validation to service key lifecycle operations
### PROJQUAY-12965: Fix(Cve)
- [1ef91d5cc](https://github.com/quay/quay/commit/1ef91d5cc3c385f7e4e02042f4d79fbffb15b4cd): CVE-2026-84292 - bump fast-uri ([#7104](https://github.com/quay/quay/issues/7104))
### [Redhat-3.18] NO-ISSUE: Docs(Changelog)
- [645067e27](https://github.com/quay/quay/commit/645067e27ea9638873ee44a0e340299b5d27ab7c): add v3.18.2 and v3.18.3 release notes ([#7933](https://github.com/quay/quay/issues/7933))
### [Redhat-3.18] NO-ISSUE: Fix(CI)
- [7dc5bbf47](https://github.com/quay/quay/commit/7dc5bbf47a818c3196285b97d86c6fec591889c5): seed confirmed robot team membership for upgrade tests ([#7786](https://github.com/quay/quay/issues/7786))
### [Redhat-3.18] NO-ISSUE: Fix(Nginx)
- [0a11e17ca](https://github.com/quay/quay/commit/0a11e17cab48297f0907e3053cdce8829c3fba1c): honour FEATURE_LISTEN_IP_VERSION on 8080 redirect listener ([#7746](https://github.com/quay/quay/issues/7746)) ([#7848](https://github.com/quay/quay/issues/7848))
### [Redhat-3.18] NO-ISSUE: Fix(Web-Ui)
- [9667f61b2](https://github.com/quay/quay/commit/9667f61b2535440ca5429c5e469f42ece901e0a7): update valueRef synchronously in onChange to prevent stale-ref on blur ([#7862](https://github.com/quay/quay/issues/7862))
### [Redhat-3.18] NO-ISSUE: Test(Playwright)
- [4db46c1db](https://github.com/quay/quay/commit/4db46c1db18e1fef03adf971c2dda86c8dccf709): run Playwright under LDAP auth and add an LDAP smoke set to CI ([#7735](https://github.com/quay/quay/issues/7735)) ([#7853](https://github.com/quay/quay/issues/7853))
- [ae81a9294](https://github.com/quay/quay/commit/ae81a9294655a3e56769faed82319074867b6504): use exact superuser repository locator ([#7854](https://github.com/quay/quay/issues/7854))
### [Redhat-3.18] NO-ISSUE: Test(Web)
- [9833ed5b5](https://github.com/quay/quay/commit/9833ed5b5ef691bc5fc255f16c6f3e464eb54869): fix tag pull popover locator and security scan hook timeout ([#7917](https://github.com/quay/quay/issues/7917))
### [Redhat-3.18] PROJQUAY-13352: Fix(Cve)
- [114728a7e](https://github.com/quay/quay/commit/114728a7e0d2ae177b31cb287e71b34898052a9c): bump source-map-js for CVE-2026-93749 ([#7804](https://github.com/quay/quay/issues/7804))
### [Redhat-3.18] PROJQUAY-13381: Fix(Ui)
- [732338d3c](https://github.com/quay/quay/commit/732338d3ca7223c65b530b97bfbd6a3c2a8ea87b): show 5+ on the notification badge when more exist ([#7419](https://github.com/quay/quay/issues/7419))
### [Redhat-3.18] PROJQUAY-13743: Fix(Cve): CVE-2026-110642
- [ac061c5d8](https://github.com/quay/quay/commit/ac061c5d8229f397b46edfdb89bd8255ee4a3771): Bump xhtml2pdf to 0.2.19 ([#7948](https://github.com/quay/quay/issues/7948))
### [Redhat-3.18] PROJQUAY-13833: Fix(Cve)
- [9f4a862cf](https://github.com/quay/quay/commit/9f4a862cfa463e0055926ce991314f4d57d04bec): CVE-2026-112390 - bump pillow ([#7896](https://github.com/quay/quay/issues/7896))
### [Redhat-3.18] PROJQUAY-13931: Fix(Ci)
- [5428144f3](https://github.com/quay/quay/commit/5428144f3add4c8697fb4a7d3d3f1c29f9e17a7d): route e2e traffic through proxy env vars ([#7765](https://github.com/quay/quay/issues/7765))
### [Redhat-3.18] PROJQUAY-14010: Fix(Cve): CVE-2026-114613
- [67f526452](https://github.com/quay/quay/commit/67f526452b9123c2bb0ea36db3b3841eeaa34d19): Bump msgpack to 1.2.3 ([#7957](https://github.com/quay/quay/issues/7957))
### [Redhat-3.18] PROJQUAY-14087: Fix(Web)
- [2b9971ce9](https://github.com/quay/quay/commit/2b9971ce90835a3979139c255c9d69a5d4896a75): resolve playwright TEST_USERS per auth mode ([#7881](https://github.com/quay/quay/issues/7881))
### [Redhat-3.18] PROJQUAY-14103: Fix(Deps)
- [bdb177945](https://github.com/quay/quay/commit/bdb177945054fee2562c4e4ff1508c9ae3267591): bump oauthlib to v4.0.0 ([#7911](https://github.com/quay/quay/issues/7911))
### [Redhat-3.18] PROJQUAY-14106: Fix(Notifications)
- [dd6111798](https://github.com/quay/quay/commit/dd6111798bcc27a95a25c5afec773eea3c1ee432): apply filters to notification table ([#7900](https://github.com/quay/quay/issues/7900))
### [Redhat-3.18] PROJQUAY-14183: Fix(Cve): CVE-2026-119194
- [e88fdd0b9](https://github.com/quay/quay/commit/e88fdd0b94651378ff2feaf69251898e6826eeb9): Bump pyasn1 to 0.6.5 ([#7981](https://github.com/quay/quay/issues/7981))
### [Redhat-3.18] PROJQUAY-14322: Test(Playwright)
- [69578f6a6](https://github.com/quay/quay/commit/69578f6a62a32f8f4bcc47a0ed55beb80362a84a): add Red Hat Quay branding e2e tests ([#7965](https://github.com/quay/quay/issues/7965))
### [Redhat-3.18] PROJQUAY-14327: Fix(Buildtrigger)
- [36779ec5d](https://github.com/quay/quay/commit/36779ec5dd206feb9755fd56880192275bb2f978): generate RSA 4096 SSH deploy keys ([#7990](https://github.com/quay/quay/issues/7990))
### Pull Requests
- Merge pull request [#44](https://github.com/quay/quay/issues/44) from Marcusk19/rosella-redhat-3.18
- Merge pull request [#26](https://github.com/quay/quay/issues/26) from bcaton85/redhat-3.18-CVE-2026-110697


<a name="v3.18.2"></a>
## [v3.18.2] - 2026-10-16
### [Redhat-3.18] NO-ISSUE: Fix
- [e706154f8](https://github.com/quay/quay/commit/e706154f8644098c58ad96a77311abe4d1aa8545): redact credentials from global read-only superuser responses ([#7544](https://github.com/quay/quay/issues/7544))
- [7db2e9b50](https://github.com/quay/quay/commit/7db2e9b509562659e27b63850b6c300f9028a351): fix DOM XSS in OAuth local callback JSON response ([#7536](https://github.com/quay/quay/issues/7536))
### [Redhat-3.18] NO-ISSUE: Fix(Config-Tool)
- [d7729b246](https://github.com/quay/quay/commit/d7729b24638c468046dab99f192c4b14f30c2c43): bump testify require to v1.11.1 to match go.sum ([#7535](https://github.com/quay/quay/issues/7535))
### [Redhat-3.18] NO-ISSUE: Fix(Playwright)
- [bc13b4a83](https://github.com/quay/quay/commit/bc13b4a8306f7e6ca0fb3114a266a24da61a179c): use exact repo locators in readonly-repos spec ([#7698](https://github.com/quay/quay/issues/7698))
- [656814267](https://github.com/quay/quay/commit/656814267622ea1acc6b3f3a071d2206928b5cba): exact-match warning global message on signin page ([#7637](https://github.com/quay/quay/issues/7637))
### [Redhat-3.18] NO-ISSUE: Test(Playwright)
- [20628fcc3](https://github.com/quay/quay/commit/20628fcc3e0c2cbb8cb16c9c03bba8aeb237a09c): read Keycloak host from KEYCLOAK_HOST for OIDC specs ([#7720](https://github.com/quay/quay/issues/7720))
### [Redhat-3.18] NO-ISSUE: Test(Web)
- [ba4ef919f](https://github.com/quay/quay/commit/ba4ef919f228db442f74b8d7162ebc6113a82c10): match tag expiration time option exactly ([#7724](https://github.com/quay/quay/issues/7724))
### [Redhat-3.18] PROJQUAY-13380: Fix
- [5c17a144b](https://github.com/quay/quay/commit/5c17a144bf70d7ad262c18035232166890110951): Properly parse region_name on RadosGWStorage validation ([#7414](https://github.com/quay/quay/issues/7414))
### [Redhat-3.18] PROJQUAY-13438: Fix(Deps)
- [ec1e5200e](https://github.com/quay/quay/commit/ec1e5200e90c96bcd2f043ddfb465be94238a74f): bump pypdf, urllib3 and other CVE pins ([#7611](https://github.com/quay/quay/issues/7611))
### [Redhat-3.18] PROJQUAY-13455: Fix(Cve)
- [a904af75b](https://github.com/quay/quay/commit/a904af75bfb4f08d828e22b3e79a2ba8eb3df869): CVE-2026-101918 - PyJWT ([#7568](https://github.com/quay/quay/issues/7568))
### [Redhat-3.18] PROJQUAY-13517: Fix
- [a0b05cf84](https://github.com/quay/quay/commit/a0b05cf842277bc3b6a5bf3dee14993f8a913e0d): Stream non-cached blobs from upstream directly to clients without downloading them first ([#7537](https://github.com/quay/quay/issues/7537))
### [Redhat-3.18] PROJQUAY-13529: Fix(Redis)
- [c3b1c6e59](https://github.com/quay/quay/commit/c3b1c6e5983d80a533a7719a3f02aa1201625987): Return a fail push only if gcworkers hold the lock ([#7582](https://github.com/quay/quay/issues/7582))
### [Redhat-3.18] PROJQUAY-13532: Fix(Nginx)
- [3a2554216](https://github.com/quay/quay/commit/3a25542164eb6db546909346e8ce809adaee3c8d): disable gzip on storage proxy blob responses ([#7621](https://github.com/quay/quay/issues/7621))
### [Redhat-3.18] PROJQUAY-13534: Fix(Deps)
- [66fc606ca](https://github.com/quay/quay/commit/66fc606ca4bb5a23d65d36e79d6ef41bc7a5103e): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7626](https://github.com/quay/quay/issues/7626))
### [Redhat-3.18] PROJQUAY-13566: Fix(Deps)
- [9d98751fb](https://github.com/quay/quay/commit/9d98751fba968512c781ff48e81aa08bb205a6e7): bump click to 8.3.3 ([#7652](https://github.com/quay/quay/issues/7652))

<a name="v3.18.1"></a>
## [v3.18.1] - 2026-10-05
### CODEOWNERS
- [85cd21257](https://github.com/quay/quay/commit/85cd21257bd204eec941f6a744c9d00d7d97d381): add eus-support team for dependency and Dockerfile files ([#6995](https://github.com/quay/quay/issues/6995))
### Containerfile.Art
- [dcaba9e0b](https://github.com/quay/quay/commit/dcaba9e0b8f5c6ed8fd781f5411ee1b492f1f203): strip pyroscope-io before pip install ([#7324](https://github.com/quay/quay/issues/7324))
### Fix
- [7b70d1a2f](https://github.com/quay/quay/commit/7b70d1a2f79742bcf122a6261f769f407c193582): remove pip-build-constraints.txt to prevent hermeto global constraint injection ([#7249](https://github.com/quay/quay/issues/7249))
- [0e1403477](https://github.com/quay/quay/commit/0e1403477daddc1d60222dff0094ff4849f2ee19): add setuptools build constraint for source builds ([#7227](https://github.com/quay/quay/issues/7227))
- [4cf34d1e9](https://github.com/quay/quay/commit/4cf34d1e961cc9c499e3a65074f97f29a328244d): add pushgateway submodule for redhat-3.18 ([#7203](https://github.com/quay/quay/issues/7203))
### NO-ISSUE: Build(Hermetic)
- [21cbe3397](https://github.com/quay/quay/commit/21cbe33977dd89ce0efc0dc6c507a968b45495be): Update rpm.lock and artifacts.lock ([#7346](https://github.com/quay/quay/issues/7346))
### NO-ISSUE: Chore(Ci)
- [0b7742d3d](https://github.com/quay/quay/commit/0b7742d3dde64c2e7316bce4a5d1ba70a01084bf): pre-commit autoupdate ([#6905](https://github.com/quay/quay/issues/6905)) ([#7509](https://github.com/quay/quay/issues/7509))
### NO-ISSUE: Fix
- [7f88a17f6](https://github.com/quay/quay/commit/7f88a17f621efb57bb3d8d97797c81374ee304dc): add FEATURE_ENABLE_STALE_MPU_CLEANUP to knownUnmapped in TestSchemaFieldCoverage (redhat-3.18) ([#7207](https://github.com/quay/quay/issues/7207))
### NO-ISSUE: Fix(Cve)
- [1b06c3f0b](https://github.com/quay/quay/commit/1b06c3f0b784ba5f67426c055a0b052e0d90a4e2): CVE-2026-69152 - brace-expansion ([#7023](https://github.com/quay/quay/issues/7023))
### PROJQUAY-10587: Fix(Mirroring)
- [557893172](https://github.com/quay/quay/commit/557893172bed89647e0127703ae1204c9d0d555c): prevent SSRF in repository sources ([#6722](https://github.com/quay/quay/issues/6722))
### PROJQUAY-12753: Fix(Deps)
- [4da761cb4](https://github.com/quay/quay/commit/4da761cb403f1b647dfaceb4fae10b238f6b9d3a): update fast-uri to >=3.1.4 for CVE-2026-16221 ([#6982](https://github.com/quay/quay/issues/6982))
### PROJQUAY-12881: Fix(Cve)
- [30e6ece96](https://github.com/quay/quay/commit/30e6ece960f197810c7895fc929fea822f86223a): bump lxml to 6.1.3 for CVE-2026-49825 ([#7220](https://github.com/quay/quay/issues/7220))
### PROJQUAY-12922: Fix(Cve): CVE-2026-84375 Quay/Quay-Rhel9: Js-Yaml
- [212588532](https://github.com/quay/quay/commit/21258853243ab523ec375041d812ab5b5492ba83): Denial of Service vulnerability in YAML parsing [quay-3.18] ([#7069](https://github.com/quay/quay/issues/7069))
### [Redhat-3.18] NO-ISSUE: Chore(Ci)
- [ad481c025](https://github.com/quay/quay/commit/ad481c025f72c2c1f03a3f5d8b1749de3d6c401e): pin migrate runner version ([#6887](https://github.com/quay/quay/issues/6887))
### [Redhat-3.18] NO-ISSUE: Chore(Codeowners)
- [16069faf4](https://github.com/quay/quay/commit/16069faf4ca0b3e3e809c7b01332d9021f5195e3): let downstream and service approve dependency files ([#7397](https://github.com/quay/quay/issues/7397))
### [Redhat-3.18] NO-ISSUE: Ci
- [69fc05443](https://github.com/quay/quay/commit/69fc054435951ed8248d8365e6395cc4e19d07c6): Fix CI-nightly jobs ([#7512](https://github.com/quay/quay/issues/7512))
### [Redhat-3.18] NO-ISSUE: Ci(Sentinel)
- [da1228a9a](https://github.com/quay/quay/commit/da1228a9a5f91fb2b89d71a82c08a128bf1af07d): batch-backport sentinel path filters ([#7234](https://github.com/quay/quay/issues/7234))
### [Redhat-3.18] NO-ISSUE: Feat(CI)
- [126c87cb7](https://github.com/quay/quay/commit/126c87cb72b56523345339568a041c0388428c71): Playwright update seed and verify tests. ([#7480](https://github.com/quay/quay/issues/7480))
### [Redhat-3.18] NO-ISSUE: Feat(Playwright)
- [4bc210b9d](https://github.com/quay/quay/commit/4bc210b9d788af32ffd22a5ff57f3ca7657fef8a): attach server spans to failed tests and trace API requests ([#7337](https://github.com/quay/quay/issues/7337))
### [Redhat-3.18] NO-ISSUE: Fix
- [f23ee99b4](https://github.com/quay/quay/commit/f23ee99b427505f72581a203be3f21d7139ccf8d): Pin black version to be the same as in precommit hook ([#7513](https://github.com/quay/quay/issues/7513))
### [Redhat-3.18] NO-ISSUE: Fix(Build)
- [9eefce754](https://github.com/quay/quay/commit/9eefce7540c23b26a1914746c3c8ddf6f113d8b7): drop pyroscope-io for s390x community builds ([#6729](https://github.com/quay/quay/issues/6729))
### [Redhat-3.18] NO-ISSUE: Fix(CI)
- [6e92fcff4](https://github.com/quay/quay/commit/6e92fcff41763697e7683775c2631a78e9648f63): verify confirmed robot team membership after upgrade ([#7496](https://github.com/quay/quay/issues/7496))
### [Redhat-3.18] NO-ISSUE: Fix(Ci)
- [4c777730a](https://github.com/quay/quay/commit/4c777730ac17bb76c78b69ae84e364f34035a792): skip the web suite for repo-metadata-only changes ([#7410](https://github.com/quay/quay/issues/7410))
- [9bfbe5480](https://github.com/quay/quay/commit/9bfbe5480e1ebc8417c3fddae1e8a1e92a72aa0e): skip the web suite for CI-irrelevant workflow edit. ([#7320](https://github.com/quay/quay/issues/7320))
- [98d8e3b81](https://github.com/quay/quay/commit/98d8e3b8138bd3c1997df069e5ae7c318f8c76e9): Enable additional playwright tests. ([#7095](https://github.com/quay/quay/issues/7095))
- [dc52e87e9](https://github.com/quay/quay/commit/dc52e87e956a569cba717edfa0fa73f5945db6aa): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6706](https://github.com/quay/quay/issues/6706))
### [Redhat-3.18] NO-ISSUE: Fix(Config-Tool)
- [e34fb2a3e](https://github.com/quay/quay/commit/e34fb2a3e654e2cabdb17fe5403ccc02d965b574): bump x/crypto to v0.52.0 and pgx/v5 to v5.9.2 for CVEs ([#7447](https://github.com/quay/quay/issues/7447))
### [Redhat-3.18] NO-ISSUE: Fix(Cve)
- [05f5a7073](https://github.com/quay/quay/commit/05f5a7073aee168a16feacb80d5702169e5d7597): bump compression to 1.8.2 ([#7297](https://github.com/quay/quay/issues/7297))
- [0268c2542](https://github.com/quay/quay/commit/0268c25424f3e3898bd40960879b7bb594b4fec1): CVE-2026-59879 - Bump immutable to 5.1.9 ([#7112](https://github.com/quay/quay/issues/7112))
- [7a3325f58](https://github.com/quay/quay/commit/7a3325f58d89111f87e7408d33c6f31bb0d9dfec): CVE-2026-73089 - bump browserslist ([#6969](https://github.com/quay/quay/issues/6969))
- [9424db944](https://github.com/quay/quay/commit/9424db944886df2ca6e11deb0e8e87fa30fb201f): CVE-2026-45623 - postcss ([#6857](https://github.com/quay/quay/issues/6857))
### [Redhat-3.18] NO-ISSUE: Fix(Cve): CVE-2026-82417
- [92645e87a](https://github.com/quay/quay/commit/92645e87a7a0001bb286145ae5ccd7538ca9cc76): Bump qs to 6.16.0 ([#7177](https://github.com/quay/quay/issues/7177))
### [Redhat-3.18] NO-ISSUE: Fix(Playwright)
- [fb718c6f5](https://github.com/quay/quay/commit/fb718c6f5a63e2198c4062925da25ca30ab61419): raise expanded-view beforeAll timeout and log retry errors ([#7383](https://github.com/quay/quay/issues/7383))
- [09eaf2e0d](https://github.com/quay/quay/commit/09eaf2e0d0c72b5ffc6df127d08c8adfac36da59): pin CI image Chromium to lockfile version ([#7364](https://github.com/quay/quay/issues/7364))
- [c184fd59f](https://github.com/quay/quay/commit/c184fd59f97e2421a3c91599f1d72d7100cc12e0): filter by name in superuser user-management assertions ([#7306](https://github.com/quay/quay/issues/7306))
- [870bb9725](https://github.com/quay/quay/commit/870bb972544784a78a48617e8cbfdcbad0e2a7ea): clear leaked theme preference in the auto-theme test ([#7259](https://github.com/quay/quay/issues/7259))
- [68bc655c5](https://github.com/quay/quay/commit/68bc655c53215a67dee10a35e2ce4f74c620092a): give each readonly-superuser describe its own org name ([#7253](https://github.com/quay/quay/issues/7253))
### [Redhat-3.18] NO-ISSUE: Optimize
- [1955cd78a](https://github.com/quay/quay/commit/1955cd78ad3fee318af4fdd99c16f16461cd8893): Read all repo permissions in bulk rather than one at a time ([#7334](https://github.com/quay/quay/issues/7334))
### [Redhat-3.18] NO-ISSUE: Test(Playwright)
- [999b843eb](https://github.com/quay/quay/commit/999b843eb4f4291cd658dcbd01a8da9972b9159d): retry all mail requests ([#7358](https://github.com/quay/quay/issues/7358))
### [Redhat-3.18] NO-ISSUE: Test(Playwright): Tag Mail-Dependent Specs With @Feature
- [61489bb98](https://github.com/quay/quay/commit/61489bb9882086e75f7f014a6664ae3942924231): MAILING ([#7442](https://github.com/quay/quay/issues/7442))
### [Redhat-3.18] PROJQUAY-11682: Fix(Autoprune)
- [06b8f3d09](https://github.com/quay/quay/commit/06b8f3d092b59be75faff5e0df3548cf5198ca48): re-land Cosign tag exclusion with race-safe cascade ([#6865](https://github.com/quay/quay/issues/6865))
### [Redhat-3.18] PROJQUAY-12368: Fix(Quota)
- [d80ae1dd3](https://github.com/quay/quay/commit/d80ae1dd33846858fa3a261387b902c5655d9ab9): cancel rejected blob uploads ([#7279](https://github.com/quay/quay/issues/7279))
### [Redhat-3.18] PROJQUAY-12371: Chore(Deps)
- [40542b53c](https://github.com/quay/quay/commit/40542b53ca2ceb61740e95a5656240af5a0fd7ef): Bump pillow to 12.3.0 ([#6617](https://github.com/quay/quay/issues/6617))
### [Redhat-3.18] PROJQUAY-12386: Fix(Ui)
- [4bef0c173](https://github.com/quay/quay/commit/4bef0c173ceeaf6450df8f4a6c5c05f95e7a547b): match domainRoute keywords as path segments ([#6630](https://github.com/quay/quay/issues/6630))
### [Redhat-3.18] PROJQUAY-12411: Fix(Mirroring)
- [952979382](https://github.com/quay/quay/commit/952979382029ade24d9c4ee2a8978e30b9020455): use separate authfiles for same-registry mirror ([#6667](https://github.com/quay/quay/issues/6667))
### [Redhat-3.18] PROJQUAY-12480: Fix(Cve)
- [b387b4bfd](https://github.com/quay/quay/commit/b387b4bfd9eda8f227083fad16ec375d619a2a54): CVE-2026-44705 - tmp ([#6830](https://github.com/quay/quay/issues/6830))
### [Redhat-3.18] PROJQUAY-12551: Fix(Autoprune)
- [d57e9b110](https://github.com/quay/quay/commit/d57e9b110600635e99525ccce0dd46ecdf436a18): Autopruner matching on .sig tags instead of filtering them ([#6756](https://github.com/quay/quay/issues/6756))
### [Redhat-3.18] PROJQUAY-12555: Fix(Api)
- [161460e2a](https://github.com/quay/quay/commit/161460e2aa1bb6731c8204125cc4b234ab892afb): hide robot account tokens from global readonly superusers ([#6762](https://github.com/quay/quay/issues/6762))
### [Redhat-3.18] PROJQUAY-12592: Fix(Cve)
- [4af8f28cd](https://github.com/quay/quay/commit/4af8f28cd36e66298a23cd4de40f2b2bdd83e67f): CVE-2026-56852 - x/text bump ([#6822](https://github.com/quay/quay/issues/6822))
### [Redhat-3.18] PROJQUAY-12636: Fix
- [51dde812c](https://github.com/quay/quay/commit/51dde812c3fedfdcc659572a8efb1d7eb1e6cb04): Set secscan endpoint to explicitly communicate via HTTP/1.1 ([#6808](https://github.com/quay/quay/issues/6808))
### [Redhat-3.18] PROJQUAY-12639: Feat(Ui)
- [c14d94de2](https://github.com/quay/quay/commit/c14d94de2cddd36d3b9a25f66c6f02b4a9958138): display nightly build info in help dropdown ([#6814](https://github.com/quay/quay/issues/6814))
### [Redhat-3.18] PROJQUAY-12739: Fix(Cve)
- [a1ee7dcbe](https://github.com/quay/quay/commit/a1ee7dcbead0f0fb67fb240a5f3216b28adb4234): CVE-2026-67320 - bump axios to 1.19.0 ([#6920](https://github.com/quay/quay/issues/6920))
### [Redhat-3.18] PROJQUAY-12761: Deps
- [6a9d8c2d0](https://github.com/quay/quay/commit/6a9d8c2d0fca4b1c76a755f977ae916cf2f257b2): Bump soupsieve to 2.8.4 ([#6877](https://github.com/quay/quay/issues/6877))
### [Redhat-3.18] PROJQUAY-12791: Fix
- [f16ea813f](https://github.com/quay/quay/commit/f16ea813fd617107da9b3fd1beb1a570c1dff65d): Clean up orphaned multipart uploads as part of blob cleanup ([#6973](https://github.com/quay/quay/issues/6973))
### [Redhat-3.18] PROJQUAY-12853: Fix(Cve)
- [267234cb1](https://github.com/quay/quay/commit/267234cb1e76c91d230c7f1e9b7bc3c8e867fa27): CVE-2026-54770 - bump WebOb ([#7089](https://github.com/quay/quay/issues/7089))
### [Redhat-3.18] PROJQUAY-12889: Chore(Playwright)
- [914bbb1c3](https://github.com/quay/quay/commit/914bbb1c3341e39386f95b96c70e795d527c33e3): add registry clis and shared browsers to the e2e runner image ([#7027](https://github.com/quay/quay/issues/7027))
### [Redhat-3.18] PROJQUAY-13133: Fix
- [6bbec0ebf](https://github.com/quay/quay/commit/6bbec0ebf8753eb3da0d0b494bfde338bb28f95c): Ensure that we use Redis connection pooling on user events and pull metrics ([#7062](https://github.com/quay/quay/issues/7062))
### [Redhat-3.18] PROJQUAY-13194: Fix(Ui)
- [475f7e078](https://github.com/quay/quay/commit/475f7e078736ee27fad6ce1f932c007cd78866e1): Quay UI does not display shield icon for images signed with cosign ([#7127](https://github.com/quay/quay/issues/7127))
### [Redhat-3.18] PROJQUAY-13200: Fix(Ldap)
- [43457caa5](https://github.com/quay/quay/commit/43457caa56734499e7c3b897ba9ac17049bf4f7f): handle single-line trace format in password redaction ([#7146](https://github.com/quay/quay/issues/7146))
### [Redhat-3.18] PROJQUAY-13273: Fix(Playwright)
- [0c35dbf77](https://github.com/quay/quay/commit/0c35dbf77a5493eb9a5c365e7a84c2dcb8a0bf72): route superuser build GET through fresh-login retry ([#7232](https://github.com/quay/quay/issues/7232))
### [Redhat-3.18] PROJQUAY-13316: Fix(Labels)
- [a83006fd5](https://github.com/quay/quay/commit/a83006fd591a8f5c5bbad73675eb51b58a109198): fix label-editor commit race and pin multiarch playwright fixture ([#7233](https://github.com/quay/quay/issues/7233))
### [Redhat-3.18] PROJQUAY-13331: Fix(Referrers)
- [dae37a32e](https://github.com/quay/quay/commit/dae37a32ebd1748bd26708be0946915e2a44a058): invalidate cache on manifest push with subject ([#7266](https://github.com/quay/quay/issues/7266))
### [Redhat-3.18] PROJQUAY-13339: Fix(Oci)
- [9b2a54715](https://github.com/quay/quay/commit/9b2a547151f2eb7529ef9326f5fd696e6c1f1fb0): dedupe child manifest entries on the proxy path ([#7319](https://github.com/quay/quay/issues/7319))
### [Redhat-3.18] PROJQUAY-13340: Fix(Api)
- [4e80736f9](https://github.com/quay/quay/commit/4e80736f9b4dac460ff00ec3249f526ea52da00a): redirect bootstrap renewal trailing slash ([#7327](https://github.com/quay/quay/issues/7327))
### [Redhat-3.18] PROJQUAY-13342: Fix(Ssrf)
- [fbb4591d8](https://github.com/quay/quay/commit/fbb4591d89db60edde0fb6ff79074c87a3b68227): fall back to env proxy for empty mirror proxy ([#7449](https://github.com/quay/quay/issues/7449))
- [8f1137b5e](https://github.com/quay/quay/commit/8f1137b5e047412ed438bb09f857207956b6eaa5): proxy-aware validation for mirror and proxy cache ([#7338](https://github.com/quay/quay/issues/7338))
### [Redhat-3.18] PROJQUAY-13365: Fix(Expiry)
- [69d149f73](https://github.com/quay/quay/commit/69d149f735d6240a46b0a6a59910ac8b9cf05770): Set temp tag and blob expiry to 6 hours by default ([#7373](https://github.com/quay/quay/issues/7373))
### [Redhat-3.18] PROJQUAY-13367: Optimize
- [0c70e1758](https://github.com/quay/quay/commit/0c70e1758c9969c9bd9ac17a818d0be65a6a529a): Do not run expensive quota lookups when not needed ([#7347](https://github.com/quay/quay/issues/7347)) ([#7375](https://github.com/quay/quay/issues/7375))
### [Redhat-3.18] PROJQUAY-13373: Fix(Ui)
- [58f291a9e](https://github.com/quay/quay/commit/58f291a9e401142aee12420b9abe9e49d924f12f): treat unauthorized email as unverified, not an error ([#7398](https://github.com/quay/quay/issues/7398))
### [Redhat-3.18] PROJQUAY-13374: Fix(Ui)
- [a816f86d9](https://github.com/quay/quay/commit/a816f86d90fba574c1dc290d506c102f18539c47): Add proper verification to tag modal ([#7402](https://github.com/quay/quay/issues/7402))
### [Redhat-3.18] PROJQUAY-13375: Fix(Ui)
- [a637b7732](https://github.com/quay/quay/commit/a637b7732be056ea945045fc7a5fc0dd2e790b7b): Ensure we verify robot name/description during creation in the modal dialog ([#7403](https://github.com/quay/quay/issues/7403))
### [Redhat-3.18] PROJQUAY-13382: Fix(Ui)
- [3f8056a1e](https://github.com/quay/quay/commit/3f8056a1e0e68a3053305a39baac8727a08adfe7): reset pagination to page 1 on search ([#7418](https://github.com/quay/quay/issues/7418))
### [Redhat-3.18] PROJQUAY-13385: Fix(Registry)
- [28f22391b](https://github.com/quay/quay/commit/28f22391b11280a62ca95da445f680199ff06277): bound BLOB_DELETE lock wait and stop re-acquiring in the fallback ([#7438](https://github.com/quay/quay/issues/7438))
### [Redhat-3.18] PROJQUAY-13417: Fix(Quota)
- [5bdfa1ffa](https://github.com/quay/quay/commit/5bdfa1ffac418cb0cf74b73b72870b648f504428): route superuser org quota writes to the superuser API ([#7454](https://github.com/quay/quay/issues/7454))
- [9390e13c4](https://github.com/quay/quay/commit/9390e13c44a5e1a47ad5b9ac836997a101444ddd): allow superusers to manage quota limits ([#7455](https://github.com/quay/quay/issues/7455))
### [Redhat-3.18] PROJQUAY-13509: Fix(Build-Logs)
- [8f214882c](https://github.com/quay/quay/commit/8f214882c42b135e8dbdc1ec96c1f0885556ab07): serve archived build logs that GCS already decoded ([#7493](https://github.com/quay/quay/issues/7493))
### [Redhat-3.18] PROJQUAY-13511: Groupsync
- [1148474e5](https://github.com/quay/quay/commit/1148474e563e62eeebf71f41894f955e8530f9c5): Bulk check team membership against OIDC group list- [#7504](https://github.com/quay/quay/issues/7504) ([#7515](https://github.com/quay/quay/issues/7515))
### [Redhat-3.18] PROJQUAY-8272: Fix(Oci)
- [eaa7a37c1](https://github.com/quay/quay/commit/eaa7a37c18cbc4bc46b7e7d43d566641effa43e8): skip label validation for nested manifest indexes ([#7291](https://github.com/quay/quay/issues/7291))
### [Redhat-3.18] PROJQUAY-9998: Feat(Secscan)
- [ae57fea69](https://github.com/quay/quay/commit/ae57fea690e58a67b2122f40ddd9ac517693bc3f): add retry limiting via metadata_json for v1 and v2 scanners ([#6797](https://github.com/quay/quay/issues/6797))
### [Redhat-3.18] QUAYIO-2123: Fix
- [0ceab279f](https://github.com/quay/quay/commit/0ceab279fce84ce4c43fbafab6099cb9d03dc86f): platform KeyError ([#6800](https://github.com/quay/quay/issues/6800))
### [Redhat-3.18] QUAYIO-2123: Fix(#6768)
- [bd5b66d89](https://github.com/quay/quay/commit/bd5b66d89104fd59fced4d39c6bcdc79a734447b): use defensive .get() ([#6802](https://github.com/quay/quay/issues/6802))
### [Redhat-3.18] QUAYIO-2183: Fix(Logging)
- [ad6c11e59](https://github.com/quay/quay/commit/ad6c11e59e0a09e2e5cb39882585794ab2e84346): downgrade client-caused bearer token errors from ERROR to WARNING ([#7328](https://github.com/quay/quay/issues/7328))

<a name="v3.18.0"></a>
## [v3.18.0] - 2026-07-23
### Chore
- [055f6c6e4](https://github.com/quay/quay/commit/055f6c6e4563805ecd8d374b7d7d7c789489e405): updating token like looking test var(PROJQUAY-9794) ([#5108](https://github.com/quay/quay/issues/5108))
- [e578f523f](https://github.com/quay/quay/commit/e578f523f387f2c63a31d46110c709b8fad65105): disable supervisord logfile writing ([#5080](https://github.com/quay/quay/issues/5080))
### Chore(Ci)
- [5f16f23fb](https://github.com/quay/quay/commit/5f16f23fbf18226e6536a5a22f95834dcba7ac8f): add GitHub Actions workflow for Quay QE API tests ([#4919](https://github.com/quay/quay/issues/4919))
### Chore(Deps)
- [7b323ffc6](https://github.com/quay/quay/commit/7b323ffc63fef3d30882e7d3842f1ef13b6b3605): bump qs from 6.14.1 to 6.14.2 in /web ([#5109](https://github.com/quay/quay/issues/5109))
- [d8c34e98e](https://github.com/quay/quay/commit/d8c34e98e0caaf0cde65c2c3b18fa9303dbdd411): update registry.access.redhat.com/ubi9/nodejs-22-minimal docker digest to 449f3e1 ([#5082](https://github.com/quay/quay/issues/5082))
- [b893e02b4](https://github.com/quay/quay/commit/b893e02b46ec41db292c3b8f3d33e25eb41e1b37): update registry.access.redhat.com/ubi9/go-toolset docker digest to 82b82ec ([#5081](https://github.com/quay/quay/issues/5081))
- [d06e907a8](https://github.com/quay/quay/commit/d06e907a85afdde01f8bece37453973851b69880): update dependency flask to v2.3.3 ([#3650](https://github.com/quay/quay/issues/3650))
- [e86819c2e](https://github.com/quay/quay/commit/e86819c2ecdc38fd43302d9c96ac3d6133fb9ad7): update dependency deprecated to v1.3.1 ([#3649](https://github.com/quay/quay/issues/3649))
- [9821c3e22](https://github.com/quay/quay/commit/9821c3e2263b61cc40c4614c531241f9c64b26a5): bump axios from 1.12.0 to 1.13.5 in /web ([#5035](https://github.com/quay/quay/issues/5035))
### Chore(Deps): Update Registry.Access.Redhat.Com/Ubi9/Nodejs-22-Minimal
- [21cbf6657](https://github.com/quay/quay/commit/21cbf665744ea98964646c1e952391a91d61c1e6): latest docker digest to 449f3e1 ([#5091](https://github.com/quay/quay/issues/5091))
### Chore(Deps): Update Registry.Access.Redhat.Com/Ubi9/Python-312-Minimal
- [4a7edbb3e](https://github.com/quay/quay/commit/4a7edbb3ea2764c232d0a5d6b60c00aae8e0d187): latest docker digest to c570170 ([#5092](https://github.com/quay/quay/issues/5092))
### Chore(Deps-Dev)
- [0104d4348](https://github.com/quay/quay/commit/0104d4348bed36f18b84e487968c40240ae86815): bump webpack from 5.95.0 to 5.105.0 in /web ([#5010](https://github.com/quay/quay/issues/5010))
### Chore(Renovate)
- [a0b7b6b7f](https://github.com/quay/quay/commit/a0b7b6b7f910343cf737939ed9409c3c4f34f167): add config for CVE-only PRs with auto-merge ([#5093](https://github.com/quay/quay/issues/5093))
### Chore(Test)
- [a043779f6](https://github.com/quay/quay/commit/a043779f64d8fdf9661ac1325c0c2010c65f7e69): freeze clock in expiration test to avoid midnight wrap ([#5075](https://github.com/quay/quay/issues/5075))
### Deps
- [5cda7d3af](https://github.com/quay/quay/commit/5cda7d3af61c88efef655a4717f234256f12617b): upgrade of cryptography from 44.0.1 to 46.0.5 (PROJQUAY-10533) ([#5096](https://github.com/quay/quay/issues/5096))
### Docs(#6415)
- [cb1948b50](https://github.com/quay/quay/commit/cb1948b50fa98d7bda3ef840bb7b7769e9ee7bcd): add feature flag registration checklist ([#6418](https://github.com/quay/quay/issues/6418))
### Feat
- [196b8466d](https://github.com/quay/quay/commit/196b8466d5dbc449b2ce447c9e9d4c9bf0f1e49f): Enhance action logs with detailed request context for Splunk/ESS EOI compliance (PROJQUAY-9794) ([#4980](https://github.com/quay/quay/issues/4980))
### Feat(Web)
- [96886ce98](https://github.com/quay/quay/commit/96886ce983bea1f7ff6da7ec6fe96b1189c7d119): add manifest track visualization for tags (PROJQUAY-9592) ([#5115](https://github.com/quay/quay/issues/5115))
### Fix
- [d7f741177](https://github.com/quay/quay/commit/d7f741177893442abbabebf2e2fa962a3d7773d9): log_action failed error message loses all context (PROJQUAY-10604) ([#5116](https://github.com/quay/quay/issues/5116))
- [dde7b839a](https://github.com/quay/quay/commit/dde7b839a74d26468f1df4656b2f0ad07af8167d): use resolvable hostname in org mirror E2E tests (PROJQUAY-10630) ([#5111](https://github.com/quay/quay/issues/5111))
### Fix(Security)
- [33908b87b](https://github.com/quay/quay/commit/33908b87ba58290897daf6c715fb887bc67ff3a3): prevent SSRF in org mirroring API (PROJQUAY-10572) ([#5074](https://github.com/quay/quay/issues/5074))
### Fix(Storage)
- [f311b9969](https://github.com/quay/quay/commit/f311b9969ebb66e91e43a2aca5a1382513396290): fall back to pure-Python rsa for CloudFront signing (PROJQUAY-10609) ([#5090](https://github.com/quay/quay/issues/5090))
### Konflux
- [b1f233d83](https://github.com/quay/quay/commit/b1f233d83a2d4fb9fa1e66ce3642a836efa858f3): ensure each PaC controller only triggers pipelines meant for its own namespace ([#5311](https://github.com/quay/quay/issues/5311))
### NO-ISSUE
- [b3a5d9978](https://github.com/quay/quay/commit/b3a5d99782b7f913a6de92e0621815fa66b9ef5a): chore(web) bump axios to 1.15.0 ([#5742](https://github.com/quay/quay/issues/5742))
- [fe8351fc1](https://github.com/quay/quay/commit/fe8351fc18c7e1b6de81d2c6ad0c1d63bc80fd5d): Red Hat Konflux purge playwright-e2e ([#5542](https://github.com/quay/quay/issues/5542))
### NO-ISSUE: Chore
- [c4e2449af](https://github.com/quay/quay/commit/c4e2449af50477a43a6676fb1f16908a88a9febc): rename .agent/ to .agents/ ([#6496](https://github.com/quay/quay/issues/6496))
- [7dfa7e769](https://github.com/quay/quay/commit/7dfa7e76947eb0596945a1aa0de960fd6bcd6aab): move playwright required tags check to pre-commit hook ([#6491](https://github.com/quay/quay/issues/6491))
- [2a2a4b9ff](https://github.com/quay/quay/commit/2a2a4b9ffe579e5e3c69a4334d306715909039f5): remove dangling Renovate preset reference ([#6266](https://github.com/quay/quay/issues/6266))
- [7e5c9c98f](https://github.com/quay/quay/commit/7e5c9c98f767da16daf718bcffa08d56efce4736): update fullsend shim workflow ([#6172](https://github.com/quay/quay/issues/6172))
- [7aee36bd2](https://github.com/quay/quay/commit/7aee36bd2fda1102d2c0fc346ce33dfaca19fc75): add io logo to static/ ([#6220](https://github.com/quay/quay/issues/6220))
- [8b7f0d367](https://github.com/quay/quay/commit/8b7f0d36749eca82f41c9ff1bd7fb50985b9cb2a): remove inactive users from OWNERS ([#6102](https://github.com/quay/quay/issues/6102))
- [b11b1f9dc](https://github.com/quay/quay/commit/b11b1f9dcb7833178e95ace3dda961aa14a585a7): add CODEOWNERS for tiered review requirements ([#6036](https://github.com/quay/quay/issues/6036))
- [a10affd63](https://github.com/quay/quay/commit/a10affd63d857ad63ba551b84103bcfe3e23e10f): fix label for a GRPC selector ([#5926](https://github.com/quay/quay/issues/5926))
- [c1998b54d](https://github.com/quay/quay/commit/c1998b54dae284ecd9364b9bbbd44594591264dc): fix label for a GRPC selector ([#5919](https://github.com/quay/quay/issues/5919))
- [67020535e](https://github.com/quay/quay/commit/67020535efbc1be6a42a769fdb41ac0f4ad4a508): add label for a GRPC selector ([#5913](https://github.com/quay/quay/issues/5913))
- [02bf9c533](https://github.com/quay/quay/commit/02bf9c533f237c8eb24b3a9796756c6c12ecdfa0): add annotation to enable dynatrace APM ([#5885](https://github.com/quay/quay/issues/5885))
- [a9a3b5c2c](https://github.com/quay/quay/commit/a9a3b5c2ce26153a730a1fd018c0d368c138894c): fix quayio-frontend pipeline failure ([#5696](https://github.com/quay/quay/issues/5696))
- [3638f2ab6](https://github.com/quay/quay/commit/3638f2ab6f896b0383ca63d763c7184dca509163): pin github actions ([#5688](https://github.com/quay/quay/issues/5688))
- [61d48e4b7](https://github.com/quay/quay/commit/61d48e4b72d959d9fbe5ec170cb621c22eea2382): Add quarterly plan command ([#5685](https://github.com/quay/quay/issues/5685))
- [bcf3236f4](https://github.com/quay/quay/commit/bcf3236f431156715b084121d0401f9fe0dea733): Claude skill to create or edit jira tickets ([#5662](https://github.com/quay/quay/issues/5662))
- [2c8db0b19](https://github.com/quay/quay/commit/2c8db0b1958c1d21fa988dfddcc13bf281f37a73): Red Hat Konflux purge quay-master ([#5575](https://github.com/quay/quay/issues/5575))
- [685ac9c6d](https://github.com/quay/quay/commit/685ac9c6d5864e1b935a17c83129f8e2952ea7e3): conventional commits and rm postUpgradeTasks ([#5513](https://github.com/quay/quay/issues/5513))
- [c008ee4fc](https://github.com/quay/quay/commit/c008ee4fc6fede80343788a1c2bf59c92c9cd169): remove surge build and previews ([#5476](https://github.com/quay/quay/issues/5476))
- [68b9d2480](https://github.com/quay/quay/commit/68b9d248048a66db4c11d20963962064ef880c77): add sridipta to OWNERS list ([#5384](https://github.com/quay/quay/issues/5384))
- [0ba1712db](https://github.com/quay/quay/commit/0ba1712dbff9f21b40a58c0974b9ee0081181645): Add quay team members to owners file  ([#5310](https://github.com/quay/quay/issues/5310))
- [fdeb642bb](https://github.com/quay/quay/commit/fdeb642bb0cf47b054d3c5245c465670bd02ebd4): Red Hat Konflux update playwright-e2e ([#5259](https://github.com/quay/quay/issues/5259))
### NO-ISSUE: Chore(Ci)
- [216ace157](https://github.com/quay/quay/commit/216ace157b9276703a1a1097fe11708239669a0d): bump dorny/paths-filter from 3.0.2 to 4.0.1 ([#6212](https://github.com/quay/quay/issues/6212))
- [0d4941125](https://github.com/quay/quay/commit/0d494112501a298c4fa93de26cf8bbbebe2394ed): make e2e test coverage check non-blocking ([#6219](https://github.com/quay/quay/issues/6219))
- [a3b581925](https://github.com/quay/quay/commit/a3b5819253e37e36dad09f0b1877e2567822aed9): bump the github-actions group across 1 directory with 4 updates ([#6090](https://github.com/quay/quay/issues/6090))
- [614ac956c](https://github.com/quay/quay/commit/614ac956cbc905afe908f73e01074f6d3cb9b507): bump pnpm/action-setup from 4.1.0 to 6.0.8 ([#6014](https://github.com/quay/quay/issues/6014))
- [a4aabb89c](https://github.com/quay/quay/commit/a4aabb89c3b4175c6bb917b9c6167baa4df4a241): bump the github-actions group across 1 directory with 5 updates ([#6043](https://github.com/quay/quay/issues/6043))
- [7bfe06dc0](https://github.com/quay/quay/commit/7bfe06dc0b59b0ab27b8820576fac852acfb1224): bump zizmorcore/zizmor-action from 0.5.3 to 0.5.6 ([#6012](https://github.com/quay/quay/issues/6012))
- [87816541f](https://github.com/quay/quay/commit/87816541feae69290cd1917a2b21c12dfa5ea69b): bump cypress-io/github-action from 7.2.0 to 7.3.0 ([#5893](https://github.com/quay/quay/issues/5893))
- [036f943b3](https://github.com/quay/quay/commit/036f943b322c62a7c3c39b2bdd0d8e65d8de7fdf): add shellcheck and shfmt linting for bash scripts ([#5865](https://github.com/quay/quay/issues/5865))
- [9aaed2627](https://github.com/quay/quay/commit/9aaed2627dde0c5fd0cb8a5b5a01a2ae6f041f29): switch playwright e2e tests to quay-003-medium-ubuntu-24-x64 runner ([#5855](https://github.com/quay/quay/issues/5855))
- [288ad2b3c](https://github.com/quay/quay/commit/288ad2b3ca0e4eb6d9d850d5d182c04747cded4d): run playwright e2e tests on all pull requests ([#5851](https://github.com/quay/quay/issues/5851))
- [3f5d9af8c](https://github.com/quay/quay/commit/3f5d9af8cc109ee997a877e65ad586e1c22a9f0d): remove QE API test workflow ([#5845](https://github.com/quay/quay/issues/5845))
- [4a0816a2c](https://github.com/quay/quay/commit/4a0816a2cd56a9d65fb9ff85f2a697a4ffbc0aa0): classify tests and enable SQLite parallelism ([#5828](https://github.com/quay/quay/issues/5828))
- [322230b1f](https://github.com/quay/quay/commit/322230b1fff2182cf32f26428604689809cebd57): enable FEATURE_OTEL_TRACING in Playwright GitHub Actions job ([#5814](https://github.com/quay/quay/issues/5814))
- [63d0804cd](https://github.com/quay/quay/commit/63d0804cd8e36c0fde240d7c32a4a6b47410cab3): don't trigger konflux on docs change ([#5140](https://github.com/quay/quay/issues/5140))
- [7c5adda54](https://github.com/quay/quay/commit/7c5adda54ff684ce3b63e39f24ca0a419da1a57b): allow branch prefix for cherrypicks ([#5137](https://github.com/quay/quay/issues/5137))
### NO-ISSUE: Chore(Claude)
- [350fc88fe](https://github.com/quay/quay/commit/350fc88fe25992cfcb8ea02c694d0090e335adad): remove .claude/ directory migrated to ai-helpers ([#6040](https://github.com/quay/quay/issues/6040))
- [60c463356](https://github.com/quay/quay/commit/60c463356b052d162de21d7b10757d4dac57b605): add ambient session ID tracking to PR creation ([#5842](https://github.com/quay/quay/issues/5842))
- [780f6a104](https://github.com/quay/quay/commit/780f6a104f8fa7ba8f560bb906735f05f49d1356): consolidate settings and add workflow hooks ([#5836](https://github.com/quay/quay/issues/5836))
- [fed86f9d2](https://github.com/quay/quay/commit/fed86f9d24e9ddb148aa1662ff71b51def1959ea): migrate JIRA commands from jira CLI to acli jira ([#5446](https://github.com/quay/quay/issues/5446))
### NO-ISSUE: Chore(Config-Tool)
- [fa15d406c](https://github.com/quay/quay/commit/fa15d406c982178d56c66f013261a00aa7c27216): update Go base image to 1.25.11-alpine3.24 ([#6240](https://github.com/quay/quay/issues/6240))
- [7790bcc7a](https://github.com/quay/quay/commit/7790bcc7ac689418695f19c84b664405a9a2efd5): remove old package.json ([#5131](https://github.com/quay/quay/issues/5131))
### NO-ISSUE: Chore(Data)
- [8dc7405c5](https://github.com/quay/quay/commit/8dc7405c58c2eed06d422dce953dbb9fbf8fa289): change worker duration histogram buckets ([#5367](https://github.com/quay/quay/issues/5367))
### NO-ISSUE: Chore(Deps)
- [e91e68e18](https://github.com/quay/quay/commit/e91e68e18bc7024e6cc3d9ff71bf0fbe0e116c75): disable renovate dependency dashboard ([#6376](https://github.com/quay/quay/issues/6376))
- [def2a168c](https://github.com/quay/quay/commit/def2a168c2aacb74c48cfebda94e67ce81c9b7b2): Update actions/cache action to v6 ([#6286](https://github.com/quay/quay/issues/6286))
- [b5e8202e0](https://github.com/quay/quay/commit/b5e8202e02009d536d3cddd57df5adb2bfec1383): Update actions/checkout action to v7 ([#6287](https://github.com/quay/quay/issues/6287))
- [6397bbb30](https://github.com/quay/quay/commit/6397bbb300e1ef0c12da6e7b26fbc3f553326cdd): Regenerate requirements-build.txt for master ([#5772](https://github.com/quay/quay/issues/5772))
### NO-ISSUE: Chore(Deps): Update Registry.Access.Redhat.Com/Ubi9/Go-Toolset
- [c36aba76b](https://github.com/quay/quay/commit/c36aba76b1d37fc9fd1d31521ed4391beb20afca): 9.8 Docker digest to 9ef42b0 ([#6289](https://github.com/quay/quay/issues/6289))
### NO-ISSUE: Chore(Hooks)
- [3be6bef43](https://github.com/quay/quay/commit/3be6bef4351e00188a611ab4cf4405ccae6eacdd): add enforce-pr-skill PreToolUse hook ([#5878](https://github.com/quay/quay/issues/5878))
### NO-ISSUE: Chore(Local-Dev)
- [fb08a1348](https://github.com/quay/quay/commit/fb08a1348acc02c34d872e992c6040cd49d48b52): add reset DB command ([#5199](https://github.com/quay/quay/issues/5199))
### NO-ISSUE: Chore(Repo)
- [ff0aa3839](https://github.com/quay/quay/commit/ff0aa38393098f69e313e79084b62e43a5a1ae17): remove .ambient/ configuration directory ([#6098](https://github.com/quay/quay/issues/6098))
### NO-ISSUE: Chore(Scripts)
- [3b1974732](https://github.com/quay/quay/commit/3b197473287b5b8be7fa799fce4b88dfe5cd430c): stateful polling in poll-pr.sh with delta output and adaptive backoff ([#5792](https://github.com/quay/quay/issues/5792))
### NO-ISSUE: Chore(Skills)
- [c01181b82](https://github.com/quay/quay/commit/c01181b82b3128255a6436f0c474ff3d7fcd9393): move debug-playwright skill from ai-helpers ([#6396](https://github.com/quay/quay/issues/6396))
- [7b4f0205c](https://github.com/quay/quay/commit/7b4f0205c2ab61de66658a0de1a63a8867030fd4): enable model invocation for all skills ([#5796](https://github.com/quay/quay/issues/5796))
### NO-ISSUE: Chore(Test)
- [c5132eb4e](https://github.com/quay/quay/commit/c5132eb4e984da88678ca6c64dccf033279eae3b): unify Playwright tests behind nginx on port 8080 ([#5884](https://github.com/quay/quay/issues/5884))
### NO-ISSUE: Chore(Testing)
- [92c2ada23](https://github.com/quay/quay/commit/92c2ada2339ad17795700b40d2bfc81931242d9c): Adding additional e2e tests ([#6000](https://github.com/quay/quay/issues/6000))
### NO-ISSUE: Chore(Web)
- [aa8252f22](https://github.com/quay/quay/commit/aa8252f22d436a253beb644643a8203da0763a31): remove Cypress and all associated infrastructure ([#6085](https://github.com/quay/quay/issues/6085))
- [cfcf87ac5](https://github.com/quay/quay/commit/cfcf87ac5c92b60bbda43a124749961518490c6b): add Phase 8b Vitest unit tests for 12 remaining hooks ([#5866](https://github.com/quay/quay/issues/5866))
- [dc9242aff](https://github.com/quay/quay/commit/dc9242aff6a33e4595e352124406c89e4eb4d62f): configure codecov for vitest coverage reporting ([#5791](https://github.com/quay/quay/issues/5791))
- [17426a0f2](https://github.com/quay/quay/commit/17426a0f205b822d7cef76fe74f4a81acef24b03): remove unused Jest config and tests ([#5731](https://github.com/quay/quay/issues/5731))
### NO-ISSUE: Chore(Workflow)
- [0eeac32a8](https://github.com/quay/quay/commit/0eeac32a89c87e2092d5d98370f7de915b976f4d): require tests in /code skill ([#5914](https://github.com/quay/quay/issues/5914))
### NO-ISSUE: Chore: Revert "NO-ISSUE: Ci(Workflows)
- [a9f873c99](https://github.com/quay/quay/commit/a9f873c9903792b3f14cb951ed9e12984b1f76a7): add bot PR approval policy check ([#6016](https://github.com/quay/quay/issues/6016)) ([#6046](https://github.com/quay/quay/issues/6046))
### NO-ISSUE: Ci
- [a37460618](https://github.com/quay/quay/commit/a374606183a868602d5ef41234b46293f16e8429): consolidate workflows into sentinel gate ([#6162](https://github.com/quay/quay/issues/6162))
- [4115de4d0](https://github.com/quay/quay/commit/4115de4d01afce4fc5de9a39ff704abbb571951c): move vpc sg rule cleanup to dedicated workflow job ([#6107](https://github.com/quay/quay/issues/6107))
- [9617e80d2](https://github.com/quay/quay/commit/9617e80d243b958a3cfb5136b8d0a4b4f8ed01f8): fix duplicate env key in branch-sync workflow ([#5958](https://github.com/quay/quay/issues/5958))
- [6eb62e4b8](https://github.com/quay/quay/commit/6eb62e4b8e06b2cdc0357a035a7b52b77a15f318): enhance .coderabbit.yaml ([#5636](https://github.com/quay/quay/issues/5636))
- [282eaeb3c](https://github.com/quay/quay/commit/282eaeb3c97711f713f2ffcdc31715f089cb33ee): update PR linting regex to include QUAYIO project ([#5313](https://github.com/quay/quay/issues/5313))
### NO-ISSUE: Ci(Build)
- [b8eed4cba](https://github.com/quay/quay/commit/b8eed4cbad75f095ba8b54aa633b4d72c76dee6b): add automation to keep requirements-build.txt in sync ([#5217](https://github.com/quay/quay/issues/5217))
### NO-ISSUE: Ci(Claude)
- [3bb2ded43](https://github.com/quay/quay/commit/3bb2ded431771e620d376769949969de8535f5d9): add embargo check hook for JIRA tickets ([#5695](https://github.com/quay/quay/issues/5695))
### NO-ISSUE: Ci(Coderabbit)
- [971d007bc](https://github.com/quay/quay/commit/971d007bce5129562e4cf05a311562d75c2aa1fd): disable ruff ([#5579](https://github.com/quay/quay/issues/5579))
### NO-ISSUE: Ci(E2e)
- [87018961f](https://github.com/quay/quay/commit/87018961fb4b8269de22f41d25fa65966d73ae82): add Playwright e2e test coverage check for PRs ([#5991](https://github.com/quay/quay/issues/5991))
### NO-ISSUE: Ci(Go)
- [414db92ea](https://github.com/quay/quay/commit/414db92ea7b332b422cafdd79bc20c724ac0b0eb): add OCI conformance job ([#6325](https://github.com/quay/quay/issues/6325))
- [b24dba096](https://github.com/quay/quay/commit/b24dba096ebe6a6e7e7b30fff9e93539cad84ef5): add tiered job dependencies ([#6277](https://github.com/quay/quay/issues/6277))
### NO-ISSUE: Ci(Konflux)
- [d55198d21](https://github.com/quay/quay/commit/d55198d2196d61e2fc790b9d653602715c950204): Red Hat Konflux update quay-master ([#5125](https://github.com/quay/quay/issues/5125))
### NO-ISSUE: Ci(Labeler)
- [94d5726b8](https://github.com/quay/quay/commit/94d5726b82ff5c2d3bc7b172cebbf01b9303cd39): add community-contribution label for non-OWNERS PRs ([#5692](https://github.com/quay/quay/issues/5692))
### NO-ISSUE: Ci(Lint)
- [b2256d83f](https://github.com/quay/quay/commit/b2256d83f72d0e3df40188b58663ffe7e15f8fd1): extract lint jobs into ci-lint.yaml ([#6279](https://github.com/quay/quay/issues/6279))
- [a06a88817](https://github.com/quay/quay/commit/a06a88817aed62dad5e9d3f5d152743500bcd8de): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5128](https://github.com/quay/quay/issues/5128))
### NO-ISSUE: Ci(Playwright)
- [65de0968a](https://github.com/quay/quay/commit/65de0968a6c09060e5caaf1abc683301d636ccdb): add API endpoint coverage analysis from Jaeger traces ([#5830](https://github.com/quay/quay/issues/5830))
- [4057e2ba2](https://github.com/quay/quay/commit/4057e2ba2c3fe7ccbfe4f10477dc6ebcd1786f02): add Jaeger trace analysis step ([#5822](https://github.com/quay/quay/issues/5822))
### NO-ISSUE: Ci(Python)
- [2454914b0](https://github.com/quay/quay/commit/2454914b0d0ed8d1c7ef34c87f85d0d34769ae19): collapse OCI spec and remove standalone e2e ([#6278](https://github.com/quay/quay/issues/6278))
### NO-ISSUE: Ci(Sentinel)
- [bb076fe81](https://github.com/quay/quay/commit/bb076fe81249e84467af9f786615d404f3fc9b52): exclude .agent and .claude dirs from web CI path filter ([#6398](https://github.com/quay/quay/issues/6398))
- [0f184c26f](https://github.com/quay/quay/commit/0f184c26f903c1dfae07bc5ae4a7424ed371acc5): fix path-filter exclusions ([#6317](https://github.com/quay/quay/issues/6317))
- [844e59ccb](https://github.com/quay/quay/commit/844e59ccbc7180a3c64961ec892bd1e50ef4e1ff): add config-tool as reusable workflow ([#6296](https://github.com/quay/quay/issues/6296))
- [aa63b4f41](https://github.com/quay/quay/commit/aa63b4f4138b2315a9fd56530b9b5d0527e0d8a0): skip Python/Web/OCI suites for Go-rewrite paths ([#6273](https://github.com/quay/quay/issues/6273))
- [79bd41216](https://github.com/quay/quay/commit/79bd412169267e8082aea8b3bd6dd69e06b141a5): add path filters for python, web, and oci workflows ([#6203](https://github.com/quay/quay/issues/6203))
### NO-ISSUE: Ci(Web)
- [8d49a1ffb](https://github.com/quay/quay/commit/8d49a1ffb240ce6bd91868f013db1af9e1b6a073): add pre-commit hook to validate lockfile resolved URLs ([#6445](https://github.com/quay/quay/issues/6445))
- [bc28b0dcd](https://github.com/quay/quay/commit/bc28b0dcd71b31b0385b7f426f4324ca7ce63894): add Playwright E2E test runner container image ([#5241](https://github.com/quay/quay/issues/5241))
### NO-ISSUE: Ci(Workflows)
- [fccde00bb](https://github.com/quay/quay/commit/fccde00bb29b2ddbdf9ab08859d3413d726e1a5d): add bot PR approval policy check ([#6016](https://github.com/quay/quay/issues/6016))
### NO-ISSUE: Database
- [94279113c](https://github.com/quay/quay/commit/94279113c01e7396daba36037a80d2e3838f0ec7): push queries improvements ([#5667](https://github.com/quay/quay/issues/5667))
### NO-ISSUE: Db
- [afec4aacf](https://github.com/quay/quay/commit/afec4aacf3c420b9fb133987146360053c46a777): user permissions query optimization ([#5466](https://github.com/quay/quay/issues/5466))
- [1c944fcee](https://github.com/quay/quay/commit/1c944fcee83e0a64a853a3688e44805b2bbbf52f): gc query optimization ([#5371](https://github.com/quay/quay/issues/5371))
### NO-ISSUE: Deploy
- [3752c42a6](https://github.com/quay/quay/commit/3752c42a603c45ea077108a9168f371ef98082ff): Quay.io deployment split templates ([#6113](https://github.com/quay/quay/issues/6113))
### NO-ISSUE: Deps
- [aa63df957](https://github.com/quay/quay/commit/aa63df9571dd016979ca4b0f859282963e0be833): bump sanitize-html to 2.17.5 ([#6353](https://github.com/quay/quay/issues/6353))
- [49b65d728](https://github.com/quay/quay/commit/49b65d7282123931792d958a260f57d6ed56dc22): downgrade setuptools ([#5191](https://github.com/quay/quay/issues/5191))
- [4508c0c19](https://github.com/quay/quay/commit/4508c0c1948ebbb5960ef7183340cd65d0a5e28a): update build requirements.txt ([#5186](https://github.com/quay/quay/issues/5186))
### NO-ISSUE: Docs
- [29e361dd2](https://github.com/quay/quay/commit/29e361dd20cded4da0915356638920592c805de3): add Alembic migration convention to AGENTS.md ([#5691](https://github.com/quay/quay/issues/5691))
### NO-ISSUE: Docs(Agents)
- [365ffb1a5](https://github.com/quay/quay/commit/365ffb1a5acebbffed39a6d86ffc18cbd15bed9f): update context documentation and contributing guide ([#6061](https://github.com/quay/quay/issues/6061))
- [47ea91b15](https://github.com/quay/quay/commit/47ea91b15593f7409c18d9335fc24db50268f65c): add contributing guide and frontend E2E routing ([#5732](https://github.com/quay/quay/issues/5732))
### NO-ISSUE: Docs(Playwright)
- [0d6b9b042](https://github.com/quay/quay/commit/0d6b9b04288cbc3ad2cc88f9a458a95644c066eb): refactor MIGRATION.md into AGENTS.md ([#6468](https://github.com/quay/quay/issues/6468))
### NO-ISSUE: Feat
- [e5c2f5ead](https://github.com/quay/quay/commit/e5c2f5eadeecce8cbeed3319eb6106f7d00922ed): add Ambient development workflow for Quay team ([#5738](https://github.com/quay/quay/issues/5738))
- [81571ca42](https://github.com/quay/quay/commit/81571ca42c6dd426900fa9ed1b0b13550804ffa5): migrate quayio-frontend to use build-tools submodule (QUAYIO-1594) ([#5525](https://github.com/quay/quay/issues/5525))
### NO-ISSUE: Feat(Auth)
- [019a463ea](https://github.com/quay/quay/commit/019a463ea8a752f66e659a6c01f4c9bca247e1e0): add robot token authentication ([#6392](https://github.com/quay/quay/issues/6392))
### NO-ISSUE: Feat(Build)
- [43a6fa9a1](https://github.com/quay/quay/commit/43a6fa9a1a6c0f75d7f0e8578b333208567bae6c): add hermetic Konflux build for upstream quay ([#5771](https://github.com/quay/quay/issues/5771))
### NO-ISSUE: Feat(Buildman)
- [396e64712](https://github.com/quay/quay/commit/396e647125ac3e44b9335757430818842463627f): enable container builds in CI with PopenExecutor ([#5853](https://github.com/quay/quay/issues/5853))
### NO-ISSUE: Feat(Ci)
- [686124dce](https://github.com/quay/quay/commit/686124dce2c071f45b0490a0c10c604581c21f4f): check public org membership for community label ([#6127](https://github.com/quay/quay/issues/6127))
- [453f01c20](https://github.com/quay/quay/commit/453f01c20643286723498a03aac8eb3437bf94dd): enable Clair security scanner in Playwright CI ([#5465](https://github.com/quay/quay/issues/5465))
### NO-ISSUE: Feat(Cmd)
- [789fb06d5](https://github.com/quay/quay/commit/789fb06d53ea5e8161892b379fec9322be28e008): add quay migrate command for OMR-to-Go upgrade path ([#6109](https://github.com/quay/quay/issues/6109))
- [03bfdd03b](https://github.com/quay/quay/commit/03bfdd03b3542af1cdd77ebcdff1e712057b8618): add `quay serve` cmd to minimal OCI Go-based container registry ([#5220](https://github.com/quay/quay/issues/5220))
### NO-ISSUE: Feat(Deploy)
- [a0569a05f](https://github.com/quay/quay/commit/a0569a05f9725ef8b69d458679e658d5f0fd700b): add label to enable/disable prometheus metrics scraping ([#6056](https://github.com/quay/quay/issues/6056))
- [dedad6383](https://github.com/quay/quay/commit/dedad63838e82be3b7289dca19de70a881a40c81): add widget registry config to frontend deploy template ([#5647](https://github.com/quay/quay/issues/5647))
### NO-ISSUE: Feat(Hooks)
- [b0709c410](https://github.com/quay/quay/commit/b0709c410b63c8dbf293e6c15a9b6a2ed54c290c): add CodeRabbit review gate for pre-PR AI code review ([#5917](https://github.com/quay/quay/issues/5917))
### NO-ISSUE: Feat(Metrics)
- [9a5b0a61d](https://github.com/quay/quay/commit/9a5b0a61d3b074dd32c6b12b42151eb0825a8a9a): add Prometheus counter for UI adoption tracking ([#5562](https://github.com/quay/quay/issues/5562))
### NO-ISSUE: Feat(Oci)
- [be4b84365](https://github.com/quay/quay/commit/be4b8436568d294bf102a8568deef5bfa11bb770): pluggable OCI storage driver with SQLite-backed distribution compat ([#6170](https://github.com/quay/quay/issues/6170))
### NO-ISSUE: Feat(Playwright)
- [934a482a5](https://github.com/quay/quay/commit/934a482a52387fa96eb0aaf6a9b2609dbf3a1952): add remote-playwright skill for cluster browser automation ([#5798](https://github.com/quay/quay/issues/5798))
### NO-ISSUE: Feat(Registry)
- [5ef6b0513](https://github.com/quay/quay/commit/5ef6b0513983ecdb8f7eba14841d0f830150beb7): add distribution middleware for SQLite metadata tracking ([#6155](https://github.com/quay/quay/issues/6155))
### NO-ISSUE: Feat(Skills)
- [9d2566760](https://github.com/quay/quay/commit/9d256676069c81e59b30b77bb3cfb086153a5a9d): add /pilot-update skill for PROJQUAY-11352 reporting ([#5856](https://github.com/quay/quay/issues/5856))
### NO-ISSUE: Feat(Ui)
- [c2b2844a9](https://github.com/quay/quay/commit/c2b2844a9b0526c221d172208780e0e30a03f1d0): add timezone indicator to FormDateTimePicker ([#5378](https://github.com/quay/quay/issues/5378))
### NO-ISSUE: Feat(Web)
- [48717acd7](https://github.com/quay/quay/commit/48717acd7030e84d32707d6f0579359a304972e5): add QuayWidget for HCC dashboard ([#5673](https://github.com/quay/quay/issues/5673))
### NO-ISSUE: Feat(Workers)
- [a03bd2af5](https://github.com/quay/quay/commit/a03bd2af5e72197ad05ef96c07e071cf87a8d034): add Prometheus timing metrics to all worker operations ([#5351](https://github.com/quay/quay/issues/5351))
### NO-ISSUE: Feat(Workflow)
- [c0554e6f7](https://github.com/quay/quay/commit/c0554e6f7ebb5a7459c6d80383c186e482f1b018): resolve session author to GitHub user for PR assignment ([#5886](https://github.com/quay/quay/issues/5886))
### NO-ISSUE: Fix
- [bd880ba4c](https://github.com/quay/quay/commit/bd880ba4c1e0516c3692d16ad991e8505b8e21ae): distinguish missing-repo from backend errors in GetRepositoryID calls ([#6349](https://github.com/quay/quay/issues/6349))
- [20067d6e8](https://github.com/quay/quay/commit/20067d6e81617f628f1a62b5efa8170191187c0d): prevent deadlock in test_has_garbage under parallel execution (PROJQUAY-11089) ([#5526](https://github.com/quay/quay/issues/5526))
### NO-ISSUE: Fix(#6380)
- [ab467bc24](https://github.com/quay/quay/commit/ab467bc2488225dc2f4f41f945554bb4571d9132): narrow eslint pre-commit hook to source files only ([#6382](https://github.com/quay/quay/issues/6382))
### NO-ISSUE: Fix(#6395)
- [c40000976](https://github.com/quay/quay/commit/c40000976e4e12fbb930f7f31051aa5b072ec0fa): add gitlint commit-message guard ([#6399](https://github.com/quay/quay/issues/6399))
### NO-ISSUE: Fix(#6402)
- [59ac3c654](https://github.com/quay/quay/commit/59ac3c6549ac38be2f7fe05bc8184533bafc1683): resolve 3 CodeRabbit findings in playwright-debug.sh ([#6406](https://github.com/quay/quay/issues/6406))
### NO-ISSUE: Fix(Api)
- [ebae08fe2](https://github.com/quay/quay/commit/ebae08fe2927812899576bcf3a749dfa407517b0): add missing UserRobotFederation endpoints to fix Angular UI crash ([#5846](https://github.com/quay/quay/issues/5846))
- [a5ea71ab0](https://github.com/quay/quay/commit/a5ea71ab069c7ee4c0e6b5466eaa2d8689193fd5): remove [@nickname](https://github.com/nickname) from OrgRobotFederation to fix Angular UI error ([#5847](https://github.com/quay/quay/issues/5847))
### NO-ISSUE: Fix(Ci)
- [bbed9ee05](https://github.com/quay/quay/commit/bbed9ee05dfbd33a92dfa577c9a923e65edff6d8): use larger runner for build-and-publish multi-arch job ([#6049](https://github.com/quay/quay/issues/6049))
### NO-ISSUE: Fix(Config-Tool)
- [da5ef6895](https://github.com/quay/quay/commit/da5ef689557a0ecb960512aaa4a0f1e522b8055e): respect use_ssl setting in Elasticsearch validator ([#6478](https://github.com/quay/quay/issues/6478))
### NO-ISSUE: Fix(Go)
- [31b7fcede](https://github.com/quay/quay/commit/31b7fcede7291d55a0537b6aa7e615efe45b46c1): update dockerfile and certs gen ([#6490](https://github.com/quay/quay/issues/6490))
### NO-ISSUE: Fix(Hooks)
- [1be19a2d7](https://github.com/quay/quay/commit/1be19a2d744e34ab746be8d3ba916eee6f161542): use anchored regex in enforce-pr-skill.sh self-gate ([#5915](https://github.com/quay/quay/issues/5915))
- [3cbd93452](https://github.com/quay/quay/commit/3cbd93452aeca77d5a49ac2f6c5678bbe1337503): self-gate enforce-pr-skill.sh to only run on gh pr create ([#5912](https://github.com/quay/quay/issues/5912))
- [81df74027](https://github.com/quay/quay/commit/81df74027f9e0d2343f06c355a592a3edb8f25e6): extract PR title validation to standalone script ([#5864](https://github.com/quay/quay/issues/5864))
### NO-ISSUE: Fix(Konflux)
- [e08f6b39b](https://github.com/quay/quay/commit/e08f6b39bc59182768562b9a62bfb0f04e7d20db): build quayio-frontend on every commit ([#5481](https://github.com/quay/quay/issues/5481))
- [bf719d9bd](https://github.com/quay/quay/commit/bf719d9bd6c55d1e7f5f5a418eed0acefba9edd6): update tasks to fix pipeline ([#5609](https://github.com/quay/quay/issues/5609))
- [e21914a15](https://github.com/quay/quay/commit/e21914a154c87aa224c9b673f00fcdbdef334cf3): enterprise contract tasks ([#5580](https://github.com/quay/quay/issues/5580))
### NO-ISSUE: Fix(Make)
- [25b6560e1](https://github.com/quay/quay/commit/25b6560e17f2cecfb00a6b0ff3beb09066079153): replace unsupported rm with stop + rm for podman-compose compat ([#6091](https://github.com/quay/quay/issues/6091))
### NO-ISSUE: Fix(Nginx)
- [cfaa99fd2](https://github.com/quay/quay/commit/cfaa99fd226950b755b90adb688dfcf0efcede68): remove deprecated ssl on directive ([#6257](https://github.com/quay/quay/issues/6257))
### NO-ISSUE: Fix(Oci)
- [9fb707046](https://github.com/quay/quay/commit/9fb707046c854f8b9b7e6385abe0843a2e846443): add missing ListReferrers stub to errStubMetaStore test mock ([#6459](https://github.com/quay/quay/issues/6459))
- [78e0b5fc4](https://github.com/quay/quay/commit/78e0b5fc48fb48723aa3053f03588664a0a2bf56): unlink deleted repo blobs ([#6326](https://github.com/quay/quay/issues/6326))
### NO-ISSUE: Fix(Playwright)
- [5cebc8649](https://github.com/quay/quay/commit/5cebc864917963222a7a2a1f9fbd24fa2cb2246b): use networkidle to fix flaky ui-toggle test ([#6121](https://github.com/quay/quay/issues/6121))
- [6a9fcf09f](https://github.com/quay/quay/commit/6a9fcf09f525c931659828f1b662820a8c323b5a): fix five pre-existing flaky E2E tests ([#5795](https://github.com/quay/quay/issues/5795))
### NO-ISSUE: Fix(Script)
- [c5db979ff](https://github.com/quay/quay/commit/c5db979fff857e967a1876a908dcfcae966be3ff): download-jira-attachments script to use Basic auth ([#5437](https://github.com/quay/quay/issues/5437))
### NO-ISSUE: Fix(Scripts)
- [0e8dd51e0](https://github.com/quay/quay/commit/0e8dd51e05310afe3811ceb8ced7cc7f84c324b3): add error handling for artifacts gh api call ([#6440](https://github.com/quay/quay/issues/6440))
### NO-ISSUE: Fix(Skills)
- [25ddcd849](https://github.com/quay/quay/commit/25ddcd849ad924c8852ea2690a14690ae15f76a8): use ADF format and acli for pilot-update Jira comments ([#5870](https://github.com/quay/quay/issues/5870))
### NO-ISSUE: Fix(Test)
- [deb032972](https://github.com/quay/quay/commit/deb032972d74789188ab54ecd78d891eed44e451): click sort button inside column header in builds test ([#6234](https://github.com/quay/quay/issues/6234))
- [b51c1affd](https://github.com/quay/quay/commit/b51c1affdf39ed79c29ac328ac8e6c0d931aa6d7): isolate autoprune user-namespace tests with freshUser fixture ([#6192](https://github.com/quay/quay/issues/6192))
- [2eba2124e](https://github.com/quay/quay/commit/2eba2124e503683fc8f22122301af1c6143938c8): make builds sort test resilient to identical timestamps ([#6164](https://github.com/quay/quay/issues/6164))
- [890dbc440](https://github.com/quay/quay/commit/890dbc44055b4758e33ded001e733c726eaab6e1): remove flaky geo-rep fallback test, add pull to replication test ([#6069](https://github.com/quay/quay/issues/6069))
- [c295f5ac0](https://github.com/quay/quay/commit/c295f5ac0dca4408cd7db09452364380ba50b143): fix flaky geo-rep and LDAP sync Playwright tests ([#6063](https://github.com/quay/quay/issues/6063))
- [acc288860](https://github.com/quay/quay/commit/acc28886090b297eaefd1c602a9514eb1126bdb3): harden flaky Playwright tests for tags ([#5882](https://github.com/quay/quay/issues/5882))
- [8fa6f1cac](https://github.com/quay/quay/commit/8fa6f1cac88eae8004535e37952c447fa36b8139): stabilize flaky Playwright e2e tests ([#5869](https://github.com/quay/quay/issues/5869))
### NO-ISSUE: Fix(Ui)
- [5abc7e73e](https://github.com/quay/quay/commit/5abc7e73efe204852ced26888a54699d605e86dc): crash on tags page for manifests without platform metadata ([#5436](https://github.com/quay/quay/issues/5436))
### NO-ISSUE: Fix(Web)
- [3814bc979](https://github.com/quay/quay/commit/3814bc979c20d1c9cb508ecb77a8f6ac2d980433): add .npmrc setting to preserve resolved URLs in lockfile ([#6424](https://github.com/quay/quay/issues/6424))
- [631822c66](https://github.com/quay/quay/commit/631822c660cef0d580cfcd35f2844d8de9f1c355): improve logo visibility ([#5634](https://github.com/quay/quay/issues/5634))
- [d79bfd129](https://github.com/quay/quay/commit/d79bfd1296e6471ae72b3cfdb1ceae9ca739b82d): add missing react-redux dependency ([#5630](https://github.com/quay/quay/issues/5630))
- [21ae6c3f2](https://github.com/quay/quay/commit/21ae6c3f284818d8986af736f187396618f1c66d): using custom build script ([#5625](https://github.com/quay/quay/issues/5625))
- [a1edcdb6d](https://github.com/quay/quay/commit/a1edcdb6d137fcf5e402c73515645fc3608c6a9a): return IntroducedInLayer to react ui ([#5441](https://github.com/quay/quay/issues/5441))
### NO-ISSUE: Fix(Workers)
- [7fcf5f9f4](https://github.com/quay/quay/commit/7fcf5f9f4f7457f0934184f3df569f59fa2f404a): fix scheduling race and lock TTL in reconciliation worker ([#6181](https://github.com/quay/quay/issues/6181))
### NO-ISSUE: Konflux
- [7afdd61ab](https://github.com/quay/quay/commit/7afdd61ab4f3388b554b977c1b4b93edf21f30bf): upgrade sast-snyk-check-oci-ta ([#5474](https://github.com/quay/quay/issues/5474))
- [ba71a8679](https://github.com/quay/quay/commit/ba71a8679f6b4643a4405b67dd25494c6ee2187e): Add slack-webhook-notification to konflux pipelines ([#5415](https://github.com/quay/quay/issues/5415))
- [330e3e00c](https://github.com/quay/quay/commit/330e3e00cdb2a674a92e84d43bde74fff1706abe): Red Hat Konflux kflux-prd-rh02 update quayio-frontend (QUAYIO-1594) ([#5293](https://github.com/quay/quay/issues/5293))
- [d9c9e4e03](https://github.com/quay/quay/commit/d9c9e4e03b6873171c53a17e172b406f761d6147): Red Hat Konflux kflux-prd-rh02 update quay-py3 ([#5292](https://github.com/quay/quay/issues/5292))
### NO-ISSUE: Refactor(Registry)
- [7c7d18071](https://github.com/quay/quay/commit/7c7d18071794a1e8108b22efab7b12c9b6d86720): encapsulate distribution in internal/oci ([#6161](https://github.com/quay/quay/issues/6161))
### NO-ISSUE: Revert(Data)
- [de6a72f33](https://github.com/quay/quay/commit/de6a72f33ce9bd9c24a4c9bc0611bdad21a28d83): revert push query and tag locking changes ([#6010](https://github.com/quay/quay/issues/6010))
### NO-ISSUE: Secscan
- [41068dd4a](https://github.com/quay/quay/commit/41068dd4a86de92d039a3f595656307ec101711d): securityworker deduplication ([#5447](https://github.com/quay/quay/issues/5447))
### NO-ISSUE: Securityworker
- [089df69e8](https://github.com/quay/quay/commit/089df69e8d9623200b58a6a643c15c6f9adcba54): optimize security scanner indexing queries ([#5424](https://github.com/quay/quay/issues/5424))
### NO-ISSUE: Test
- [de3c1cdb5](https://github.com/quay/quay/commit/de3c1cdb59497547eaa0645700115957162bfaca): integrate API test infrastructure into main Playwright suite ([#5715](https://github.com/quay/quay/issues/5715))
### NO-ISSUE: Test(Api)
- [fe6738bdf](https://github.com/quay/quay/commit/fe6738bdf622397b22a123d91c1c02d418cbc795): port normal user permission boundary API tests to Playwright ([#5750](https://github.com/quay/quay/issues/5750))
- [b3ce34f0c](https://github.com/quay/quay/commit/b3ce34f0ca37231e25d21d349160227c10cbc2c9): port advanced features API tests to Playwright ([#5751](https://github.com/quay/quay/issues/5751))
- [5ce1d2a4d](https://github.com/quay/quay/commit/5ce1d2a4d270bbef451384355d191e0c09763c45): port repository features API tests to Playwright ([#5746](https://github.com/quay/quay/issues/5746))
- [91b298c2b](https://github.com/quay/quay/commit/91b298c2b63a8e0da974a9d592eb3675aaae325e): port readonly superuser role API tests to Playwright ([#5749](https://github.com/quay/quay/issues/5749))
- [d54761d93](https://github.com/quay/quay/commit/d54761d93d4c063ebcd795a2323a8067ba1d1eff): port V2 registry API tests to Playwright ([#5748](https://github.com/quay/quay/issues/5748))
- [3b8ee3384](https://github.com/quay/quay/commit/3b8ee338494f60ec874eaa9c11caff9c3f333b10): port organization and user API tests to Playwright ([#5745](https://github.com/quay/quay/issues/5745))
- [b36352f8b](https://github.com/quay/quay/commit/b36352f8b303c8f0b10a45d1cd34cc519924d515): port superuser-exclusive API tests to Playwright ([#5747](https://github.com/quay/quay/issues/5747))
- [4df1321e0](https://github.com/quay/quay/commit/4df1321e093638bb1901752d34e9a86cbc1a39bd): port immutability policy API tests to Playwright ([#5743](https://github.com/quay/quay/issues/5743))
- [079aca6e5](https://github.com/quay/quay/commit/079aca6e566618411e298720f81fdf4de1fe66f9): port repository API tests to Playwright ([#5744](https://github.com/quay/quay/issues/5744))
### NO-ISSUE: Test(Auth)
- [c25b5b7fc](https://github.com/quay/quay/commit/c25b5b7fc5c4e52f8d971a3cbc57b041dfb93575): add LDAP team sync Playwright E2E tests ([#5871](https://github.com/quay/quay/issues/5871))
- [e8a89502b](https://github.com/quay/quay/commit/e8a89502ba2bb192ac71ce122caaaa09d65072ee): add LDAP authentication phase to Playwright E2E tests ([#5854](https://github.com/quay/quay/issues/5854))
- [c3d43a885](https://github.com/quay/quay/commit/c3d43a88594917dd5df212c5386ef1f07347b6fc): add Keycloak OIDC testing infrastructure, port Cypress OIDC tests to Playwright ([#5473](https://github.com/quay/quay/issues/5473))
### NO-ISSUE: Test(E2e)
- [74851b9b0](https://github.com/quay/quay/commit/74851b9b0518cc09e433a21932c4629e31911773): migrate repository-details.cy.ts to Playwright ([#5514](https://github.com/quay/quay/issues/5514))
- [713b27b8b](https://github.com/quay/quay/commit/713b27b8b4e3d6a8776c2a4178238be0178a0619): migrate tags-expanded-view and tags-signatures from Cypress to Playwright ([#5170](https://github.com/quay/quay/issues/5170))
- [909fe33dd](https://github.com/quay/quay/commit/909fe33dd52e388346625762f5cacce57e2dd29d): migrate manage-team-members from Cypress to Playwright ([#5161](https://github.com/quay/quay/issues/5161))
- [6110a37c3](https://github.com/quay/quay/commit/6110a37c340ac9336f5915f088e7f1c097b00c7e): migrate superuser-org-actions from cy to pw ([#5156](https://github.com/quay/quay/issues/5156))
### NO-ISSUE: Test(Mailpit)
- [b5423793d](https://github.com/quay/quay/commit/b5423793d6a9febaac34bc615624a118c26f0275): override api url ([#6118](https://github.com/quay/quay/issues/6118))
### NO-ISSUE: Test(Playwright)
- [06e096f78](https://github.com/quay/quay/commit/06e096f788158c2ac3f8fdb9bc5a04f9c17f7e49): enforce required usage tags ([#6455](https://github.com/quay/quay/issues/6455))
- [46889377b](https://github.com/quay/quay/commit/46889377b2071789fb2beff5f49e27f05f9eea29): replace podman image helpers ([#6267](https://github.com/quay/quay/issues/6267))
- [220d863ba](https://github.com/quay/quay/commit/220d863baa0248e92e92da6a482eebc491e62785): add API endpoint coverage gap tests ([#5832](https://github.com/quay/quay/issues/5832))
- [63f125e50](https://github.com/quay/quay/commit/63f125e5026c59bf363c09a6d78ba75dfb157a7f): port repository-visibility.cy.ts to Playwright ([#5789](https://github.com/quay/quay/issues/5789))
- [26b634300](https://github.com/quay/quay/commit/26b634300cb9a782a73489aaf58606a5ee308eb6): port footer.cy.ts to Playwright ([#5788](https://github.com/quay/quay/issues/5788))
### NO-ISSUE: Test(Web)
- [9d717c172](https://github.com/quay/quay/commit/9d717c172bd72da9d5806d90934355faa6603595): migrate marketplace Cypress tests to Playwright ([#5997](https://github.com/quay/quay/issues/5997))
- [b679f4852](https://github.com/quay/quay/commit/b679f485254c79451418f2036eead0c389a057b2): partial migration of superuser-build-logs Cypress tests to Playwright ([#5993](https://github.com/quay/quay/issues/5993))
- [aca6e0cdd](https://github.com/quay/quay/commit/aca6e0cdde978453026fe9dc148b0e3a2ad84b43): add Playwright e2e tests for full React UI coverage ([#5812](https://github.com/quay/quay/issues/5812))
- [262b4e131](https://github.com/quay/quay/commit/262b4e1310708025e9b28c57dc0dd780f5a31c65): add Phase 7 unit tests for components with logic ([#5811](https://github.com/quay/quay/issues/5811))
- [ec0d32181](https://github.com/quay/quay/commit/ec0d321813129f913cda6f4ee4e23a8f1b3daada): migrate Phase 1 UI e2e tests from Cypress to Playwright ([#5807](https://github.com/quay/quay/issues/5807))
- [2b01704c7](https://github.com/quay/quay/commit/2b01704c74db7a128193907f664a70d103ad9fa4): migrate teams-and-membership Cypress tests to Playwright ([#5819](https://github.com/quay/quay/issues/5819))
- [5c13cf153](https://github.com/quay/quay/commit/5c13cf1539588be5399c6369c92baf0bfb75fa47): add Phase 6 unit tests for React Query hooks ([#5797](https://github.com/quay/quay/issues/5797))
- [545cbcbeb](https://github.com/quay/quay/commit/545cbcbeb99c4b7f5b53af5dc0633f249ccdf902): add Phase 5 unit tests for API resource layer ([#5794](https://github.com/quay/quay/issues/5794))
- [029735572](https://github.com/quay/quay/commit/0297355723158e032e7209cbe2b92a0a6e804442): migrate tag-details e2e tests from Cypress to Playwright ([#5799](https://github.com/quay/quay/issues/5799))
- [7097fd003](https://github.com/quay/quay/commit/7097fd003566e76aa2bce49beee2f1651830a567): add Phase 4 unit tests for complex hooks ([#5762](https://github.com/quay/quay/issues/5762))
- [46c3815dd](https://github.com/quay/quay/commit/46c3815dd90b3955fc6bf3d9bb8af3e76053480b): add Phase 3 unit tests for UIContext and ThemeContext ([#5753](https://github.com/quay/quay/issues/5753))
- [1f305524f](https://github.com/quay/quay/commit/1f305524f3437f5150b8f0b733c7bcacb9bebdbb): add Phase 2 unit tests for error handling and cookie utils ([#5752](https://github.com/quay/quay/issues/5752))
- [8eeb7e750](https://github.com/quay/quay/commit/8eeb7e7500eca839dca7a971ab4a86e18c757b2f): introduce Vitest unit testing framework ([#5735](https://github.com/quay/quay/issues/5735))
### NO-ISSUE: Tests
- [df7e1d60d](https://github.com/quay/quay/commit/df7e1d60d64fe0cc47ed639e8396eb4895d97522): fix quay_adapter ([#5417](https://github.com/quay/quay/issues/5417))
### PROJQUAY-10168: Fix(Security)
- [25389b7e9](https://github.com/quay/quay/commit/25389b7e98a2acb1d5de3eaf9a16ce25e50cad3a): harden Dockerfile with DROP ALL alignment ([#5088](https://github.com/quay/quay/issues/5088))
### PROJQUAY-10273: Fix(Web)
- [6ca56577e](https://github.com/quay/quay/commit/6ca56577eac8e28162e0a7e515c85d75b216d8d5): add Docker Configuration tab to robot account credentials modal ([#5288](https://github.com/quay/quay/issues/5288))
### PROJQUAY-10282: Feat(Endpoints)
- [57972f33c](https://github.com/quay/quay/commit/57972f33c873b52c22a31c79730b61af3566e07f): add mirroring metrics ([#4399](https://github.com/quay/quay/issues/4399))
### PROJQUAY-10315: Fix(Proxy-Cache)
- [43b8c0541](https://github.com/quay/quay/commit/43b8c0541d3ffa0c2dde947b0d176fd71adc8377): verify blob exists in storage before serving ([#5877](https://github.com/quay/quay/issues/5877))
### PROJQUAY-10419: Deps
- [6bea7172f](https://github.com/quay/quay/commit/6bea7172fa45b693a6b407f02d305dc5fde4645f): Update lodash to version 4.17.23  ([#5135](https://github.com/quay/quay/issues/5135))
### PROJQUAY-10499: Fix(Data)
- [90773b239](https://github.com/quay/quay/commit/90773b2390c3f8ee7713d5732a3270dae1862191): prevent GC from deleting immutable tags with expiration ([#5368](https://github.com/quay/quay/issues/5368))
### PROJQUAY-10500: Fix(Web)
- [4ed04f39a](https://github.com/quay/quay/commit/4ed04f39aa985179fdc0afa52f9f0db98bce9890): prevent infinite loop crash when editing labels on tags ([#5449](https://github.com/quay/quay/issues/5449))
### PROJQUAY-10503: Feat(Web)
- [08f858665](https://github.com/quay/quay/commit/08f8586653fdf52e37caff6e1a505de2f32d7bcd): add bulk remove immutability action for tags ([#5448](https://github.com/quay/quay/issues/5448))
### PROJQUAY-10504: Fix(V2)
- [318f2ecdd](https://github.com/quay/quay/commit/318f2ecdd41805a0f46c2d6e39ccbaef3185a6b2): block manifest deletion by digest when tags are immutable ([#5193](https://github.com/quay/quay/issues/5193))
### PROJQUAY-10506: Deps
- [505cb9817](https://github.com/quay/quay/commit/505cb981748f7779480b0f06201c92b26bc8b438): upgrade of Authlib to 1.6.6 [master]  ([#5289](https://github.com/quay/quay/issues/5289))
### PROJQUAY-10508: Fix(Autoprune)
- [fd2de35f5](https://github.com/quay/quay/commit/fd2de35f5350165b1eb522eaf75c5a450d2ceed3): handle immutable tags gracefully in prune_tags ([#5464](https://github.com/quay/quay/issues/5464))
### PROJQUAY-10510: Fix(Auth)
- [a56c75df4](https://github.com/quay/quay/commit/a56c75df4e9f734ab7d19db4b77ce34a79546808): OIDCUsers.has_password_set returns False to bypass fresh-login check ([#5961](https://github.com/quay/quay/issues/5961))
### PROJQUAY-10524: Feat(Web)
- [4142e866d](https://github.com/quay/quay/commit/4142e866d966ea11b15864ae9e57a8fe2515aba2): add copy to clipboard buttons ([#5026](https://github.com/quay/quay/issues/5026))
### PROJQUAY-10551: Chore(Deps)
- [cf8d038b2](https://github.com/quay/quay/commit/cf8d038b2fad4669e6d78fdddbc7687dcc81b224): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5117](https://github.com/quay/quay/issues/5117))
### PROJQUAY-10573: Fix(Api)
- [0e88c5ec5](https://github.com/quay/quay/commit/0e88c5ec57807e45d3e4bace52ebc60ab07cea0b): mitigate ReDoS in immutability policy regex patterns ([#5386](https://github.com/quay/quay/issues/5386))
### PROJQUAY-10573: Fix(Data)
- [b54c55ac0](https://github.com/quay/quay/commit/b54c55ac02aaec80c927c0e9a7f80ea5b620e315): Revert use RE2 engine for immutability policy regex to prevent ReDoS ([#5212](https://github.com/quay/quay/issues/5212))
- [9c3e7d89b](https://github.com/quay/quay/commit/9c3e7d89b94e4c2d1b99f2aa0692a8012737e766): use RE2 engine for immutability policy regex to prevent ReDoS ([#5085](https://github.com/quay/quay/issues/5085))
### PROJQUAY-10574: Fix(Ui)
- [9d20e81a7](https://github.com/quay/quay/commit/9d20e81a75823bf7b69d0b168fc85a15ed3a4465): use string-based tab IDs in Settings ([#5190](https://github.com/quay/quay/issues/5190))
### PROJQUAY-10575: Fix(Mirror)
- [8db2fc298](https://github.com/quay/quay/commit/8db2fc2980e050b1d0cee16985164912ef6b6c64): fix cancel mirror log showing null and Not applicable ([#5916](https://github.com/quay/quay/issues/5916))
### PROJQUAY-10586: Fix(Splunk)
- [e94f749f0](https://github.com/quay/quay/commit/e94f749f0d1bf17f2905849107cf4596d9e0c604): datetime serialization in audit logs ([#5211](https://github.com/quay/quay/issues/5211))
### PROJQUAY-10588: Feat(Db)
- [1cbf77415](https://github.com/quay/quay/commit/1cbf7741573f3c0b9535d6e180d0683de36d183d): add OrganizationContactEmail table and migration ([#5277](https://github.com/quay/quay/issues/5277))
### PROJQUAY-10605: Fix(Web)
- [d0de3c8e4](https://github.com/quay/quay/commit/d0de3c8e412d2f36bc59c61016162fbe8911fdfc): strip duplicate namespace from Usage Logs Repository column ([#5729](https://github.com/quay/quay/issues/5729))
### PROJQUAY-10615: Feat(Config)
- [91d4f014b](https://github.com/quay/quay/commit/91d4f014b3f5ae16dbb6d350eee450a87349a37e): add Go config parser and offline validator ([#5105](https://github.com/quay/quay/issues/5105))
### PROJQUAY-10625: Fix(Nginx)
- [d2d3c2d6a](https://github.com/quay/quay/commit/d2d3c2d6aa90a7f109ba39d200c4624edab00841): catch all react rewrite ([#5163](https://github.com/quay/quay/issues/5163))
### PROJQUAY-10636: Feat(Cmd)
- [f6d5bb399](https://github.com/quay/quay/commit/f6d5bb39930ebcd60eb54bd8f9d8fd1d75f2d568): add quay serve/install commands ([#5693](https://github.com/quay/quay/issues/5693))
### PROJQUAY-10642: Fix(Metrics)
- [a829aa88f](https://github.com/quay/quay/commit/a829aa88fa4855f24c16ab9c646bdd367dc4d6b5): PullMetricsBuilderModule truthiness causing silent pull tracking failure ([#5444](https://github.com/quay/quay/issues/5444))
### PROJQUAY-10652: Deps
- [ca71c5e28](https://github.com/quay/quay/commit/ca71c5e2892ab515946a637f186f02c9ecb4497d): upgrade of minimatch to 3.1.5 [master]  ([#5205](https://github.com/quay/quay/issues/5205))
### PROJQUAY-10656: Fix
- [8c0d6e462](https://github.com/quay/quay/commit/8c0d6e462ea3b352c3602c160c432d3347bd2c03): preserve site-packages in PYTHONPATH for alembic migrations ([#5158](https://github.com/quay/quay/issues/5158))
### PROJQUAY-10664: Fix
- [9b9224f73](https://github.com/quay/quay/commit/9b9224f730081b81c64c3e9c53262ddd78d68e92): add checks to export action logs callback URL ([#5655](https://github.com/quay/quay/issues/5655))
### PROJQUAY-10665: Fix(Data)
- [07031a78d](https://github.com/quay/quay/commit/07031a78d29bc3e4ea75c77b21f958de12bd4344): remove unbounded user cache in Splunk log mapper ([#5189](https://github.com/quay/quay/issues/5189))
### PROJQUAY-10668: Fix(Permissions)
- [130789520](https://github.com/quay/quay/commit/13078952081c9f8fdc952d53fc250b2e38134aeb): add batch team permission checking ([#4999](https://github.com/quay/quay/issues/4999))
### PROJQUAY-10673: Fix(Ui)
- [aaafb6e0a](https://github.com/quay/quay/commit/aaafb6e0a40d26617543b0ffa891d5a8244ae3cf): enforce mutual exclusion between Org Mirror, Proxy Cache, and Immutability tabs ([#5352](https://github.com/quay/quay/issues/5352))
### PROJQUAY-10674: Fix(Web)
- [e6aa0da38](https://github.com/quay/quay/commit/e6aa0da382f353ae85ce4d1f8c46602dc788db07): add org_mirror events to Usage Logs chart ([#5219](https://github.com/quay/quay/issues/5219))
### PROJQUAY-10675: Fix(Orgmirror)
- [fcfe80fc3](https://github.com/quay/quay/commit/fcfe80fc39a3f570e70541a8c5e236b72dca2d64): omit public param when authenticated ([#5269](https://github.com/quay/quay/issues/5269))
### PROJQUAY-10683: Chore(Deps)
- [f4bf07ecf](https://github.com/quay/quay/commit/f4bf07ecfaa89e2027cbff9ac5ddd2970d34730a): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5248](https://github.com/quay/quay/issues/5248))
### PROJQUAY-10691: Fix(Data)
- [23021e08b](https://github.com/quay/quay/commit/23021e08b32e01216361b5301afb966734f62554): replace N+1 query with batch SELECT+INSERT in sync_discovered_repos ([#5228](https://github.com/quay/quay/issues/5228))
### PROJQUAY-10738: Fix(Web)
- [d74da95e1](https://github.com/quay/quay/commit/d74da95e15f5ab26ddb245d3c9b4978d8483965f): persist org mirror setup mode across tab switches ([#5303](https://github.com/quay/quay/issues/5303))
### PROJQUAY-10739: Fix(Web)
- [2d17c20f1](https://github.com/quay/quay/commit/2d17c20f1724b29d136a9fe91fdebcdc02ab71d6): replace datetime-local with DatePicker+TimePicker ([#5270](https://github.com/quay/quay/issues/5270))
### PROJQUAY-10779: Fix(Web)
- [e588f1e60](https://github.com/quay/quay/commit/e588f1e6089c3aad9dfa2da01abb82f742dda898): add missing change_tag_immutability log description ([#5244](https://github.com/quay/quay/issues/5244))
### PROJQUAY-10788: Fix(Conf)
- [91bd2a7f7](https://github.com/quay/quay/commit/91bd2a7f70b5740b3dc59e95a0c2c5e1d3de5fd7): use PYTHONPATH env var in supervisord config ([#5239](https://github.com/quay/quay/issues/5239))
### PROJQUAY-10789: Fix(Web)
- [0467c4490](https://github.com/quay/quay/commit/0467c449068b209b8a79f09a38f84f8b9c2b9234): use local time in formatDateForInput ([#5256](https://github.com/quay/quay/issues/5256))
### PROJQUAY-10798: Fix
- [52cf57f9e](https://github.com/quay/quay/commit/52cf57f9e51dbfa4d00722741a3378640de289d5): prevent infinite loop when cancelling org mirror sync ([#5626](https://github.com/quay/quay/issues/5626))
### PROJQUAY-10800: Fix(Log)
- [26bb4d06e](https://github.com/quay/quay/commit/26bb4d06ef5aa21e1e9b117de507729edde41a14): make Splunk HEC search_token optional with graceful UI degradation ([#5286](https://github.com/quay/quay/issues/5286))
### PROJQUAY-10819: Fix(Orgmirror)
- [94911c392](https://github.com/quay/quay/commit/94911c3923440eeb6e52326a5f52a57a8e20edce): use Link header for Harbor pagination ([#5308](https://github.com/quay/quay/issues/5308))
### PROJQUAY-10820: Feat(Org-Mirror)
- [e28879e35](https://github.com/quay/quay/commit/e28879e353b12083ee053f3d54b2943f2575e484): mark repos as Skipped when source is deleted or filtered out ([#5543](https://github.com/quay/quay/issues/5543))
### PROJQUAY-10824: Fix(Orgmirror)
- [ea83fa01e](https://github.com/quay/quay/commit/ea83fa01e2cf1e81770b774430447c8c5e07fdf8): enforce mutual exclusion between org mirror and repo-level features ([#5320](https://github.com/quay/quay/issues/5320))
### PROJQUAY-10827: Fix(Data)
- [f066dd096](https://github.com/quay/quay/commit/f066dd096505a4fe6f6fe2a4d77b628b1d0b7aa5): invoke immutable label handler during manifest push ([#5350](https://github.com/quay/quay/issues/5350))
### PROJQUAY-10835: Fix(Permissions)
- [8b060e6e1](https://github.com/quay/quay/commit/8b060e6e1c9347be7822d58daf83a243ae0943d0): allow global readonly superusers to read org mirror config ([#5345](https://github.com/quay/quay/issues/5345))
### PROJQUAY-10837: Fix(Ui)
- [bcf5eb82e](https://github.com/quay/quay/commit/bcf5eb82e1f477ad22c4f71345afd687d134eef7): disable tag expiration editing for non-NORMAL repositories ([#5419](https://github.com/quay/quay/issues/5419))
### PROJQUAY-10844: Fix(Ui)
- [174585a00](https://github.com/quay/quay/commit/174585a00325f4e694a829a679e3aba41bc83229): team members pagination disabled with >20 members ([#5422](https://github.com/quay/quay/issues/5422))
### PROJQUAY-10845: Fix
- [d89597f4d](https://github.com/quay/quay/commit/d89597f4def068d665b0c9d8e1d363dbf343b848): invalid detection of artifacts and OCI images ([#5331](https://github.com/quay/quay/issues/5331))
### PROJQUAY-10845: Secscan
- [975ade4af](https://github.com/quay/quay/commit/975ade4afb9d8da065ab1e39a28b8cf1d3361bb4): Skip sending artifact images for scanning ([#5316](https://github.com/quay/quay/issues/5316))
### PROJQUAY-10846: Fix(Repomirror)
- [23978b2d6](https://github.com/quay/quay/commit/23978b2d66d16456ca5ced32a788eefa43733940): require FEATURE_SPARSE_INDEX for sparse manifest list push ([#5339](https://github.com/quay/quay/issues/5339))
### PROJQUAY-10848: Fix(Mirror)
- [5387702ce](https://github.com/quay/quay/commit/5387702ceb721614d1a915124c26cbd70d913cfa): add size limits on manifest lists during architecture filtering ([#5340](https://github.com/quay/quay/issues/5340))
### PROJQUAY-10849: Fix(Mirror)
- [d467e3462](https://github.com/quay/quay/commit/d467e3462fb2a343780fcfa8dabf1f951c27aa4a): remove credentials from mirror worker logs ([#5341](https://github.com/quay/quay/issues/5341))
### PROJQUAY-10850: Fix(Web)
- [722b507c5](https://github.com/quay/quay/commit/722b507c5e0ec6fe2b0888bad06391863f2bd8de): disable bulk delete actions when all selected tags are immutable ([#5344](https://github.com/quay/quay/issues/5344))
### PROJQUAY-10855: Deps
- [c45d1ea03](https://github.com/quay/quay/commit/c45d1ea032f0a60d5c6f28832976f27e31d4f5a0): upgrade of Authlib to 1.6.7 ([#5324](https://github.com/quay/quay/issues/5324))
### PROJQUAY-10860: Fix(Data)
- [b15e675d1](https://github.com/quay/quay/commit/b15e675d1c1558fa45fada07dda70510703ca561): add audit logs for policy-driven tag immutability ([#5365](https://github.com/quay/quay/issues/5365))
### PROJQUAY-10863: Fix(Web)
- [626062b3f](https://github.com/quay/quay/commit/626062b3f0053c10f5eede163806b12b345e1537): remove misleading "Retries Remaining" from org mirroring status ([#5480](https://github.com/quay/quay/issues/5480))
### PROJQUAY-10865: Fix(Orgmirror)
- [615c65625](https://github.com/quay/quay/commit/615c65625967dbedf23e333a1b5732ede1e2fee6): respect no_proxy for all adapter requests ([#5400](https://github.com/quay/quay/issues/5400))
- [ef880344e](https://github.com/quay/quay/commit/ef880344eeeeb23d954d9ef16b1855fd1bd5c2fe): pass no_proxy config to requests proxies dict ([#5346](https://github.com/quay/quay/issues/5346))
### PROJQUAY-10877: Fix(Mirror)
- [cc52dda27](https://github.com/quay/quay/commit/cc52dda274ccffc4e4fb2db35082b6735f8c804e): fallback to page-size heuristic when Harbor Link header is stripped ([#5398](https://github.com/quay/quay/issues/5398))
### PROJQUAY-10878: Fix(Orgmirror)
- [10b28346b](https://github.com/quay/quay/commit/10b28346b128fb702c52497c89c90703f2ea3bbe): make MAX_DISCOVERY_DURATION configurable ([#5443](https://github.com/quay/quay/issues/5443))
### PROJQUAY-10883: Fix(Ui)
- [176fcd7bc](https://github.com/quay/quay/commit/176fcd7bcfc1bd496a0806cd8d9ba6e1f5f84c5a): default robot permission dropdown to None ([#5416](https://github.com/quay/quay/issues/5416))
### PROJQUAY-10884: Feat(Web)
- [24ed643a6](https://github.com/quay/quay/commit/24ed643a6003cfb8ed899df3bd4dd1747813699a): migrate PatternFly v5 to v6 ([#5537](https://github.com/quay/quay/issues/5537))
### PROJQUAY-10885: Fix(Data)
- [31453ed1c](https://github.com/quay/quay/commit/31453ed1c3009dc8528001554f30363f31cfcc45): use fullmatch() for immutability tag pattern matching ([#5438](https://github.com/quay/quay/issues/5438))
### PROJQUAY-10908: Feat(Profiling)
- [11b20c9e5](https://github.com/quay/quay/commit/11b20c9e5a73660fb9072a33bafb32cb292e8df1): add optional Pyroscope profiling ([#5196](https://github.com/quay/quay/issues/5196))
### PROJQUAY-10909: Gc
- [4c40e066a](https://github.com/quay/quay/commit/4c40e066aa2d0ea30be49d206a24b4858775c80d): Fix race conditions in proxy cache and GC code ([#5390](https://github.com/quay/quay/issues/5390))
### PROJQUAY-10915: Deps
- [66987d9e1](https://github.com/quay/quay/commit/66987d9e119eb354ea979559d374f0ce0165e276): upgrade of PyJWT to 2.12.0 [master] ([#5535](https://github.com/quay/quay/issues/5535))
### PROJQUAY-10921: Fix(Mirror)
- [7193e615f](https://github.com/quay/quay/commit/7193e615f4917181034627385ff576fbca7b6e71): architecture filter not applying to single-arch tags ([#5395](https://github.com/quay/quay/issues/5395))
### PROJQUAY-10922: Fix
- [8c8a9c0b8](https://github.com/quay/quay/commit/8c8a9c0b85087b2d072a05ae5f9afd11e6baa8f2): block architecture filter when FEATURE_SPARSE_INDEX is disabled ([#5392](https://github.com/quay/quay/issues/5392))
### PROJQUAY-10923: Fix(Api)
- [c20a4595e](https://github.com/quay/quay/commit/c20a4595e56a041b3a3f2dfd67b660842dc80f29): detect sparse manifests for mirrored repos ([#5393](https://github.com/quay/quay/issues/5393))
### PROJQUAY-10931: Fix(Ui)
- [419979d20](https://github.com/quay/quay/commit/419979d20058a32215cff9f71eaf9cd1722314af): allow selecting None in robot wizard permission dropdown ([#5687](https://github.com/quay/quay/issues/5687))
### PROJQUAY-10932: Fix(Web)
- [93ae900ad](https://github.com/quay/quay/commit/93ae900adf2de37ec4a3195cb5320acf2d5f681a): skip email validation when FEATURE_MAILING is disabled ([#5453](https://github.com/quay/quay/issues/5453))
### PROJQUAY-10933: Fix(Orgmirror)
- [93c1e4518](https://github.com/quay/quay/commit/93c1e45187f307a896cb3490a18c62aa21c10276): verify connection fails for Quay user namespaces ([#5406](https://github.com/quay/quay/issues/5406))
### PROJQUAY-10934: Api
- [7c835bb4d](https://github.com/quay/quay/commit/7c835bb4df5df1e80840145371f17312463427d5): Invalidate repository cache on repo deletion ([#5403](https://github.com/quay/quay/issues/5403))
### PROJQUAY-10946: Chore(Deps)
- [85bc9b6a3](https://github.com/quay/quay/commit/85bc9b6a3d9a13f003d3281092b19120ea6a6cef): bump authlib from 1.6.7 to 1.6.9 ([#5427](https://github.com/quay/quay/issues/5427))
### PROJQUAY-10956: Fix(Orgmirror)
- [4fbc68fc1](https://github.com/quay/quay/commit/4fbc68fc115ff532b34dfdf39f0821418918f763): show repo sync status counts instead of misleading overall state ([#5442](https://github.com/quay/quay/issues/5442))
### PROJQUAY-10961: Fix(Orgmirror)
- [0540454d0](https://github.com/quay/quay/commit/0540454d00de610c96dcb1c48a540ab875d977a1): improve sync failure logging and credential management ([#5440](https://github.com/quay/quay/issues/5440))
### PROJQUAY-10978: Fix(Api)
- [d74b60a9b](https://github.com/quay/quay/commit/d74b60a9b50f5725ef680e8cdc56d80ec4eb6625): enforce mutual exclusion between proxy cache and org mirror ([#5454](https://github.com/quay/quay/issues/5454))
### PROJQUAY-10982: Fix(Data)
- [c1a3fc7a6](https://github.com/quay/quay/commit/c1a3fc7a629953a5f37b95edcd1080c086656ab7): exclude deleted repos from org mirror validation ([#5736](https://github.com/quay/quay/issues/5736))
### PROJQUAY-10983: Fix(Web)
- [fd85a1d09](https://github.com/quay/quay/commit/fd85a1d09a0292b308b20b921998dee9681b406e): add isRequired indicator to Robot User field in mirror config ([#5728](https://github.com/quay/quay/issues/5728))
### PROJQUAY-10999: Chore
- [3f2fba1ab](https://github.com/quay/quay/commit/3f2fba1ab5f93d0b6bfeba93e437fabb68d97237): fix CVE-2026-30922 in pyasn1 ([#5515](https://github.com/quay/quay/issues/5515))
### PROJQUAY-11025: Fix(Web)
- [f504564fb](https://github.com/quay/quay/commit/f504564fb8a479af40dfcd924605eaf0e65294f9): use distinct labels for NEVER_RUN and SYNC_NOW org mirror repo statuses ([#5470](https://github.com/quay/quay/issues/5470))
### PROJQUAY-11026: Fix(Ui,Api)
- [831cc5f8b](https://github.com/quay/quay/commit/831cc5f8b4899c6a9d01451017a88bf8ec67b303): disable Sync Now button while repos are actively syncing ([#5528](https://github.com/quay/quay/issues/5528))
### PROJQUAY-11027: Fix(Mirror)
- [9eb42cf21](https://github.com/quay/quay/commit/9eb42cf213e8592d6ef39fb5a0956de5dcdf59f1): schedule cancelled repos as SYNC_NOW on next cycle ([#5818](https://github.com/quay/quay/issues/5818))
### PROJQUAY-11028: Fix(Ui)
- [3877500c4](https://github.com/quay/quay/commit/3877500c4d6caca328d6f4d7899411d3ac88c66c): show Organization state tab when IMMUTABLE_TAGS is disabled ([#5475](https://github.com/quay/quay/issues/5475))
### PROJQUAY-11077: Nginx
- [e14a4126e](https://github.com/quay/quay/commit/e14a4126e6c3bfa4c8fc70b633d3d536a182b762): Fix incorrect mapping of hostnames when non-standard ports are used ([#5477](https://github.com/quay/quay/issues/5477))
### PROJQUAY-11079: Fix(Web)
- [3920d8b42](https://github.com/quay/quay/commit/3920d8b42a3edebf7ad370e4707c8f175a0f7ad4): add 10 missing log kinds to usage logs chart ([#5739](https://github.com/quay/quay/issues/5739))
### PROJQUAY-11080: Fix(Ui)
- [82eca383c](https://github.com/quay/quay/commit/82eca383c5d89ee17be692afb998855e92fb013c): show state tab when PROXY_CACHE/ORG_MIRROR disabled ([#5519](https://github.com/quay/quay/issues/5519))
### PROJQUAY-11086: Deps
- [c4f53776f](https://github.com/quay/quay/commit/c4f53776fcc135a60e6ea2d2f2e87637c6c72a42): updated immutable version to 5.1.5 ([#5645](https://github.com/quay/quay/issues/5645))
### PROJQUAY-11119: Fix(Web)
- [447f33120](https://github.com/quay/quay/commit/447f33120c06da3bebaf9951944dc5107219b1a1): proxy cache config blocked when FEATURE_IMMUTABLE_TAGS disabled ([#5615](https://github.com/quay/quay/issues/5615))
### PROJQUAY-11158: Fix(Web)
- [772cbee81](https://github.com/quay/quay/commit/772cbee810d174bc5763b2f0b88c428496902ce5): restore Auto-Prune Policies tab for user namespace orgs ([#5606](https://github.com/quay/quay/issues/5606))
### PROJQUAY-11161: Fix(Mirror)
- [1b0fad147](https://github.com/quay/quay/commit/1b0fad1477ed3428ee8f4cd07fef10f9e4c9271f): Add allowed_hosts parameter to registry adapter ([#5624](https://github.com/quay/quay/issues/5624))
### PROJQUAY-11174: Fix(Auth)
- [a13ab5dd4](https://github.com/quay/quay/commit/a13ab5dd46278d3a040a006f89daccd154fa92d4): accept RFC 9068 at+jwt tokens in is_jwt routing ([#5534](https://github.com/quay/quay/issues/5534))
### PROJQUAY-11190: Fix(Data)
- [e9560e52d](https://github.com/quay/quay/commit/e9560e52d985a9ed40130a5c354facb32c6e8b3b): prevent RCE via unsafe pickle deserialization ([#5704](https://github.com/quay/quay/issues/5704))
### PROJQUAY-11191: Fix(Proxy)
- [6a72835b7](https://github.com/quay/quay/commit/6a72835b74f4cf8b325052e6a61f4b56c852c097): prevent SSRF in proxy cache upstream registry configuration ([#6058](https://github.com/quay/quay/issues/6058))
### PROJQUAY-11209: Deps
- [75bc78e6d](https://github.com/quay/quay/commit/75bc78e6d3ceec4a96a4d19e5c9ecdcfe3c5190f): updated svgo package to 4.0.1 ([#5677](https://github.com/quay/quay/issues/5677))
### PROJQUAY-11217: Fix(Ui)
- [9f6ce467d](https://github.com/quay/quay/commit/9f6ce467de002124a1960323e8447931f5b29125): show empty state instead of spinner when repository search has no results ([#5927](https://github.com/quay/quay/issues/5927))
### PROJQUAY-11218: Fix(Ui)
- [812b7c274](https://github.com/quay/quay/commit/812b7c2741b15acdace0f82c5a5b960b4a218319): permission dropdowns navigate away in Firefox ([#5690](https://github.com/quay/quay/issues/5690))
### PROJQUAY-11219: Fix(Web)
- [2b0175a13](https://github.com/quay/quay/commit/2b0175a13280ec5ad06ef36452a2013f8af972c8): isolate search state in robot account wizard  ([#5684](https://github.com/quay/quay/issues/5684))
### PROJQUAY-11235: Fix(Templates)
- [4ffce8610](https://github.com/quay/quay/commit/4ffce8610c37bb61a63ed47560622dff3f5d874f): remove hardcoded external CDN references ([#6057](https://github.com/quay/quay/issues/6057))
### PROJQUAY-11257: Fix(Web)
- [285e680c3](https://github.com/quay/quay/commit/285e680c399e70bd02eb0aadccff61b123b23d2f): use PatternFly background token instead of hardcoded dark color ([#5707](https://github.com/quay/quay/issues/5707))
### PROJQUAY-11260: Deps
- [1a013935a](https://github.com/quay/quay/commit/1a013935af80b349bb96332211672ce09c2c478f): Bump pgx to v5 [master] ([#5697](https://github.com/quay/quay/issues/5697))
### PROJQUAY-11288: Fix(Nginx)
- [459d2dfa3](https://github.com/quay/quay/commit/459d2dfa358056e112476b475d648d0297279a14): return 502 instead of 404 when backend is unreachable ([#5911](https://github.com/quay/quay/issues/5911))
### PROJQUAY-11314: Fix(Config)
- [7e65309d0](https://github.com/quay/quay/commit/7e65309d0669cf6dad7cb86766991b59ba4f14c6): reject single-label hostnames in config validation ([#5863](https://github.com/quay/quay/issues/5863))
### PROJQUAY-11319: Api
- [cf0c4b0f6](https://github.com/quay/quay/commit/cf0c4b0f613b8bd1965a3d3b724a41a5e27cfcbb): Fix improper generation of history on multilayer images ([#5724](https://github.com/quay/quay/issues/5724))
### PROJQUAY-11331: Fix(Config-Tool)
- [bcb6cd389](https://github.com/quay/quay/commit/bcb6cd3890346e15a17681da9f54527a187aa167): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5766](https://github.com/quay/quay/issues/5766))
### PROJQUAY-11345: Chore(Deps)
- [a1aa5f868](https://github.com/quay/quay/commit/a1aa5f86850adc3e44da69b75fd3f05148f3b9b5): Bump pillow and follow-redirects ([#5964](https://github.com/quay/quay/issues/5964))
### PROJQUAY-11347: Fix(Mirroring)
- [d23a9612e](https://github.com/quay/quay/commit/d23a9612e838fdda1330e0f93e21412145c8c3e8): prevent credential wipe on mirror config update ([#5861](https://github.com/quay/quay/issues/5861))
### PROJQUAY-11351: Fix(Web)
- [cc271e63d](https://github.com/quay/quay/commit/cc271e63df62e6e645b156dfd6bd42361366aa44): sort tag date columns chronologically instead of lexicographically ([#5860](https://github.com/quay/quay/issues/5860))
### PROJQUAY-11359: Feat(Claude)
- [e853c613e](https://github.com/quay/quay/commit/e853c613e1f24494b1b680d65dbfc23320a716b9): add cluster-provision skill for ephemeral OpenShift clusters ([#5816](https://github.com/quay/quay/issues/5816))
### PROJQUAY-11373: Ci(Workflows)
- [89667d1be](https://github.com/quay/quay/commit/89667d1be39cd216f5b8e28595c2eec089992d9c): add agent PR metrics for DevLake ([#5963](https://github.com/quay/quay/issues/5963))
### PROJQUAY-11382: Fix(Org-Mirror)
- [0fb2e4968](https://github.com/quay/quay/commit/0fb2e4968b7011423719ec2b5e4ce91b27f3f423): reset repository state when deleting org mirror config ([#5805](https://github.com/quay/quay/issues/5805))
### PROJQUAY-11393: Test(V2)
- [69cc4dc21](https://github.com/quay/quay/commit/69cc4dc21d8851c228342044f3942d88dbe73a88): add quota enforcement integration tests for V2 registry push operations ([#5841](https://github.com/quay/quay/issues/5841))
### PROJQUAY-11394: Fix(Oci)
- [d13921d53](https://github.com/quay/quay/commit/d13921d53123e678a716000273ab49b8f46b9d1f): display manifest layers for custom OCI artifacts ([#5862](https://github.com/quay/quay/issues/5862))
### PROJQUAY-11403: Fix(Ui)
- [0c1564190](https://github.com/quay/quay/commit/0c1564190a4449aedd0bf9aff9186b5bbc9992d9): fix manifest track line on unrelated pages ([#5827](https://github.com/quay/quay/issues/5827))
### PROJQUAY-11405: Deps
- [ed6e4a177](https://github.com/quay/quay/commit/ed6e4a1772e8c86685f7a070e25e50d0765b24f5): Bump go-jose to v4.1.4 ([#5823](https://github.com/quay/quay/issues/5823))
### PROJQUAY-11422: Fix(Security)
- [67908de82](https://github.com/quay/quay/commit/67908de82f705bbcceae5192ba720b068f3af1be): CVE-2026-33894 ([#5844](https://github.com/quay/quay/issues/5844))
### PROJQUAY-11433: Fix(Gc)
- [523dbb46b](https://github.com/quay/quay/commit/523dbb46b88fed309656f27b70001bbc42d3a15f): batch repository state updates on namespace deletion ([#5850](https://github.com/quay/quay/issues/5850))
### PROJQUAY-11434: Test(Web)
- [833c1ea59](https://github.com/quay/quay/commit/833c1ea5992a34c043375151162f9df34a159607): add Playwright E2E tests for Angular UI toggle and smoke coverage ([#5849](https://github.com/quay/quay/issues/5849))
### PROJQUAY-11461: Chore(Ci)
- [4762430b6](https://github.com/quay/quay/commit/4762430b69eb115ebde9202ed163897afe6d4ead): harden GitHub Actions security across all workflows ([#5887](https://github.com/quay/quay/issues/5887))
### PROJQUAY-11473: Chore(Web)
- [a29bfdee7](https://github.com/quay/quay/commit/a29bfdee72b035940a0de57a6521321c175dfcb8): remove es5-ext transitive dependency ([#5890](https://github.com/quay/quay/issues/5890))
### PROJQUAY-11475: Chore(Web)
- [6ff74733b](https://github.com/quay/quay/commit/6ff74733b353ab51642f5c11105715a0bfef7859): migrate frontend package manager from npm to pnpm ([#5906](https://github.com/quay/quay/issues/5906))
### PROJQUAY-11478: Fix(Web)
- [d89bb3577](https://github.com/quay/quay/commit/d89bb357728385ef728f6c92cfcc18c946c9a30c): treat all 4xx as org-mirror-not-configured in proxy cache UI ([#5918](https://github.com/quay/quay/issues/5918))
### PROJQUAY-11486: Fix(Config-Tool)
- [bc6dc5c30](https://github.com/quay/quay/commit/bc6dc5c3073a3edce32175e22ec2735620692d69): s3 validator always uses https matching python backend ([#5943](https://github.com/quay/quay/issues/5943))
### PROJQUAY-11493: Chore(Web)
- [e7b5b7498](https://github.com/quay/quay/commit/e7b5b7498a6a5e7192ce90af4fae84bce05abc16): bump axios to 1.15.2 [master] ([#6021](https://github.com/quay/quay/issues/6021))
### PROJQUAY-11513: Chore(Deps)
- [d9c50be45](https://github.com/quay/quay/commit/d9c50be45337eaa8390897a1febc06de7a4057ec): Bump cryptography to version 46.0.7 ([#5983](https://github.com/quay/quay/issues/5983))
### PROJQUAY-11516: Fix(Api)
- [bef8bafe8](https://github.com/quay/quay/commit/bef8bafe8ff801abaddce54aba9b46327f0e4803): restrict mirror health global access ([#6262](https://github.com/quay/quay/issues/6262))
### PROJQUAY-11522: Chore(Web)
- [15361f51c](https://github.com/quay/quay/commit/15361f51c8b362d7f2f5c91bd8efb26b84f2330a): bump axios to 1.15.1 [master/quay-3.18]  ([#5960](https://github.com/quay/quay/issues/5960))
### PROJQUAY-11576: Feat(Ldap)
- [d1d5486c8](https://github.com/quay/quay/commit/d1d5486c8f877b7153f432059a0067e1a81825b5): add queue-based admin connection pool ([#6095](https://github.com/quay/quay/issues/6095))
### PROJQUAY-11577: Fix(Ui)
- [2a3f4a6cb](https://github.com/quay/quay/commit/2a3f4a6cb4cd62215bf2338b6ff73d396b977935): move usage logs chart legend outside chart SVG to prevent overlap ([#6009](https://github.com/quay/quay/issues/6009))
### PROJQUAY-11583: Feat(Test)
- [2619dcc16](https://github.com/quay/quay/commit/2619dcc1601f260c3245e672f36c2e7a78410305): add geo-replication e2e testing with Garage S3 ([#6008](https://github.com/quay/quay/issues/6008))
### PROJQUAY-11586: Nginx
- [2c68540d6](https://github.com/quay/quay/commit/2c68540d629dee34df6ebfd90a1493ce7026238e): Add proper forwarding of IP addresses when nginx is bound to 8080 ([#6031](https://github.com/quay/quay/issues/6031))
### PROJQUAY-11587: Ci(Workflows)
- [35b28fb7b](https://github.com/quay/quay/commit/35b28fb7be4207b642152e03d211daa6a20abfb2): add frozen branch check to block merges during release freezes ([#6033](https://github.com/quay/quay/issues/6033))
### PROJQUAY-11588: Feat(Oauth)
- [9675edf1e](https://github.com/quay/quay/commit/9675edf1e54ca00eefe038682b008709e7442b21): REVERT allow any authenticated user to authorize OAuth apps ([#6479](https://github.com/quay/quay/issues/6479))
- [5ae969aa1](https://github.com/quay/quay/commit/5ae969aa1674d6f1b5d2c2a50b3e32234edf7cd2): allow any authenticated user to authorize OAuth apps ([#6029](https://github.com/quay/quay/issues/6029))
### PROJQUAY-11598: Fix(Cve)
- [6e15ec21b](https://github.com/quay/quay/commit/6e15ec21b09a8e384f441c2e1708041af2204d63): CVE-2026-44432 - urllib3 ([#6080](https://github.com/quay/quay/issues/6080))
### PROJQUAY-11619: Fix(Ldap)
- [8db5c3c4d](https://github.com/quay/quay/commit/8db5c3c4d28b4ab38de9ed1b63d8974bdffd4818): Redact passwords in LDAP output when USERS_DEBUG=1 is set ([#5959](https://github.com/quay/quay/issues/5959))
### PROJQUAY-11621: Docs
- [6ae263513](https://github.com/quay/quay/commit/6ae263513a0705610b3df98e47ae3ccad336bfd8): add repo context addenda ([#6260](https://github.com/quay/quay/issues/6260))
### PROJQUAY-11623: Test(Playwright)
- [9b0580e33](https://github.com/quay/quay/commit/9b0580e330b64ef478c8b26e5dd5778c33b71e74): add auto-prune functional verification tests ([#6064](https://github.com/quay/quay/issues/6064))
### PROJQUAY-11624: Test(Playwright)
- [d449308af](https://github.com/quay/quay/commit/d449308afa904a58d811bd78fc6694840ba52de4): add robot credential execution tests ([#6062](https://github.com/quay/quay/issues/6062))
### PROJQUAY-11625: Test(Web)
- [1a59b4cf3](https://github.com/quay/quay/commit/1a59b4cf37d2c79ced2a26310a4513b23f5f91bc): add duplicate org email validation Playwright tests ([#6066](https://github.com/quay/quay/issues/6066))
### PROJQUAY-11626: Test(Playwright/Notifications)
- [7118caf99](https://github.com/quay/quay/commit/7118caf99118d6b95f8883e656b5caa3be08c373): add build notification delivery tests ([#6094](https://github.com/quay/quay/issues/6094))
### PROJQUAY-11627: Test(Playwright)
- [709d7c2ec](https://github.com/quay/quay/commit/709d7c2ec384ccad9409a39da954b51a8cac761d): add webhook delivery verification tests ([#6074](https://github.com/quay/quay/issues/6074))
### PROJQUAY-11628: Test(Playwright)
- [4d170873d](https://github.com/quay/quay/commit/4d170873d251f8ffbb77bf04d5b86217d7c6b2b7): add robot wizard pagination tests with large datasets ([#6075](https://github.com/quay/quay/issues/6075))
### PROJQUAY-11629: Test(Playwright)
- [9c9371f57](https://github.com/quay/quay/commit/9c9371f57ab6b67313675add7b7eb99b82b8a24b): migrate service-status StatusPage integration tests ([#6076](https://github.com/quay/quay/issues/6076))
### PROJQUAY-11633: Test(Playwright)
- [fcf9ee0db](https://github.com/quay/quay/commit/fcf9ee0db3c89a3c534bce3b51b67bbaad9963a0): add CLI interoperability tests for skopeo and regctl ([#6072](https://github.com/quay/quay/issues/6072))
### PROJQUAY-11637: Oci
- [a4b718e75](https://github.com/quay/quay/commit/a4b718e75f35299041d4d6003591383884edb2d5): Fix lazy manifest loader for OCI images to properly accept mixed indexes ([#6070](https://github.com/quay/quay/issues/6070))
### PROJQUAY-11661: Gc
- [234ec59e4](https://github.com/quay/quay/commit/234ec59e4a076f8202f78f88f790836d7b1dcb10): Optimize deletion queries ([#6096](https://github.com/quay/quay/issues/6096))
### PROJQUAY-11665: Fix(Cve)
- [07bb08f95](https://github.com/quay/quay/commit/07bb08f95fb4e162c80b634ce36b722b7cbbbcda): CVE-2026-6322  - FastUri ([#6156](https://github.com/quay/quay/issues/6156))
### PROJQUAY-11677: Fix(Cve)
- [bca704550](https://github.com/quay/quay/commit/bca7045504a4ad9f12d1e9a1546efd46729a9acd): CVE-2026-48526 - PyJWT ([#6105](https://github.com/quay/quay/issues/6105))
### PROJQUAY-11678: Fix(Superuser)
- [1a783a658](https://github.com/quay/quay/commit/1a783a6580e87ec57365aac68d0b12d7c529780a): fix BuildTrigger.to_dict() AttributeError and BuildLogs loading race ([#6111](https://github.com/quay/quay/issues/6111))
### PROJQUAY-11691: Fix(Permissions)
- [6933e515b](https://github.com/quay/quay/commit/6933e515b0e07f5ea4d98385820af533c1c4d421): Optimize loading of permissions on UI login ([#6126](https://github.com/quay/quay/issues/6126))
### PROJQUAY-11712: Deps
- [e95a23a73](https://github.com/quay/quay/commit/e95a23a73f43e66f96d363e86cdac419c33235a9): Bump golang.org/x/net to version 0.55.0 ([#6233](https://github.com/quay/quay/issues/6233))
### PROJQUAY-11718: Fix(Cve)
- [0d9a31120](https://github.com/quay/quay/commit/0d9a31120cd573b2c69d25bc97da490f96652ad7): CVE-2026-10143 - kafka-python bump ([#6183](https://github.com/quay/quay/issues/6183))
### PROJQUAY-11735: Fix(Cve)
- [df4363b32](https://github.com/quay/quay/commit/df4363b32d33df6bb48dd68c2d73e329608d8456): CVE-2026-9277 - shell-quote ([#6167](https://github.com/quay/quay/issues/6167))
### PROJQUAY-11764: Chore(Web)
- [3e85d56fa](https://github.com/quay/quay/commit/3e85d56fa99fe7be684ed62d6dcf0d0e28103316): bump axios to 1.16.1 [master] ([#6171](https://github.com/quay/quay/issues/6171))
### PROJQUAY-11798: Feat(Oidc)
- [957e30607](https://github.com/quay/quay/commit/957e306070b1058de47e4526c4adb8c187b78928): multi-issuer and multi-audience support for Microsoft Entra v2 tokens ([#6169](https://github.com/quay/quay/issues/6169))
### PROJQUAY-11857: Feat(Referrers)
- [1c4b77f6b](https://github.com/quay/quay/commit/1c4b77f6b9077c5f9cd40cef32f362479333161e): implement OCI referrers API for Go registry ([#6385](https://github.com/quay/quay/issues/6385))
### PROJQUAY-11858: Fix(Web)
- [a5387132e](https://github.com/quay/quay/commit/a5387132ea8070b962d9d666f00116faa2e5ccc3): disable quota fetch when feature is off ([#6235](https://github.com/quay/quay/issues/6235))
### PROJQUAY-11872: Fix(Cve)
- [3a3d7dfb5](https://github.com/quay/quay/commit/3a3d7dfb5efc1ec1e7f5fd27f8235aecbebaf637): CVE-2026-12143 - form-data  ([#6231](https://github.com/quay/quay/issues/6231))
### PROJQUAY-11891: Fix(Mirroring)
- [659216e87](https://github.com/quay/quay/commit/659216e873574f87f4f26aa3e90b0d3aadf24685): clean up org mirror before org deletion ([#6356](https://github.com/quay/quay/issues/6356))
### PROJQUAY-11902: Fix(Web)
- [4e5d608b1](https://github.com/quay/quay/commit/4e5d608b1ce0e297b93131efdaa68f161296f557): redesign logo selection for dark mode support ([#6218](https://github.com/quay/quay/issues/6218))
### PROJQUAY-11903: Fix(Ui)
- [ddd17d0b7](https://github.com/quay/quay/commit/ddd17d0b7603878ffd1e413b07cff10df865a24a): import patternfly-charts.css for dark mode chart support ([#6215](https://github.com/quay/quay/issues/6215))
### PROJQUAY-11904: Test(E2e)
- [842d4fe5d](https://github.com/quay/quay/commit/842d4fe5d0c00d8ef004c0f0682e6205979a52b2): add real export delivery tests for usage logs ([#6221](https://github.com/quay/quay/issues/6221))
### PROJQUAY-11912: Feat(Go)
- [7b02e0b08](https://github.com/quay/quay/commit/7b02e0b08b471f4300bc021b0d8ab6a855b53077): add repository API endpoints ([#6274](https://github.com/quay/quay/issues/6274))
- [3d0ab057e](https://github.com/quay/quay/commit/3d0ab057e2eb186ec20a133cfa3116446d6a0f84): support anonymous pulls ([#6271](https://github.com/quay/quay/issues/6271))
### PROJQUAY-11930: Fix(Build-Logs)
- [ba06727a6](https://github.com/quay/quay/commit/ba06727a6978b5f407255e694427b85faf86265f): handle archived logs in superuser build logs page ([#6216](https://github.com/quay/quay/issues/6216))
### PROJQUAY-12005: Bug: Mirror Health API Returns Stale Data
- [e33b89418](https://github.com/quay/quay/commit/e33b89418aed7f1ad4109efe7371b1047a3bff21): workers.active, tags_pending, last_sync always zero/null ([#6249](https://github.com/quay/quay/issues/6249))
### PROJQUAY-12080: Fix(Cve)
- [300fc0afc](https://github.com/quay/quay/commit/300fc0afcd1bc430c54083c8701d712724d21ec2): CVE-2026-13676  - FastUri ([#6301](https://github.com/quay/quay/issues/6301))
### PROJQUAY-12129: Feat(Bootstrap)
- [2e75b8312](https://github.com/quay/quay/commit/2e75b83127492d97094fada0aaf710349ce0a90b): add bootstrap token configuration ([#6272](https://github.com/quay/quay/issues/6272))
### PROJQUAY-12140: Feat(Bootstrap)
- [6762799ad](https://github.com/quay/quay/commit/6762799ad97d827d693e1bb667e2b81dd1359a74): add file-based startup provisioning ([#6280](https://github.com/quay/quay/issues/6280))
### PROJQUAY-12140: Fix(Bootstrap)
- [62139cc34](https://github.com/quay/quay/commit/62139cc3475b4d81a5a0465ed6db873a7fe3971b): enforce singleton bootstrap app cleanup ([#6338](https://github.com/quay/quay/issues/6338))
### PROJQUAY-12148: Feat(Bootstrap)
- [69e9ed81f](https://github.com/quay/quay/commit/69e9ed81fbecb716cdf4a592371d585445155002): add bootstrap token renewal ([#6350](https://github.com/quay/quay/issues/6350))
### PROJQUAY-12148: Fix(Bootstrap)
- [8f2f5c21f](https://github.com/quay/quay/commit/8f2f5c21f4b9edf4d09de00959aeefae66a81738): gate expired renewal on nginx local signal ([#6371](https://github.com/quay/quay/issues/6371))
### PROJQUAY-12149: Feat(Bootstrap)
- [49b2be439](https://github.com/quay/quay/commit/49b2be4391be15ff5d5d854bd1b784851603a482): add Kubernetes Secret token storage ([#6420](https://github.com/quay/quay/issues/6420))
### PROJQUAY-12151: Fix(Ui)
- [c663a6b3f](https://github.com/quay/quay/commit/c663a6b3f5dfb2f105f0c8af93428c289a98f523): remove hardcoded wizard width causing modal overflow ([#6355](https://github.com/quay/quay/issues/6355))
### PROJQUAY-12154: Docs
- [923799e79](https://github.com/quay/quay/commit/923799e793077724d6dcb54d090921d36d5d6330): add security guidelines ([#6372](https://github.com/quay/quay/issues/6372))
### PROJQUAY-12192: Feat(Oauth)
- [81a038601](https://github.com/quay/quay/commit/81a038601d41faf318378b8fa9926840279655a8): add token metadata and audit foundation ([#6446](https://github.com/quay/quay/issues/6446))
### PROJQUAY-12193: Feat(Oauth)
- [8189cd0bc](https://github.com/quay/quay/commit/8189cd0bc53b38bc195be68ca87ec20eb3023ec4): track token last-used metadata ([#6453](https://github.com/quay/quay/issues/6453))
### PROJQUAY-12194: Feat(Api)
- [a1e7343ae](https://github.com/quay/quay/commit/a1e7343aea3ac2542373ef6a60c07aa712e5a3f5): add organization oauth token lifecycle ([#6461](https://github.com/quay/quay/issues/6461))
### PROJQUAY-12196: Fix(Buildman)
- [2f1df5500](https://github.com/quay/quay/commit/2f1df5500352cfc0956ea2cb81712b7fe29dfd69): fire build_start notification on phase transition ([#6443](https://github.com/quay/quay/issues/6443))
### PROJQUAY-1920: Fix(Config-Tool)
- [90e733449](https://github.com/quay/quay/commit/90e733449fba5b1dedb66412d6b8466f2edff01c): use dynamic redirect URL for OIDC validation ([#5058](https://github.com/quay/quay/issues/5058))
### PROJQUAY-5075: Fix(Healthcheck)
- [b6191c0c4](https://github.com/quay/quay/commit/b6191c0c406c0f2070fb62445b4db50517fe084a): warn on non-preferred storage failures at startup ([#5839](https://github.com/quay/quay/issues/5839))
### PROJQUAY-5657: Fix(Session)
- [a843945d4](https://github.com/quay/quay/commit/a843945d411d57967d9da421064cce5db01897b7): honor session timeout config ([#6228](https://github.com/quay/quay/issues/6228))
### PROJQUAY-6631: Fix(Web,Api)
- [1368c0ff9](https://github.com/quay/quay/commit/1368c0ff93076f2b42623a48bda599cb275d4ddc): allow global readonly superusers to see all repositories ([#5283](https://github.com/quay/quay/issues/5283))
### PROJQUAY-6975: Feat(Config)
- [e71e29039](https://github.com/quay/quay/commit/e71e29039abaaf3e0e03c7426a0265c8a3acdfec): add FEATURE_ORG_SHARED_EMAIL flag for safe canary deployment ([#6404](https://github.com/quay/quay/issues/6404))
### PROJQUAY-6975: Feat(Email)
- [2a84552ed](https://github.com/quay/quay/commit/2a84552ed564ef63b2b8260dc03da89c378e1e5e): allow single email for multiple organizations ([#6223](https://github.com/quay/quay/issues/6223))
### PROJQUAY-7025: Fix(Api)
- [a77ad658e](https://github.com/quay/quay/commit/a77ad658ea03b24791ebe28889a4cc0832621ddf): grant superusers full visibility on foreign orgs and repos ([#5275](https://github.com/quay/quay/issues/5275))
### PROJQUAY-7306: Feat(Quota)
- [9effb2d65](https://github.com/quay/quay/commit/9effb2d651180b66b83121bf9415930f1bf89283): add quota threshold notifications with external channels ([#6165](https://github.com/quay/quay/issues/6165))
### PROJQUAY-7340: Fix(Repomirror)
- [65de49f1e](https://github.com/quay/quay/commit/65de49f1ead5951f7fb083827ce2c37cafd84eed): use temporary authfile to avoid exposing creds in process list ([#5813](https://github.com/quay/quay/issues/5813))
### PROJQUAY-8440: Fix(Proxy)
- [94fac38ae](https://github.com/quay/quay/commit/94fac38ae06cffea5406636f516aaf316148e7ec): serve cached images when upstream registry is unavailable ([#5347](https://github.com/quay/quay/issues/5347))
### PROJQUAY-9246: Fix(Oauth)
- [e5a9e79c2](https://github.com/quay/quay/commit/e5a9e79c2ab592d65cba93de6a748d90b5ca7067): use client_id for bulk selection identity ([#5898](https://github.com/quay/quay/issues/5898))
### PROJQUAY-9256: Fix(Mirror)
- [ad6d24aa0](https://github.com/quay/quay/commit/ad6d24aa066bfadccdf125dfc76a23dffa2ac074): allow clearing skopeo timeout interval field ([#5929](https://github.com/quay/quay/issues/5929))
### PROJQUAY-9695: Fix(Actionlog)
- [8fdda6aa9](https://github.com/quay/quay/commit/8fdda6aa95e348607bc2ee75921174add3c71710): LogRotateWorker fails to archive logs due to a `TypeError` in `distributedstorage.py` ([#4469](https://github.com/quay/quay/issues/4469))
### PROJQUAY-9750: Fix(Ui)
- [bf018ebd6](https://github.com/quay/quay/commit/bf018ebd60e6fdbc92b4eb9b9e326aa6cae8457b): replace datetime-local inputs with PatternFly DatePicker + TimePicker ([#5323](https://github.com/quay/quay/issues/5323))
### PROJQUAY-9857: Feat(Oauth)
- [8a3017e0a](https://github.com/quay/quay/commit/8a3017e0a12f7d619d727be96decf9d0c51f4732): add API access token management ([#6488](https://github.com/quay/quay/issues/6488))
### PROJQUAY-9883: Fix(Web)
- [4a6f4e6f3](https://github.com/quay/quay/commit/4a6f4e6f3c2c49d6699b2282e6b14cb868b4a61f): fix service keys filter not working for multi-word key names ([#5932](https://github.com/quay/quay/issues/5932))
### Pooling
- [480d65890](https://github.com/quay/quay/commit/480d65890ffd6c48d1cdb814c72205cd68c60798): Add failover resiliency to established pooled connections (PROJQUAY-10546) ([#5053](https://github.com/quay/quay/issues/5053))
### QUAYIO-1584: Permissions
- [1c04a2122](https://github.com/quay/quay/commit/1c04a21221d35590071af4a7f50ed76e6d786c79): Replica safe read permissions ([#5468](https://github.com/quay/quay/issues/5468))
### QUAYIO-1616: Chore(Renovate)
- [bd8726957](https://github.com/quay/quay/commit/bd87269572fe46b06384ab1fa0b5129e17c1e00b): re-enable CVEs auto PRs ([#5646](https://github.com/quay/quay/issues/5646))
### QUAYIO-1616: Ci(Konflux)
- [486eab7b8](https://github.com/quay/quay/commit/486eab7b8fc8cb3fa41b641f839776e2dce83cc8): slack notifications on build failures ([#5663](https://github.com/quay/quay/issues/5663))
- [6dc6a95a9](https://github.com/quay/quay/commit/6dc6a95a900c7a7da9665e86156ee1c790fa6c51): use shared Konflux build pipeline ([#5610](https://github.com/quay/quay/issues/5610))
### QUAYIO-1616: Ci(Renovate)
- [3de5f9448](https://github.com/quay/quay/commit/3de5f9448af3bbe43c2114aa59c32c7b5ad2db3c): tweak rules to fix dep issues ([#5548](https://github.com/quay/quay/issues/5548))
- [93944000d](https://github.com/quay/quay/commit/93944000d4fd22b73b148dc7dcbebf9e25c187ba): extend base quay config ([#5539](https://github.com/quay/quay/issues/5539))
### QUAYIO-1708: Envoy
- [f1ac3d5e5](https://github.com/quay/quay/commit/f1ac3d5e5aad77bdafb1beb43705a78cdba504ba): Mount only TLS cert/key from config secret  ([#6436](https://github.com/quay/quay/issues/6436))
- [6d6ef80c0](https://github.com/quay/quay/commit/6d6ef80c0edfe0afdd82935a957bf3c33bccd08f): Add metrics services and enable Prometheus on RLS ([#6124](https://github.com/quay/quay/issues/6124))
- [0ecf82327](https://github.com/quay/quay/commit/0ecf82327014bfd457a151b79a9444b3f5ded9d1): Read Redis URL from K8s Secret instead of parameter ([#6108](https://github.com/quay/quay/issues/6108))
- [eb0e1e2f7](https://github.com/quay/quay/commit/eb0e1e2f73920861afc690117c4c057a238daff3): Add OpenShift deploy template for Envoy rate limiting ([#6097](https://github.com/quay/quay/issues/6097))
### QUAYIO-1725: Fix(Setup.Py)
- [090ab14d9](https://github.com/quay/quay/commit/090ab14d96904d21581dc9879c95d3f5a1f182cb): remove whitelist ([#5833](https://github.com/quay/quay/issues/5833))
### QUAYIO-1726: Ci(Playwright)
- [209692111](https://github.com/quay/quay/commit/209692111c6023d5e0f3b335bfb3acf4cab960cb): disable QUAY_HOTRELOAD in Playwright CI job ([#5820](https://github.com/quay/quay/issues/5820))
### QUAYIO-1768: Feat(Health,Deploy)
- [57433888b](https://github.com/quay/quay/commit/57433888b4fe1eeebac54dc659ba0747edc45156): configurable health check skips and service toggles ([#5942](https://github.com/quay/quay/issues/5942))
### QUAYIO-1768: Fix(Supervisord)
- [b744e1e3c](https://github.com/quay/quay/commit/b744e1e3c7bb0b2fc6de6d2f98213bb201b0f503): parse QUAY_SERVICES as list to prevent substring matching ([#5956](https://github.com/quay/quay/issues/5956))
### QUAYIO-1781: Database
- [7f6080fa6](https://github.com/quay/quay/commit/7f6080fa6ea3fc130c751ec717179672c639240b): re-apply advisory locks ([#6041](https://github.com/quay/quay/issues/6041))
### QUAYIO-1793: Fix(Secscan)
- [d784ae8d6](https://github.com/quay/quay/commit/d784ae8d652e888c0bca636132b50fe060b56037): reintroduce left join for index queries ([#6093](https://github.com/quay/quay/issues/6093))
### QUAYIO-1796: Ci(Konflux)
- [6c0dda29c](https://github.com/quay/quay/commit/6c0dda29c684f92195741725e72f29620a8c763c): use ECR as a staging repo ([#6148](https://github.com/quay/quay/issues/6148))
### QUAYIO-1805: Feat(Secscan)
- [304d2c986](https://github.com/quay/quay/commit/304d2c986beb35d847b1a77d3327adfce79cb557): lock-free V2 security scanner indexing job ([#6101](https://github.com/quay/quay/issues/6101))
### QUAYIO-1880: Chore(Build)
- [ffe5a5351](https://github.com/quay/quay/commit/ffe5a535135cd9e8ad8b3a327767b0f00e53db82): update base images to UBI 9.8 ([#6270](https://github.com/quay/quay/issues/6270))
### QUAYIO-1891: Feat
- [b4710824a](https://github.com/quay/quay/commit/b4710824aa97469f0e2d2f957a17f1253497affa): alembic migration job ([#6381](https://github.com/quay/quay/issues/6381))
### Refactor(Ipresolver)
- [81dabe52b](https://github.com/quay/quay/commit/81dabe52b7baac3f0fe6c1b8831625e44fb10fe9): replace GeoLite2 with IPLocate (PROJQUAY-6103) ([#5054](https://github.com/quay/quay/issues/5054))
### [Redhat-3.18] NO-ISSUE: Feat(Testing)
- [48aed52f8](https://github.com/quay/quay/commit/48aed52f86896d9971eb30737789827010d38d35): isolate PostgreSQL xdist schemas ([#6623](https://github.com/quay/quay/issues/6623))
### [Redhat-3.18] NO-ISSUE: Fix(Playwright)
- [b6573b81b](https://github.com/quay/quay/commit/b6573b81b3108a08faa3a207d928f8a70b11110f): update BUSYBOX_IMAGE to valid digest ([#6551](https://github.com/quay/quay/issues/6551))
### [Redhat-3.18] NO-ISSUE: Fix(Playwright): Use Busybox
- [8c4a1a8dd](https://github.com/quay/quay/commit/8c4a1a8dd3bf0030e43aea1416c5b35dc23c98f5): latest tag instead of pinned digest ([#6579](https://github.com/quay/quay/issues/6579))
### [Redhat-3.18] NO-ISSUE: Fix(Quota)
- [2d9637461](https://github.com/quay/quay/commit/2d96374615e10a22bc057d08e806264b9f775388): backport retroactive notification payload serialization ([#6595](https://github.com/quay/quay/issues/6595))
### [Redhat-3.18] PROJQUAY-11201: Deps
- [8e40238b4](https://github.com/quay/quay/commit/8e40238b454d4624f272eecf9cce2d5f53c536f4): updated pyOpenSSL to 26.0.0 ([#5659](https://github.com/quay/quay/issues/5659))
### [Redhat-3.18] PROJQUAY-12226: Fix(Ui)
- [3d38c0526](https://github.com/quay/quay/commit/3d38c0526d3899c6af5f899faa1e56cd84ef9af5): correct same repo name tag breadcrumb paths ([#6517](https://github.com/quay/quay/issues/6517))
### [Redhat-3.18] PROJQUAY-12235: Fix(Quota)
- [91cbc43f1](https://github.com/quay/quay/commit/91cbc43f1ddfceb6cb6957bbb1ae5bd7971d4153): cast usage_bytes to int to prevent Decimal JSON serialization failure ([#6583](https://github.com/quay/quay/issues/6583))
- [b481c140c](https://github.com/quay/quay/commit/b481c140c17cbb3fd884fdc799fb5937bfd9b0cd): cast limit_bytes to int to prevent JSON serialization failure ([#6526](https://github.com/quay/quay/issues/6526))
### [Redhat-3.18] PROJQUAY-12236: Fix(Ui)
- [6654aa9ba](https://github.com/quay/quay/commit/6654aa9ba62b1669cc0fbabf71f4d25989fb7f46): prevent column header truncation in namespace notifications table ([#6537](https://github.com/quay/quay/issues/6537))
### [Redhat-3.18] PROJQUAY-12346: Chore(Deps)
- [b35b4ccb8](https://github.com/quay/quay/commit/b35b4ccb8247c9ebee2136183d172a1926ca804f): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59886 ([#6565](https://github.com/quay/quay/issues/6565))
### [Redhat-3.18] PROJQUAY-12351: Fix(Api)
- [e482762b7](https://github.com/quay/quay/commit/e482762b7d995d5769153da329382d32eb0e2193): grant global readonly superusers read access to quota notification endpoints ([#6587](https://github.com/quay/quay/issues/6587))
### [Redhat-3.18] PROJQUAY-12364: Fix(Nginx)
- [b9aa9a9bb](https://github.com/quay/quay/commit/b9aa9a9bb5c76f1c88e27078999fffb2bd3fe5ae): support TLS 1.3 ciphersuites and conditional ssl_ciphers ([#6596](https://github.com/quay/quay/issues/6596))
### [Redhat-3.18] PROJQUAY-12366: Fix(Logs)
- [1c0d8b4b6](https://github.com/quay/quay/commit/1c0d8b4b69158658299fe95555b09688563cd735): add audit log descriptions for namespace notifications ([#6599](https://github.com/quay/quay/issues/6599))
### [Redhat-3.18] PROJQUAY-12375: Fix(Notifications)
- [66c48fea4](https://github.com/quay/quay/commit/66c48fea40507ec8277d89f9905213c535700edc): fix Slack quota notification bold formatting and missing sample data ([#6616](https://github.com/quay/quay/issues/6616))

<a name="v3.17.8"></a>
## [v3.17.8] - 2026-11-23
### [Redhat-3.17] NO-ISSUE: Chore(Ci)
- [08c49104d](https://github.com/quay/quay/commit/08c49104db376abf71ee7c105c3a646132f04909): validate rpm lockfile with hermeto fetch and offline install ([#8180](https://github.com/quay/quay/issues/8180))
### [Redhat-3.17] NO-ISSUE: Feat(Tracing)
- [e6e0468e0](https://github.com/quay/quay/commit/e6e0468e0f2c617d6e3cd75c6df7655cdd1e450e): span GlobalLock acquire ([#8147](https://github.com/quay/quay/issues/8147))
### [Redhat-3.17] NO-ISSUE: Fix(CI)
- [efb3365e7](https://github.com/quay/quay/commit/efb3365e7a8c532ffe0747b16d15bd8a40940a80): Make sure CI doesn't fail if only tracebacks are logged ([#8160](https://github.com/quay/quay/issues/8160))
### [Redhat-3.17] NO-ISSUE: Test(Playwright)
- [c031f811c](https://github.com/quay/quay/commit/c031f811c279f8c854575902e7830ec158246b48): scope token revoke assertion to table row ([#8163](https://github.com/quay/quay/issues/8163))
### [Redhat-3.17] NO-ISSUE: Test(Registry)
- [d460fe00e](https://github.com/quay/quay/commit/d460fe00ed0442e99bc64c547071fdedcbd4870a): import registry app in endpoint security tests ([#8084](https://github.com/quay/quay/issues/8084))
### [Redhat-3.17] PROJQUAY-14009: Fix(Cve): CVE-2026-114613
- [cad96038d](https://github.com/quay/quay/commit/cad96038d93587b5e84e50af954f286355a997dd): Bump msgpack to 1.2.3 ([#7958](https://github.com/quay/quay/issues/7958))
### [Redhat-3.17] PROJQUAY-14028: Fix(Cve): CVE-2026-114616
- [14dfe0d11](https://github.com/quay/quay/commit/14dfe0d113b5a1c04b0547f91a7dfcc736bbdf81): Bump Authlib to 1.9.1 ([#7972](https://github.com/quay/quay/issues/7972))
### [Redhat-3.17] PROJQUAY-14181: Fix(Cve): CVE-2026-119194
- [b72066b3b](https://github.com/quay/quay/commit/b72066b3ba408b8bf50c69c3a737bdfff6caccc3): Bump pyasn1 to 0.6.5 ([#7982](https://github.com/quay/quay/issues/7982))
### [Redhat-3.17] PROJQUAY-14238: Chore(Deps)
- [141c25a10](https://github.com/quay/quay/commit/141c25a103f2e976826f205548d3fd7ebe6081d7): update Python dependency pins ([#8044](https://github.com/quay/quay/issues/8044))
### [Redhat-3.17] PROJQUAY-14308: Fix(Cve)
- [12f3db38b](https://github.com/quay/quay/commit/12f3db38be0fec4f6a28e711a3b21bfe85472bfd): bump azure-core to 1.38.0 ([#8090](https://github.com/quay/quay/issues/8090))
### [Redhat-3.17] PROJQUAY-14328: Fix(Buildtrigger)
- [ac510e4a9](https://github.com/quay/quay/commit/ac510e4a907706ef74e0b3eca9d14383b6eaf945): generate RSA 4096 SSH deploy keys ([#7991](https://github.com/quay/quay/issues/7991))
### [Redhat-3.17] PROJQUAY-14329: Fix(Ui)
- [707eaac0a](https://github.com/quay/quay/commit/707eaac0a4cde55d0c7a9225eb9e5b7e07d65a1e): show 5+ on the notification badge when more exist ([#7994](https://github.com/quay/quay/issues/7994))
### [Redhat-3.17] PROJQUAY-14416: Fix(Storage)
- [c7d6d44ff](https://github.com/quay/quay/commit/c7d6d44ff935230925c8dcab8e147cad6fc9762f): disable default boto checksums for GCS ([#8077](https://github.com/quay/quay/issues/8077))
### [Redhat-3.17] PROJQUAY-14537: Fix
- [93b994fe1](https://github.com/quay/quay/commit/93b994fe1d684dc88a6b28bc75101caf724bc404): Allow the use of proxy servers during streaming of blobs ([#8162](https://github.com/quay/quay/issues/8162))

<a name="v3.17.7"></a>
## [v3.17.7] - 2026-11-06
### NO-ISSUE: Fix(Keyserver)
- [6187a3153](https://github.com/quay/quay/commit/6187a31532f3b42709e3bbaf7e3dc76a85d387d1): add validation to service key lifecycle operations
### [Redhat-3.17] NO-ISSUE: Docs(Changelog)
- [53c507c54](https://github.com/quay/quay/commit/53c507c54e87aa34c653a5dded829ee90c80a8c9): add v3.17.6 and v3.17.7 release notes ([#7934](https://github.com/quay/quay/issues/7934))
### [Redhat-3.17] NO-ISSUE: Fix(Ci)
- [82539235e](https://github.com/quay/quay/commit/82539235ea93159b6649db99fee36058b72cfbfb): verify confirmed robot team membership after upgrade ([#7784](https://github.com/quay/quay/issues/7784))
### [Redhat-3.17] NO-ISSUE: Fix(Nginx)
- [a21d439d9](https://github.com/quay/quay/commit/a21d439d9e5b81b7b88d6e89e4756b2e59f655cc): honour FEATURE_LISTEN_IP_VERSION on 8080 redirect listener ([#7746](https://github.com/quay/quay/issues/7746)) ([#7852](https://github.com/quay/quay/issues/7852))
### [Redhat-3.17] NO-ISSUE: Fix(Playwright)
- [6c0930a8b](https://github.com/quay/quay/commit/6c0930a8bcc220157195d1a320bf3d74aaa1e4b0): hover first pull-cell svg for nested PF icons ([#7642](https://github.com/quay/quay/issues/7642))
- [663a38c4c](https://github.com/quay/quay/commit/663a38c4c7196f5664248c2051c294be32e13ea9): use exact repo locators in readonly-repos spec ([#7701](https://github.com/quay/quay/issues/7701))
### [Redhat-3.17] NO-ISSUE: Fix(Web)
- [063fe64d6](https://github.com/quay/quay/commit/063fe64d6ea403b8befe7eb9102bdde7da84a53b): validate email format without FEATURE_MAILING ([#7687](https://github.com/quay/quay/issues/7687))
### [Redhat-3.17] NO-ISSUE: Fix(Web-Ui)
- [c352384e2](https://github.com/quay/quay/commit/c352384e2ae39a3c6b10ce3ce02d247afad5aa8d): update valueRef synchronously in onChange to prevent stale-ref on blur ([#7879](https://github.com/quay/quay/issues/7879))
### [Redhat-3.17] NO-ISSUE: Test(Playwright)
- [f3d2492d3](https://github.com/quay/quay/commit/f3d2492d318fef92fc39cbb804e8a7b4dc376fc1): backport branding tests and prerequisites ([#7968](https://github.com/quay/quay/issues/7968))
- [875545f21](https://github.com/quay/quay/commit/875545f2198bb9a70be4dc40698d2ae34fb8c250): use exact superuser repository locator ([#7855](https://github.com/quay/quay/issues/7855))
### [Redhat-3.17] NO-ISSUE: Test(Playwright): Tag Mail-Dependent Usage-Logs Specs With @Feature
- [afca458b1](https://github.com/quay/quay/commit/afca458b17865fa70b5c40e2c45f0b49cd26c7e2): MAILING ([#7713](https://github.com/quay/quay/issues/7713))
### [Redhat-3.17] NO-ISSUE: Test(Web)
- [1d952d8f7](https://github.com/quay/quay/commit/1d952d8f7b83f8da8032aec0c53e82201bb5d914): extend security scan beforeAll timeout for clair poll ([#7941](https://github.com/quay/quay/issues/7941))
- [2a7a9cccb](https://github.com/quay/quay/commit/2a7a9cccbcad66e8c781371ad15e21f494a35f77): match tag expiration time option exactly ([#7728](https://github.com/quay/quay/issues/7728))
### [Redhat-3.17] PROJQUAY-13351: Fix(Cve)
- [de763089a](https://github.com/quay/quay/commit/de763089a722598d0351d67d95e7feb55bd5db72): bump source-map-js for CVE-2026-93749 ([#7809](https://github.com/quay/quay/issues/7809))
### [Redhat-3.17] PROJQUAY-13383: Fix(Ui)
- [d0a730dd4](https://github.com/quay/quay/commit/d0a730dd4af077df21d02c4be3c3f12589b3c47a): reset pagination to page 1 on search ([#7422](https://github.com/quay/quay/issues/7422))
### [Redhat-3.17] PROJQUAY-13742: Fix(Cve): CVE-2026-110642
- [2396b4035](https://github.com/quay/quay/commit/2396b4035a274f7b3c38015aed093f8f2db29d20): Bump xhtml2pdf to 0.2.19 ([#7949](https://github.com/quay/quay/issues/7949))
### [Redhat-3.17] PROJQUAY-13831: Fix(Cve)
- [34b304a6f](https://github.com/quay/quay/commit/34b304a6ff57383ee04dad56d453facda7ff1f22): CVE-2026-112390 - bump pillow ([#7895](https://github.com/quay/quay/issues/7895))
### [Redhat-3.17] PROJQUAY-13932: Fix(Ci)
- [7bc39ab4b](https://github.com/quay/quay/commit/7bc39ab4b9ce9629334801bab934263df790ceae): route e2e traffic through proxy env vars ([#7766](https://github.com/quay/quay/issues/7766))
### [Redhat-3.17] PROJQUAY-14063: Fix(Labels)
- [15b5f8f50](https://github.com/quay/quay/commit/15b5f8f50fc72b34fc2d4b4d9e126d37b3ff6caa): fix label-editor commit race and pin multiarch playwright fixture ([#7863](https://github.com/quay/quay/issues/7863))
### [Redhat-3.17] PROJQUAY-14088: Fix(Web)
- [d2e6b79a1](https://github.com/quay/quay/commit/d2e6b79a136ad8990afb3d1c82058e1bf28506ad): resolve playwright TEST_USERS per auth mode ([#7883](https://github.com/quay/quay/issues/7883))
### [Redhat-3.17] PROJQUAY-14102: Fix(Deps)
- [4b0181b9e](https://github.com/quay/quay/commit/4b0181b9edbce59761ff711d5c9df6b03546b4a8): bump oauthlib to v4.0.0 ([#7921](https://github.com/quay/quay/issues/7921))
### [Redhat-3.17] PROJQUAY-14107: Fix(Notifications)
- [9083bf87c](https://github.com/quay/quay/commit/9083bf87ca0c38bc42a3c71f4095ef37d4c08af0): apply filters to notification table ([#7901](https://github.com/quay/quay/issues/7901))
### Pull Requests
- Merge pull request [#45](https://github.com/quay/quay/issues/45) from Marcusk19/rosella-redhat-3.17
- Merge pull request [#27](https://github.com/quay/quay/issues/27) from bcaton85/redhat-3.17-CVE-2026-110697


<a name="v3.17.6"></a>
## [v3.17.6] - 2026-10-13
### NO-ISSUE: Chore(Ci)
- [6d79df34e](https://github.com/quay/quay/commit/6d79df34eda738b552331569038a25232719e241): pre-commit autoupdate ([#6905](https://github.com/quay/quay/issues/6905)) ([#7510](https://github.com/quay/quay/issues/7510))
### NO-ISSUE: Fix
- [66f1c2194](https://github.com/quay/quay/commit/66f1c219474298e338bc4ae4cf253a93d629c8ba): Pin black version in CI linting job for redhat-3.17 ([#7524](https://github.com/quay/quay/issues/7524))
### NO-ISSUE: Fix(Build)
- [be8a551ec](https://github.com/quay/quay/commit/be8a551ec7c89679980be56f60b86ce192919e18): align maturin build config to 3.18 ([#7506](https://github.com/quay/quay/issues/7506))
### [Redhat-3.17] NO-ISSUE: Ci
- [5bbab658d](https://github.com/quay/quay/commit/5bbab658d6dbb2df64a506b2ab72141701260eb7): Fix CI-nightly jobs ([#7514](https://github.com/quay/quay/issues/7514))
### [Redhat-3.17] NO-ISSUE: Feat(CI)
- [2e882895c](https://github.com/quay/quay/commit/2e882895c9a082baade91c65fe775eb104ed6cfc): Playwright update seed and verify tests. ([#7482](https://github.com/quay/quay/issues/7482))
### [Redhat-3.17] NO-ISSUE: Fix
- [46d443dde](https://github.com/quay/quay/commit/46d443dde4dfde0141a5086f68b68b1e561ab158): redact credentials from global read-only superuser responses ([#7549](https://github.com/quay/quay/issues/7549))
- [637f04c71](https://github.com/quay/quay/commit/637f04c71440717bebad4ef0b5b582edcf734651): fix DOM XSS in OAuth local callback JSON response ([#7539](https://github.com/quay/quay/issues/7539))
- [f414ac4d5](https://github.com/quay/quay/commit/f414ac4d5e954dfb7c54b75d6f8bc7e18d97dbb0): Pin black version to be the same as in precommit hook ([#7516](https://github.com/quay/quay/issues/7516))
### [Redhat-3.17] NO-ISSUE: Fix(CI)
- [272c949ab](https://github.com/quay/quay/commit/272c949abeb3905ee054d8b9e7b81af44556783c): seed confirmed robot team membership for upgrade tests ([#7498](https://github.com/quay/quay/issues/7498))
### [Redhat-3.17] NO-ISSUE: Fix(Playwright)
- [c4df60427](https://github.com/quay/quay/commit/c4df60427760cea4857bd37c67eb508e6d0b45aa): disable path validation in orasAttach ([#7486](https://github.com/quay/quay/issues/7486))
### [Redhat-3.17] NO-ISSUE: Fix(Ssrf)
- [b5975a09f](https://github.com/quay/quay/commit/b5975a09f635fbc63e6506a8012c2440d1d2a9df): proxy-aware validation for mirror and proxy cache ([#7452](https://github.com/quay/quay/issues/7452))
### [Redhat-3.17] NO-ISSUE: Test(Playwright)
- [0649de561](https://github.com/quay/quay/commit/0649de56153bbe27de530e30832040ebe1ac5e2d): tag webhook-receiving specs [@webhook](https://github.com/webhook) ([#7605](https://github.com/quay/quay/issues/7605))
### [Redhat-3.17] PROJQUAY-11177: Fix(Quota)
- [2805cbe1c](https://github.com/quay/quay/commit/2805cbe1c52ba3a7d9dbf0426ec93700a5ac5017): route superuser org quota writes to superuser API ([#7461](https://github.com/quay/quay/issues/7461))
### [Redhat-3.17] PROJQUAY-13418: Fix(Quota)
- [1c3700684](https://github.com/quay/quay/commit/1c3700684d82ca1da9f551a04a12478a66b33bae): allow superusers to manage quota limits ([#7456](https://github.com/quay/quay/issues/7456))
### [Redhat-3.17] PROJQUAY-13437: Fix(Deps)
- [d542dedc6](https://github.com/quay/quay/commit/d542dedc65205428f75a33f4859cd88ab3973def): bump pypdf, urllib3 and other CVE pins ([#7612](https://github.com/quay/quay/issues/7612))
### [Redhat-3.17] PROJQUAY-13454: Fix(Cve)
- [2c29cdf55](https://github.com/quay/quay/commit/2c29cdf55599e097e4f2c79445cf6a9e2da4a0ab): CVE-2026-101918 - PyJWT ([#7572](https://github.com/quay/quay/issues/7572))
### [Redhat-3.17] PROJQUAY-13510: Fix(Build-Logs)
- [461f85c5c](https://github.com/quay/quay/commit/461f85c5c0aa5b2a22b28c2db662ea75ab326f71): serve archived build logs that GCS already decoded ([#7495](https://github.com/quay/quay/issues/7495))
### [Redhat-3.17] PROJQUAY-13512: Groupsync
- [f78297eee](https://github.com/quay/quay/commit/f78297eee0c40c8c0b808cc0c4ebab9ad2c58708): Bulk check team membership against OIDC group list ([#7517](https://github.com/quay/quay/issues/7517))
### [Redhat-3.17] PROJQUAY-13516: Fix
- [b3058bda3](https://github.com/quay/quay/commit/b3058bda39c5ec3c68fc35d04ee961671f7fbe51): Properly parse region_name on RadosGWStorage validation ([#7533](https://github.com/quay/quay/issues/7533))
### [Redhat-3.17] PROJQUAY-13518: Fix
- [20a66c244](https://github.com/quay/quay/commit/20a66c244fb12bbb6930a3388f90580e94f7adf1): Stream non-cached blobs from upstream directly to clients without downloading them first ([#7538](https://github.com/quay/quay/issues/7538))
### [Redhat-3.17] PROJQUAY-13530: Fix(Redis)
- [6602b8980](https://github.com/quay/quay/commit/6602b8980ee1d327a68246040707b6b0e9dcdb5f): Return a fail push only if gcworkers hold the lock ([#7588](https://github.com/quay/quay/issues/7588))
### [Redhat-3.17] PROJQUAY-13533: Fix(Nginx)
- [b3c4a4156](https://github.com/quay/quay/commit/b3c4a415639b0f3631d033aaa2a96aedb3fca4e4): disable gzip on storage proxy blob responses ([#7622](https://github.com/quay/quay/issues/7622))
### [Redhat-3.17] PROJQUAY-13535: Fix(Deps)
- [b60532b87](https://github.com/quay/quay/commit/b60532b87ce550490dc7fd406d33162b96bedac2): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7627](https://github.com/quay/quay/issues/7627))
### [Redhat-3.17] PROJQUAY-13567: Fix(Deps)
- [ff8213510](https://github.com/quay/quay/commit/ff82135109765b7e49c549fcd0caab59bfc75062): bump click to 8.3.3 ([#7653](https://github.com/quay/quay/issues/7653))

<a name="v3.17.5"></a>
## [v3.17.5] - 2026-09-29
### PROJQUAY-12753: Fix(Deps)
- [68ca1b9c0](https://github.com/quay/quay/commit/68ca1b9c071d2fe740d4658e80508746380d8642): update fast-uri to >=3.1.4 for CVE-2026-16221 ([#7011](https://github.com/quay/quay/issues/7011))
### PROJQUAY-12880: Fix(Cve)
- [f89b11c1f](https://github.com/quay/quay/commit/f89b11c1fe7e663b5efae554227e35e844e16750): bump lxml to 6.1.3 for CVE-2026-49825 ([#7244](https://github.com/quay/quay/issues/7244))
### PROJQUAY-12919: Fix(Cve): CVE-2026-84375 Quay/Quay-Rhel9: Js-Yaml
- [681340523](https://github.com/quay/quay/commit/681340523e37905c5a2d801b7c0ee21f74469bec): Denial of Service vulnerability in YAML parsing [quay-3.17] ([#7072](https://github.com/quay/quay/issues/7072))
### PROJQUAY-12964: Fix(Cve)
- [942d2fde6](https://github.com/quay/quay/commit/942d2fde67fce66231eb02e0777925a33b04fc3a): CVE-2026-84292 - bump fast-uri ([#7126](https://github.com/quay/quay/issues/7126))
### [Redhat-3.17] NO-ISSUE: Build(Hermetic)
- [86e7589f6](https://github.com/quay/quay/commit/86e7589f6dc872d00b4157e73f38e0f447115ac6): Add Containerfile.art and ART files for Konflux integration ([#6781](https://github.com/quay/quay/issues/6781))
### [Redhat-3.17] NO-ISSUE: Chore(Ci)
- [6254c506a](https://github.com/quay/quay/commit/6254c506adc3df44edbe46cc5ee28ad498512481): make e2e test coverage check non-blocking ([#7273](https://github.com/quay/quay/issues/7273))
### [Redhat-3.17] NO-ISSUE: Ci
- [bf02079c7](https://github.com/quay/quay/commit/bf02079c772fc102ff09d00bc8de943eecd8949d): consolidate workflows into sentinel gate ([#6295](https://github.com/quay/quay/issues/6295))
### [Redhat-3.17] NO-ISSUE: Ci(Sentinel)
- [afe0fe6c2](https://github.com/quay/quay/commit/afe0fe6c2eb06d979f0032d52686950e4e095bc3): skip web suites for workflow-only changes ([#7270](https://github.com/quay/quay/issues/7270))
### [Redhat-3.17] NO-ISSUE: Feat(Playwright)
- [20eb1ead5](https://github.com/quay/quay/commit/20eb1ead539effc7c85221526a5209c297698163): attach server spans to failed tests and trace API requests ([#7349](https://github.com/quay/quay/issues/7349))
### [Redhat-3.17] NO-ISSUE: Fix(Ci)
- [fc0474c8f](https://github.com/quay/quay/commit/fc0474c8f63522a0f9f8f966f4a66e537b0d8d73): skip the web suite for repo-metadata-only changes ([#7411](https://github.com/quay/quay/issues/7411))
- [198ed7800](https://github.com/quay/quay/commit/198ed7800a276aa591e163db624253c4670ae120): skip the web suite for CI-irrelevant workflow edit. ([#7326](https://github.com/quay/quay/issues/7326))
- [9a3056be4](https://github.com/quay/quay/commit/9a3056be44f6763054dd21b899d5a219309e499c): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6783](https://github.com/quay/quay/issues/6783))
### [Redhat-3.17] NO-ISSUE: Fix(Config)
- [9da354a86](https://github.com/quay/quay/commit/9da354a8692dcf9630647cc3be34776487535d11): map FEATURE_ENABLE_STALE_MPU_CLEANUP as known-unmapped ([#6979](https://github.com/quay/quay/issues/6979))
### [Redhat-3.17] NO-ISSUE: Fix(Config-Tool)
- [1290c7c76](https://github.com/quay/quay/commit/1290c7c763c96b4796bd389abd7068893173153d): bump x/crypto to v0.52.0 and pgx/v5 to v5.9.2 for CVEs ([#7446](https://github.com/quay/quay/issues/7446))
### [Redhat-3.17] NO-ISSUE: Fix(Cve)
- [40bd31c7a](https://github.com/quay/quay/commit/40bd31c7a1af673e26f286ac50d717e995b9dcd5): bump compression to 1.8.2 ([#7222](https://github.com/quay/quay/issues/7222))
- [b512c6a70](https://github.com/quay/quay/commit/b512c6a708785c31a414a30a7071256ac418db22): CVE-2026-73089 - bump browserslist ([#6962](https://github.com/quay/quay/issues/6962))
### [Redhat-3.17] NO-ISSUE: Fix(Cve): CVE-2026-59879
- [2ff099934](https://github.com/quay/quay/commit/2ff099934bf8c1a614460857d496e4f2b018ab5d): Bump immutable to 5.1.9 ([#7113](https://github.com/quay/quay/issues/7113))
### [Redhat-3.17] NO-ISSUE: Fix(Cve): CVE-2026-82417
- [3b899d439](https://github.com/quay/quay/commit/3b899d4399d30aafabb4529c85775f262daae9b9): Bump qs to 6.16.0 ([#7178](https://github.com/quay/quay/issues/7178))
### [Redhat-3.17] NO-ISSUE: Fix(Playwright)
- [d31d1a6f3](https://github.com/quay/quay/commit/d31d1a6f38acc941790bd380d1355f9124b44aa1): raise expanded-view beforeAll timeout and log retry errors ([#7386](https://github.com/quay/quay/issues/7386))
- [aaf7bc2b5](https://github.com/quay/quay/commit/aaf7bc2b518cef6f419cee898af0544dd8e71363): pin CI image Chromium to lockfile version ([#7366](https://github.com/quay/quay/issues/7366))
- [44af2acba](https://github.com/quay/quay/commit/44af2acba6f6da287eba85672529cd658d5cb64f): filter by name in superuser user-management assertions ([#7311](https://github.com/quay/quay/issues/7311))
- [ef36c660c](https://github.com/quay/quay/commit/ef36c660cd66f1dfd27dddc3ae3024ee832c4518): credential the api fixture so the fresh-login retry is armed ([#7304](https://github.com/quay/quay/issues/7304))
- [1bf7c0231](https://github.com/quay/quay/commit/1bf7c02317702e995aceed760526a974a9eb3331): clear leaked theme preference in the auto-theme test ([#7262](https://github.com/quay/quay/issues/7262))
- [6dae1b836](https://github.com/quay/quay/commit/6dae1b836ab280c2cf67969a401a0c76af4ada4f): give each readonly-superuser describe its own org name ([#7254](https://github.com/quay/quay/issues/7254))
### [Redhat-3.17] NO-ISSUE: Optimize
- [ab4f6a354](https://github.com/quay/quay/commit/ab4f6a354e668e2d17eda6d6ea3267347b122339): Read all repo permissions in bulk rather than one at a time ([#7341](https://github.com/quay/quay/issues/7341))
### [Redhat-3.17] NO-ISSUE: Test(Playwright)
- [80722d57b](https://github.com/quay/quay/commit/80722d57bab6d83c68417516b6049453b6a5045e): retry all mail requests ([#7360](https://github.com/quay/quay/issues/7360))
### [Redhat-3.17] PROJQUAY-11393: Test(V2)
- [565793e84](https://github.com/quay/quay/commit/565793e844725897c26b41841ba247e791c72c91): add quota enforcement integration tests for V2 registry push operations ([#7280](https://github.com/quay/quay/issues/7280))
### [Redhat-3.17] PROJQUAY-11441: Fix(Ui)
- [3c860f307](https://github.com/quay/quay/commit/3c860f3078843001ca4f15999c8e263628a6fbaa): permission dropdowns navigate away in Firefox ([#5876](https://github.com/quay/quay/issues/5876))
### [Redhat-3.17] PROJQUAY-11580: Fix(Ui)
- [869c1040d](https://github.com/quay/quay/commit/869c1040debec506eb361bec3800f41fa3efa473): move usage logs chart legend outside chart SVG to prevent overlap ([#6017](https://github.com/quay/quay/issues/6017))
### [Redhat-3.17] PROJQUAY-11682: Fix(Autoprune)
- [00d8d72e2](https://github.com/quay/quay/commit/00d8d72e2605ed4d2b5b06666c1c0ac09576ca07): re-land Cosign tag exclusion with race-safe cascade ([#6990](https://github.com/quay/quay/issues/6990))
### [Redhat-3.17] PROJQUAY-11685: Feat(Ldap)
- [037ae6e31](https://github.com/quay/quay/commit/037ae6e313cbc5dc3930ad852afd038ff7ac3f21): add queue-based admin connection pool ([#6119](https://github.com/quay/quay/issues/6119))
### [Redhat-3.17] PROJQUAY-11934: Fix(Ui)
- [4120c382a](https://github.com/quay/quay/commit/4120c382a1b3b979df9641bf9525ae67294f5e34): import patternfly-charts.css for dark mode chart support ([#7014](https://github.com/quay/quay/issues/7014))
### [Redhat-3.17] PROJQUAY-11975: Fix(Ldap)
- [eaada4556](https://github.com/quay/quay/commit/eaada45562cae4de36bbe3a330746189fd33aa4e): handle single-line trace format in password redaction ([#7401](https://github.com/quay/quay/issues/7401))
### [Redhat-3.17] PROJQUAY-12102: Fix(Web)
- [42319b965](https://github.com/quay/quay/commit/42319b96578dc6ddff5c34a3ab68b26bc3591b68): redesign logo selection for dark mode support ([#6265](https://github.com/quay/quay/issues/6265))
### [Redhat-3.17] PROJQUAY-12199: Fix(Proxy)
- [9a185fc87](https://github.com/quay/quay/commit/9a185fc87f220cb4dc8e44581a27ee46654678ae): serve cached images when upstream registry is unavailable ([#6456](https://github.com/quay/quay/issues/6456))
### [Redhat-3.17] PROJQUAY-12223: Fix(Referrers)
- [d585dbb25](https://github.com/quay/quay/commit/d585dbb259681ff6c471294d703b3cc7cc6ab3f7): invalidate cache on manifest push with subject ([#7268](https://github.com/quay/quay/issues/7268))
### [Redhat-3.17] PROJQUAY-12461: Fix(Cve)
- [8b8886baf](https://github.com/quay/quay/commit/8b8886baf00a285a5f168a92d052518894b79269): CVE-2026-69153 - postcss ([#6939](https://github.com/quay/quay/issues/6939))
### [Redhat-3.17] PROJQUAY-12476: Fix(Cve)
- [e41aa88a4](https://github.com/quay/quay/commit/e41aa88a499a7fb5feca55e0e8ef1799fb209819): CVE-2026-44705 - tmp ([#6845](https://github.com/quay/quay/issues/6845))
### [Redhat-3.17] PROJQUAY-12516: Deps
- [a6751766b](https://github.com/quay/quay/commit/a6751766b8dd64f318c01c4ea3db73e7963d74fb): Bump soupsieve to 2.8.4 ([#6878](https://github.com/quay/quay/issues/6878))
### [Redhat-3.17] PROJQUAY-12554: Fix(Api)
- [674daa016](https://github.com/quay/quay/commit/674daa0163ef45687da89ea88d5077c008ac5777): hide robot account tokens from global readonly superusers ([#6761](https://github.com/quay/quay/issues/6761))
### [Redhat-3.17] PROJQUAY-12588: Fix(Cve)
- [7afe066e7](https://github.com/quay/quay/commit/7afe066e7fc9ce9541edfb823b2a785128910a73): CVE-2026-56852 - x/text bump ([#6823](https://github.com/quay/quay/issues/6823))
### [Redhat-3.17] PROJQUAY-12635: Fix
- [d0590dfe8](https://github.com/quay/quay/commit/d0590dfe875d3c6a470b0c745b14389a035e6562): Set secscan endpoint to explicitly communicate via HTTP/1.1 ([#6807](https://github.com/quay/quay/issues/6807))
### [Redhat-3.17] PROJQUAY-12738: Fix(Cve)
- [f68eda74d](https://github.com/quay/quay/commit/f68eda74ddb6e0305f85fb92c18a67a48ba85bef): CVE-2026-67320 - bump axios to 1.19.0 ([#6921](https://github.com/quay/quay/issues/6921))
### [Redhat-3.17] PROJQUAY-12792: Fix
- [5bc549c5a](https://github.com/quay/quay/commit/5bc549c5a471f093ed93d5d3e5f78d566a96f66e): Clean up orphaned multipart uploads as part of blob cleanup ([#6974](https://github.com/quay/quay/issues/6974))
### [Redhat-3.17] PROJQUAY-12852: Fix(Cve)
- [9c3de4a35](https://github.com/quay/quay/commit/9c3de4a3528f22d30d352b58572c6b33d530292f): CVE-2026-54770 - bump WebOb ([#7090](https://github.com/quay/quay/issues/7090))
### [Redhat-3.17] PROJQUAY-12884: Chore(Playwright)
- [35d3016fd](https://github.com/quay/quay/commit/35d3016fdb661f4f98538a361733e132782b085f): add registry clis and shared browsers to the e2e runner image ([#7029](https://github.com/quay/quay/issues/7029))
### [Redhat-3.17] PROJQUAY-13134: Fix
- [05a127e57](https://github.com/quay/quay/commit/05a127e57b69a88fca70a75335fc044d88326907): Ensure that we use Redis connection pooling on user events and pull metrics ([#7063](https://github.com/quay/quay/issues/7063))
### [Redhat-3.17] PROJQUAY-13273: Fix(Playwright)
- [04012e32a](https://github.com/quay/quay/commit/04012e32ae7ddd45f016521657834c579dd2956f): route superuser build GET through fresh-login retry ([#7247](https://github.com/quay/quay/issues/7247))
### [Redhat-3.17] PROJQUAY-13321: Fix(Build-Logs)
- [b9036342f](https://github.com/quay/quay/commit/b9036342feb456d384da0f6af3b2e3ee3782bc8e): handle archived logs in superuser build logs page ([#7241](https://github.com/quay/quay/issues/7241))
### [Redhat-3.17] PROJQUAY-13330: Fix(Ui)
- [05d5c9cfa](https://github.com/quay/quay/commit/05d5c9cfa0744a75d5909584163e66ceca94a574): Quay UI does not display shield icon for images signed with cosign ([#7258](https://github.com/quay/quay/issues/7258))
### [Redhat-3.17] PROJQUAY-13336: Fix(Quota)
- [1927b03fa](https://github.com/quay/quay/commit/1927b03fac66df546c4fe795abed9a15759a6023): cancel rejected blob uploads ([#7287](https://github.com/quay/quay/issues/7287))
### [Redhat-3.17] PROJQUAY-13368: Fix(Expiry)
- [da54bad7c](https://github.com/quay/quay/commit/da54bad7c0b658da176c723b7b7dce3f75a64c84): Set temp tag and blob expiry to 6 hours by default ([#7376](https://github.com/quay/quay/issues/7376))
### [Redhat-3.17] PROJQUAY-13369: Optimize
- [f270297df](https://github.com/quay/quay/commit/f270297df3f1127cd3ba23d13f2f9ba1a17ae3a3): Do not run expensive quota lookups when not needed ([#7347](https://github.com/quay/quay/issues/7347)) ([#7378](https://github.com/quay/quay/issues/7378))
### [Redhat-3.17] PROJQUAY-13376: Fix(Ui)
- [392286e81](https://github.com/quay/quay/commit/392286e81cbe75ae4930e4cc79692c338e355c05): Add proper verification to tag modal ([#7405](https://github.com/quay/quay/issues/7405))
### [Redhat-3.17] PROJQUAY-13377: Fix(Ui)
- [e4b2d4926](https://github.com/quay/quay/commit/e4b2d4926876e0919adb5472981d280f9cec96e0): Ensure we verify robot name/description during creation in the modal dialog ([#7407](https://github.com/quay/quay/issues/7407))
### [Redhat-3.17] PROJQUAY-13378: Fix(Ui)
- [be3a1725a](https://github.com/quay/quay/commit/be3a1725af4660754417162e7b9b45c7a1f32666): treat unauthorized email as unverified, not an error ([#7408](https://github.com/quay/quay/issues/7408))
### [Redhat-3.17] PROJQUAY-13396: Fix(Registry)
- [299f7a841](https://github.com/quay/quay/commit/299f7a841a87d74968827abf63cc2ca622b06ee3): bound BLOB_DELETE lock wait and stop re-acquiring in the fallback ([#7441](https://github.com/quay/quay/issues/7441))
### [Redhat-3.17] PROJQUAY-8272: Fix(Oci)
- [2fe0ae7ab](https://github.com/quay/quay/commit/2fe0ae7ab85d31004106ef7638ae503ac97f6ae6): skip label validation for nested manifest indexes ([#7292](https://github.com/quay/quay/issues/7292))
### [Redhat-3.17] PROJQUAY-9998: Feat(Secscan)
- [937b6eff9](https://github.com/quay/quay/commit/937b6eff9ab061178da2afd276b4886a1556789a): add retry limiting via metadata_json ([#6659](https://github.com/quay/quay/issues/6659))
### [Redhat-3.17] QUAYIO-2123: Fix
- [6f7ba5ad2](https://github.com/quay/quay/commit/6f7ba5ad2e669fb721f3312ce9b8f18eb4fa1d97): platform KeyError ([#6803](https://github.com/quay/quay/issues/6803))
### [Redhat-3.17] QUAYIO-2123: Fix(#6768)
- [a3aab697e](https://github.com/quay/quay/commit/a3aab697e663710a692dccf050c2b39f12d07af1): use defensive .get() ([#6801](https://github.com/quay/quay/issues/6801))
### [Redhat-3.17] QUAYIO-2183: Fix(Logging)
- [d251c4dd4](https://github.com/quay/quay/commit/d251c4dd4a63a4c67ea8b8617ac8e8c2d4965ca8): downgrade client-caused bearer token errors from ERROR to WARNING ([#7330](https://github.com/quay/quay/issues/7330))

<a name="v3.17.4"></a>
## [v3.17.4] - 2026-08-05
### Chore(Deps)
- [d63baa2b8](https://github.com/quay/quay/commit/d63baa2b8159dbd0753059c4a182d00bb10dcbf5): update go version to 1.25.0 (PROJQUAY-11712) ([#6305](https://github.com/quay/quay/issues/6305))
### PROJQUAY-11598: Fix(Cve)
- [d34623a20](https://github.com/quay/quay/commit/d34623a20473def1726d5f039da4eb64eec65d7e): CVE-2026-44432 - urllib3 ([#6081](https://github.com/quay/quay/issues/6081))
### PROJQUAY-11665: Fix(Cve)
- [f31c2aeec](https://github.com/quay/quay/commit/f31c2aeecab4a9c084fc9c86404ebf5393592efb): CVE-2026-6322 - FastUri ([#6166](https://github.com/quay/quay/issues/6166))
### PROJQUAY-11677: Fix(Cve)
- [29e503b05](https://github.com/quay/quay/commit/29e503b05985aafb360e4e18acb406c9b62c06f0): CVE-2026-48526 - PyJWT [redhat-3.17] ([#6106](https://github.com/quay/quay/issues/6106))
### PROJQUAY-11735: Fix(Cve)
- [480e11f80](https://github.com/quay/quay/commit/480e11f80509f90d4fed0736eb8e23dfec8b4455): CVE-2026-9277 - shell-quote ([#6168](https://github.com/quay/quay/issues/6168))
### PROJQUAY-12317: Chore(Deps)
- [ef71dd6f2](https://github.com/quay/quay/commit/ef71dd6f25a541ee280315986c4732fe032d13ea): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59885 ([#6567](https://github.com/quay/quay/issues/6567))
### PROJQUAY-12355: Fix(Mirroring)
- [124182e9d](https://github.com/quay/quay/commit/124182e9d5baa2a4a056ce969d4bbfec913cea44): prevent SSRF in repository sources ([#6725](https://github.com/quay/quay/issues/6725))
### PROJQUAY-12402: Chore(Deps)
- [2f8f9f7f6](https://github.com/quay/quay/commit/2f8f9f7f665b32830e07b87501995be66cc0f55d): override brace-expansion to address CVE-2026-13149 ([#6691](https://github.com/quay/quay/issues/6691))
### [Redhat-3.17] NO-ISSUE: Chore(Config-Tool)
- [167262e23](https://github.com/quay/quay/commit/167262e23c860118da35d7398de966cd2b92c316): update Go base image to 1.25.11-alpine3.24 ([#6243](https://github.com/quay/quay/issues/6243))
### [Redhat-3.17] NO-ISSUE: Chore(Test)
- [d25bd1b20](https://github.com/quay/quay/commit/d25bd1b20e773714dfc144b75dcff827f352a94e): backport Playwright tests from master ([#6117](https://github.com/quay/quay/issues/6117))
### [Redhat-3.17] NO-ISSUE: Chore(Web)
- [609ce9cad](https://github.com/quay/quay/commit/609ce9cad9d4b237e39b43aaa0a3ca3d6839ad54): remove Cypress and all associated infrastructure ([#6142](https://github.com/quay/quay/issues/6142))
### [Redhat-3.17] NO-ISSUE: Ci
- [ad60ff608](https://github.com/quay/quay/commit/ad60ff608715c441ae69dc688aab6c001dc6436a): move vpc sg rule cleanup to dedicated workflow job ([#6206](https://github.com/quay/quay/issues/6206))
### [Redhat-3.17] NO-ISSUE: Feat(Buildman)
- [ed510b56a](https://github.com/quay/quay/commit/ed510b56a234ba834e2e62a93af2f419db72afbe): enable container builds in CI with PopenExecutor ([#6140](https://github.com/quay/quay/issues/6140))
### [Redhat-3.17] NO-ISSUE: Fix
- [65acd6102](https://github.com/quay/quay/commit/65acd610222934b37d0887f09b38e294a4721214): prevent deadlock in test_has_garbage under parallel execution (PROJQUAY-11089) ([#6232](https://github.com/quay/quay/issues/6232))
### [Redhat-3.17] NO-ISSUE: Fix(Playwright)
- [dad7bd3fa](https://github.com/quay/quay/commit/dad7bd3fa507c181de378c77091243387a4c87bd): update BUSYBOX_IMAGE to valid digest ([#6550](https://github.com/quay/quay/issues/6550))
- [fb14ae78e](https://github.com/quay/quay/commit/fb14ae78e0495527bf0fb5162e23726566e115c0): use networkidle to fix flaky ui-toggle test ([#6125](https://github.com/quay/quay/issues/6125))
### [Redhat-3.17] NO-ISSUE: Fix(Test)
- [3f7ae5156](https://github.com/quay/quay/commit/3f7ae5156b8311865d9e97c477d4b504b2af68ed): click sort button inside column header in builds test ([#6242](https://github.com/quay/quay/issues/6242))
- [f4e98a3f8](https://github.com/quay/quay/commit/f4e98a3f843e96a3bd9bacaaeca9f5403eb43c6e): make builds sort test resilient to identical timestamps ([#6202](https://github.com/quay/quay/issues/6202))
- [4aecbaf9a](https://github.com/quay/quay/commit/4aecbaf9aabb1d45626db26e895cb821305d085b): isolate autoprune user-namespace tests with freshUser fixture ([#6201](https://github.com/quay/quay/issues/6201))
- [d52c9c000](https://github.com/quay/quay/commit/d52c9c000c56952029316f045c33ce5abc01c4d9): fix flaky geo-rep and LDAP sync Playwright tests ([#6139](https://github.com/quay/quay/issues/6139))
### [Redhat-3.17] NO-ISSUE: Fix(Web)
- [2e7d09dcd](https://github.com/quay/quay/commit/2e7d09dcd0d9c7b78082ad471fe203e992da62c1): regenerate package-lock.json with resolved URLs ([#6423](https://github.com/quay/quay/issues/6423))
### [Redhat-3.17] NO-ISSUE: Test(Auth)
- [9da87838c](https://github.com/quay/quay/commit/9da87838ccffbe855246ea0b82e0bf4f3fe28456): add LDAP team sync Playwright E2E tests ([#6138](https://github.com/quay/quay/issues/6138))
### [Redhat-3.17] NO-ISSUE: Test(Mailpit)
- [b1ec6c3fc](https://github.com/quay/quay/commit/b1ec6c3fcf7c73660a2c8120227213d220c35d6f): override api url ([#6264](https://github.com/quay/quay/issues/6264))
### [Redhat-3.17] NO-ISSUE: Test(Playwright)
- [7b822c285](https://github.com/quay/quay/commit/7b822c28561b23fbdb79c18a5ba676bad642b5c9): replace podman image helpers ([#6412](https://github.com/quay/quay/issues/6412))
- [1784a92cc](https://github.com/quay/quay/commit/1784a92cc58a30a25d91a5cc1647b11c9b105e22): align container helper context ([#6411](https://github.com/quay/quay/issues/6411))
### [Redhat-3.17] PROJQUAY-11180: Fix(Proxy)
- [f8c0947ce](https://github.com/quay/quay/commit/f8c0947ceb6ba092b654cfc9879f5525910a64c9): prevent SSRF in proxy cache upstream registry configuration ([#6413](https://github.com/quay/quay/issues/6413))
### [Redhat-3.17] PROJQUAY-11583: Feat(Test)
- [1686a3a1a](https://github.com/quay/quay/commit/1686a3a1aa54bfd40524e2fce376b041eb0d779e): add geo-replication e2e testing with Garage S3 ([#6051](https://github.com/quay/quay/issues/6051))
### [Redhat-3.17] PROJQUAY-11688: Gc
- [22d9c2113](https://github.com/quay/quay/commit/22d9c211330ef9c38b4b95bd1325c6ae6b21dc96): Optimize deletion queries ([#6149](https://github.com/quay/quay/issues/6149))
### [Redhat-3.17] PROJQUAY-11689: Oci
- [f448c6f12](https://github.com/quay/quay/commit/f448c6f12f4b720b88b01ab4880a2e78d052155b): Fix lazy manifest loader for OCI images to properly accept mixed indexes ([#6122](https://github.com/quay/quay/issues/6122))
### [Redhat-3.17] PROJQUAY-11692: Fix(Superuser)
- [4e97f23e6](https://github.com/quay/quay/commit/4e97f23e6d0783d81cd781d03935dc0b4d575793): fix BuildTrigger.to_dict() AttributeError and BuildLogs loading race ([#6147](https://github.com/quay/quay/issues/6147))
### [Redhat-3.17] PROJQUAY-11712: Deps
- [68418d5b8](https://github.com/quay/quay/commit/68418d5b824c8abf7f175c7abc8a0c2464731e33): Bump golang.org/x/net to version 0.55.0 ([#6239](https://github.com/quay/quay/issues/6239))
### [Redhat-3.17] PROJQUAY-11718: Fix(Cve)
- [dc17473d4](https://github.com/quay/quay/commit/dc17473d4597c031fda07903b919b1dbedbf1cdc): CVE-2026-10143 - kafka-python bump ([#6193](https://github.com/quay/quay/issues/6193))
### [Redhat-3.17] PROJQUAY-11723: Test(Playwright/Notifications)
- [6712ffe6b](https://github.com/quay/quay/commit/6712ffe6bb47775071663b35095e480a87d763ac): add build notification delivery tests ([#6141](https://github.com/quay/quay/issues/6141))
### [Redhat-3.17] PROJQUAY-11764: Chore(Web)
- [34aa42689](https://github.com/quay/quay/commit/34aa426897272d705b9ecb33796107f1f2fc5359): bump axios to 1.16.1 ([#6173](https://github.com/quay/quay/issues/6173))
### [Redhat-3.17] PROJQUAY-11855: Permissions
- [2ebd50058](https://github.com/quay/quay/commit/2ebd500581ce18a008e845346ecbaf1485b9e595): Optimize loading of permissions on UI login ([#6229](https://github.com/quay/quay/issues/6229))
### [Redhat-3.17] PROJQUAY-11872: Fix(Cve)
- [f12a0eb22](https://github.com/quay/quay/commit/f12a0eb227599826feaf31d3c8b1cc22ac6be269): CVE-2026-12143 - form-data ([#6250](https://github.com/quay/quay/issues/6250))
### [Redhat-3.17] PROJQUAY-11947: Test(E2e)
- [878067288](https://github.com/quay/quay/commit/8780672887970ab9ea6b8bce9363b265a7446081): add real export delivery tests for usage logs ([#6227](https://github.com/quay/quay/issues/6227))
### [Redhat-3.17] PROJQUAY-11956: Fix(Web)
- [d9d5b4750](https://github.com/quay/quay/commit/d9d5b4750031623e25f10fad57692780a603e58e): disable quota fetch when feature is off ([#6238](https://github.com/quay/quay/issues/6238))
### [Redhat-3.17] PROJQUAY-11963: Deps
- [2ee7c39fa](https://github.com/quay/quay/commit/2ee7c39fa8f06d31dcefdfa707ead724069d8a6b): bump sanitize-html to 2.17.5 ([#6354](https://github.com/quay/quay/issues/6354))
### [Redhat-3.17] PROJQUAY-12000: Fix(Config-Tool)
- [948603acd](https://github.com/quay/quay/commit/948603acd63aeb34a3c9b45bccce9e6a00698878): s3 validator always uses https matching python backend ([#6245](https://github.com/quay/quay/issues/6245))
### [Redhat-3.17] PROJQUAY-12153: Fix(Cve)
- [fcbaa6c53](https://github.com/quay/quay/commit/fcbaa6c53e72c06d374cde81f56082ee3a0c6bbb): CVE-2026-13676  - FastUri ([#6337](https://github.com/quay/quay/issues/6337))
### [Redhat-3.17] PROJQUAY-12215: Chore(Deps)
- [304189899](https://github.com/quay/quay/commit/30418989903f00135dee8e22b145eb98776f4ce5): override js-yaml to address CVE-2026-59869 ([#6674](https://github.com/quay/quay/issues/6674))
### [Redhat-3.17] PROJQUAY-12227: Fix(Ui)
- [11d92272f](https://github.com/quay/quay/commit/11d92272f784c011700404c326675a587c412c74): correct same repo name tag breadcrumb paths ([#6518](https://github.com/quay/quay/issues/6518))
### [Redhat-3.17] PROJQUAY-12333: Chore(Deps)
- [a389a5adb](https://github.com/quay/quay/commit/a389a5adbb9595b0270a28d40e160e923b7f5780): Bump pillow to 12.3.0 ([#6618](https://github.com/quay/quay/issues/6618))
### [Redhat-3.17] PROJQUAY-12393: Fix(Ui)
- [3ccc0123c](https://github.com/quay/quay/commit/3ccc0123c2bf068a429d6a47e85e0c923d3b39b6): match domainRoute keywords as path segments ([#6636](https://github.com/quay/quay/issues/6636))
### [Redhat-3.17] PROJQUAY-12416: Fix(Mirroring)
- [47f6167d0](https://github.com/quay/quay/commit/47f6167d08c55b84ae30c6adc10a69f94f481f77): use separate authfiles for same-registry mirror ([#6670](https://github.com/quay/quay/issues/6670))

<a name="v3.17.3"></a>
## [v3.17.3] - 2026-06-04
### NO-ISSUE: Docs(Changelog)
- [d1f24dc5d](https://github.com/quay/quay/commit/d1f24dc5dbff540cf0f7a4b3a5fdfd45883b4300): update CHANGELOG for v3.17.3 ([#6100](https://github.com/quay/quay/issues/6100))
### [Redhat-3.17] PROJQUAY-10909: Gc
- [0ae93fc7a](https://github.com/quay/quay/commit/0ae93fc7abd6cce69b92e0d403ec1bba0a1af8bf): Fix race conditions in proxy cache and GC code ([#5461](https://github.com/quay/quay/issues/5461))
### [Redhat-3.17] PROJQUAY-11235: Fix(Templates)
- [cd281df35](https://github.com/quay/quay/commit/cd281df35246433138d8f025a194321f26d98270): remove hardcoded external CDN references ([#6060](https://github.com/quay/quay/issues/6060))
### [Redhat-3.17] PROJQUAY-11586: Nginx
- [07428bcab](https://github.com/quay/quay/commit/07428bcab044b1d1a9e9386a23505f24dd231353): Add proper forwarding of IP addresses when nginx is bound to 8080 ([#6037](https://github.com/quay/quay/issues/6037))

<a name="v3.17.2"></a>
## [v3.17.2] - 2026-05-27
### NO-ISSUE: Chore
- [89f6574c4](https://github.com/quay/quay/commit/89f6574c47ccc7c227992e1eb53fd15cca17e436): adding resolved links back into web/package-lock.json ([#6034](https://github.com/quay/quay/issues/6034))
### NO-ISSUE: Chore(Ci)
- [0a3f38e3f](https://github.com/quay/quay/commit/0a3f38e3f0c88da2456941e5c04d95ef305495d0): backport GitHub Actions workflow changes to redhat-3.17 ([#5977](https://github.com/quay/quay/issues/5977))
### NO-ISSUE: Chore(Deps)
- [7a2eb7ca9](https://github.com/quay/quay/commit/7a2eb7ca97330ed42a7e5a209f041d612bb1f908): Regenerate requirements-build.txt for redhat-3.17 ([#5777](https://github.com/quay/quay/issues/5777))
### NO-ISSUE: Fix(Web)
- [836484415](https://github.com/quay/quay/commit/83648441564cf2dfb760a10694611760bce4e41b): restore pinned versions in package-lock.json with resolved URLs ([#6035](https://github.com/quay/quay/issues/6035))
### PROJQUAY-11345: Chore(Deps)
- [3c11703ec](https://github.com/quay/quay/commit/3c11703ec7fb44534a1c9e2eee8e6e02d88117ad): bump pillow and follow-redirects [redhat-3.17] ([#5968](https://github.com/quay/quay/issues/5968))
### [Redhat-3.17] NO-ISSUE: Chore(Testing)
- [6291b2b24](https://github.com/quay/quay/commit/6291b2b248be216a10589d92358b86176ba10197): Adding additional e2e tests ([#6000](https://github.com/quay/quay/issues/6000)) ([#6047](https://github.com/quay/quay/issues/6047))
### [Redhat-3.17] NO-ISSUE: Chore(Web)
- [b94acc64d](https://github.com/quay/quay/commit/b94acc64db2785fd5c70f76d2a33f89650d20d43): add Phase 8b Vitest unit tests for 12 remaining hooks ([#5939](https://github.com/quay/quay/issues/5939))
### [Redhat-3.17] NO-ISSUE: Test(Api)
- [e771c1744](https://github.com/quay/quay/commit/e771c174466a3e63d7dc7ccd0ce1f80bb4ec65c9): backport Playwright API test ports ([#5825](https://github.com/quay/quay/issues/5825))
### [Redhat-3.17] NO-ISSUE: Test(E2e)
- [cc564df22](https://github.com/quay/quay/commit/cc564df2216fa960db4e71e91e58bbdecbf66c4c): backport Cypress to Playwright e2e test migrations ([#5824](https://github.com/quay/quay/issues/5824))
### [Redhat-3.17] NO-ISSUE: Test(Web)
- [58e98609f](https://github.com/quay/quay/commit/58e98609f5fb7cc0e882dc04e0a196a0009693ae): migrate marketplace Cypress tests to Playwright ([#6019](https://github.com/quay/quay/issues/6019))
- [d276390c3](https://github.com/quay/quay/commit/d276390c317e1320df40d6cc874062ac710393e6): partial migration of superuser-build-logs Cypress tests to Playwright ([#5996](https://github.com/quay/quay/issues/5996))
- [d09e5cad4](https://github.com/quay/quay/commit/d09e5cad4f548fca21be811716b469e946b0b208): backport Playwright tests from master ([#5879](https://github.com/quay/quay/issues/5879))
- [0a820ad0e](https://github.com/quay/quay/commit/0a820ad0e5119772ae537271e4fd4145bbbca9ea): add Playwright e2e tests for full React UI coverage ([#5840](https://github.com/quay/quay/issues/5840))
- [74cfc5577](https://github.com/quay/quay/commit/74cfc55770dbd1fa58585557b2a5a690d31179e2): add Phase 7 unit tests for components with logic ([#5831](https://github.com/quay/quay/issues/5831))
- [7f1a20828](https://github.com/quay/quay/commit/7f1a2082813c432f982c9952769e2bad43318954): backport Vitest unit testing framework and phases 2-6 ([#5826](https://github.com/quay/quay/issues/5826))
- [293f323ac](https://github.com/quay/quay/commit/293f323ac8e409e21aa0635fc51172309d1a1f66): migrate Phase 1 UI e2e tests from Cypress to Playwright ([#5821](https://github.com/quay/quay/issues/5821))
### [Redhat-3.17] PROJQUAY-10982: Fix(Data)
- [1eaaa9885](https://github.com/quay/quay/commit/1eaaa9885e6609636bd145c80902fd11725df8a2): exclude deleted repos from org mirror validation ([#5754](https://github.com/quay/quay/issues/5754))
### [Redhat-3.17] PROJQUAY-11175: Fix
- [64dfb638e](https://github.com/quay/quay/commit/64dfb638e1e17014fe7e3b3da140701ec6573cff): prevent infinite loop when cancelling org mirror sync ([#5632](https://github.com/quay/quay/issues/5632))
### [Redhat-3.17] PROJQUAY-11190: Fix(Data)
- [448326c8a](https://github.com/quay/quay/commit/448326c8a47a739a4daafd3fc227a8c88f475af3): prevent RCE via unsafe pickle deserialization ([#5998](https://github.com/quay/quay/issues/5998))
### [Redhat-3.17] PROJQUAY-11205: Fix(Auth)
- [4c35d0484](https://github.com/quay/quay/commit/4c35d04843f6a27a98f0d9243fe0dd9720012321): accept RFC 9068 at+jwt tokens in is_jwt routing ([#5664](https://github.com/quay/quay/issues/5664))
### [Redhat-3.17] PROJQUAY-11208
- [328304d13](https://github.com/quay/quay/commit/328304d1300c94c26d73f88939c6445a06e94346): fix CVE-2026-29074 ([#5755](https://github.com/quay/quay/issues/5755))
### [Redhat-3.17] PROJQUAY-11236: Fix(Web)
- [3dd450c74](https://github.com/quay/quay/commit/3dd450c74438a5a3f1ee4229f71acb81805933c9): isolate search state in robot account wizard ([#5689](https://github.com/quay/quay/issues/5689))
### [Redhat-3.17] PROJQUAY-11258: Fix(Actionlog)
- [208cca0fb](https://github.com/quay/quay/commit/208cca0fb0fe177c268d613c77728a567559c83b): LogRotateWorker fails to archive logs due to a `TypeError` in `distributedstorage.py` ([#5694](https://github.com/quay/quay/issues/5694))
### [Redhat-3.17] PROJQUAY-11276: Deps
- [0c2ce400c](https://github.com/quay/quay/commit/0c2ce400cdf8802c9b17a18e7017b6ad40cef45f): updated pyOpenSSL to 26.0.0 ([#5699](https://github.com/quay/quay/issues/5699))
### [Redhat-3.17] PROJQUAY-11277: Deps
- [cfe819f0c](https://github.com/quay/quay/commit/cfe819f0c0d7b15ad3b322b9b7bb43c62e65edbd): Bump pgx to v5 [master] ([#5700](https://github.com/quay/quay/issues/5700))
### [Redhat-3.17] PROJQUAY-11286: Chore(Web)
- [76b4b059a](https://github.com/quay/quay/commit/76b4b059abcbfeeee82d06738152c8a42de574d4): bump axios to 1.15.0 ([#5948](https://github.com/quay/quay/issues/5948))
### [Redhat-3.17] PROJQUAY-11297: Fix(Web)
- [577d7bf5c](https://github.com/quay/quay/commit/577d7bf5c4f0ad55f3b350a1bf7b9d4bb50a4053): use PatternFly background token instead of hardcoded dark color ([#5710](https://github.com/quay/quay/issues/5710))
### [Redhat-3.17] PROJQUAY-11330: Fix(Web)
- [1a684fb1e](https://github.com/quay/quay/commit/1a684fb1e4042b3545f752298eb9bcfa7e912966): add 10 missing log kinds to usage logs chart ([#5764](https://github.com/quay/quay/issues/5764))
### [Redhat-3.17] PROJQUAY-11332: Fix(Config-Tool)
- [bdffc1421](https://github.com/quay/quay/commit/bdffc1421f9a3a2ebe18b58d83838bb2ed1b2213): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5767](https://github.com/quay/quay/issues/5767))
### [Redhat-3.17] PROJQUAY-11333: Fix
- [3023784a1](https://github.com/quay/quay/commit/3023784a11740e65a81dd7fd375927fe762e38f0): invalid detection of artifacts and OCI images ([#5768](https://github.com/quay/quay/issues/5768))
### [Redhat-3.17] PROJQUAY-11374: Fix(Ui)
- [117743990](https://github.com/quay/quay/commit/1177439900d6afbbfd8ab196d5232cbac08b9c96): allow selecting None in robot wizard permission dropdown ([#5803](https://github.com/quay/quay/issues/5803))
### [Redhat-3.17] PROJQUAY-11382: Fix(Org-Mirror)
- [9234dd768](https://github.com/quay/quay/commit/9234dd7681fa2d5c036824f497291b0c2472b8a5): reset repository state when deleting org mirror config ([#5810](https://github.com/quay/quay/issues/5810))
### [Redhat-3.17] PROJQUAY-11404: Deps
- [fbf298324](https://github.com/quay/quay/commit/fbf29832413bf990e558ed38cb36f0ff7e16f239): Bump go-jose to v4.1.4 ([#5829](https://github.com/quay/quay/issues/5829))
### [Redhat-3.17] PROJQUAY-11414: Fix(Mirror)
- [b3d00cb79](https://github.com/quay/quay/commit/b3d00cb79c5deb013e8bfa0407d09e6691f3e68a): schedule cancelled repos as SYNC_NOW on next cycle ([#5837](https://github.com/quay/quay/issues/5837))
### [Redhat-3.17] PROJQUAY-11422: Fix(Security)
- [694cbad9d](https://github.com/quay/quay/commit/694cbad9db9e6885538e8baa9adee3d79ce1516e): CVE-2026-33894 ([#5992](https://github.com/quay/quay/issues/5992))
### [Redhat-3.17] PROJQUAY-11442: Fix(Ui)
- [aa5989ad5](https://github.com/quay/quay/commit/aa5989ad55e5c89940d34f0eb96a11c5e505577e): fix manifest track line on unrelated pages ([#5883](https://github.com/quay/quay/issues/5883))
### [Redhat-3.17] PROJQUAY-11474: Chore(Web)
- [76a500f59](https://github.com/quay/quay/commit/76a500f5996c92226ec83e842df68a8bcd6fbe8b): remove es5-ext transitive dependency ([#6006](https://github.com/quay/quay/issues/6006))
- [a0cfe154c](https://github.com/quay/quay/commit/a0cfe154cede4eb218c0dd14ab5a2a29adbc8606): remove es5-ext transitive dependency ([#5897](https://github.com/quay/quay/issues/5897))
### [Redhat-3.17] PROJQUAY-11476: Fix(Security)
- [d21412e2b](https://github.com/quay/quay/commit/d21412e2b4204a10c055bedaa865715608954196): CVE-2026-33894 ([#5908](https://github.com/quay/quay/issues/5908))
### [Redhat-3.17] PROJQUAY-11485: Fix(Web)
- [0f0d78b65](https://github.com/quay/quay/commit/0f0d78b6565e326c057fe0dd19b4d63e81a38ffb): treat all 4xx as org-mirror-not-configured in proxy cache UI ([#5928](https://github.com/quay/quay/issues/5928))
### [Redhat-3.17] PROJQUAY-11493: Chore(Web)
- [5206f228a](https://github.com/quay/quay/commit/5206f228a52bc3086db8976d0536cd82ffa1387c): bump axios to 1.15.2 ([#5995](https://github.com/quay/quay/issues/5995))
### [Redhat-3.17] PROJQUAY-11502: Fix(Ui)
- [179de5eb7](https://github.com/quay/quay/commit/179de5eb7c45b0e858bee1b7299b9dbb391a9c19): show empty state instead of spinner when repository search has no results ([#5940](https://github.com/quay/quay/issues/5940))
### [Redhat-3.17] PROJQUAY-11504: Fix(Mirror)
- [e4efc9496](https://github.com/quay/quay/commit/e4efc9496099bb84df3414aaa7226de93d29702a): fix cancel mirror log showing null and Not applicable ([#5941](https://github.com/quay/quay/issues/5941))
### [Redhat-3.17] PROJQUAY-11513: Chore(Deps)
- [bad892c7f](https://github.com/quay/quay/commit/bad892c7fc3b4089c0d7794f61c706e23ccb8070): Bump cryptography to version 46.0.7 ([#5984](https://github.com/quay/quay/issues/5984))
### [Redhat-3.17] PROJQUAY-11523: Fix(Mirroring)
- [534546621](https://github.com/quay/quay/commit/53454662194ac95e0b2615bcc9f5516821b830c8): prevent credential wipe on mirror config update ([#5962](https://github.com/quay/quay/issues/5962))
### [Redhat-3.17] PROJQUAY-11532: Fix(Nginx)
- [b9981e54d](https://github.com/quay/quay/commit/b9981e54ddb3c41e2a671c9cc9882421e92e9ecd): return 502 instead of 404 when backend is unreachable ([#5965](https://github.com/quay/quay/issues/5965))
### [Redhat-3.17] PROJQUAY-11543: Fix(Auth)
- [eb679260b](https://github.com/quay/quay/commit/eb679260bd20ec026451ed714b46fdf6b1f9d95a): OIDCUsers.has_password_set returns False to bypass fresh-login check ([#5969](https://github.com/quay/quay/issues/5969))

<a name="v3.17.1"></a>
## [v3.17.1] - 2026-04-03
### NO-ISSUE: Chore
- [6903a3a8a](https://github.com/quay/quay/commit/6903a3a8aa7c9a6e0aa7a70b55ff37d167e80bdc): v3.17.1 Changelog Bump ([#5666](https://github.com/quay/quay/issues/5666))
### NO-ISSUE: Fix(Ci)
- [1684b6df2](https://github.com/quay/quay/commit/1684b6df23ce08d3af15d9370d3b8ec84ff13c95): add missing POSTGRES_PASSWORD for clair-db ([#5561](https://github.com/quay/quay/issues/5561))
### PROJQUAY-10999: Chore
- [91c3e27a8](https://github.com/quay/quay/commit/91c3e27a830363ea83fd6f2ba3e795b947c497b1): fix CVE-2026-30922 in pyasn1 ([#5520](https://github.com/quay/quay/issues/5520))
### PROJQUAY-11161: Fix(Mirror)
- [528ff45c0](https://github.com/quay/quay/commit/528ff45c09e8e02e82cdee23dd1c2fc47bee1d6a): Add allowed_hosts parameter to registry adapter ([#5614](https://github.com/quay/quay/issues/5614))
### [Redhat-3.17] Deps
- [da3b62422](https://github.com/quay/quay/commit/da3b62422f7b68b0250949443541100983dc20c4): upgrade of PyJWT to 2.12.0 (PROJQUAY-10915) ([#5565](https://github.com/quay/quay/issues/5565))
### [Redhat-3.17] NO-ISSUE: Chore
- [8f236edfd](https://github.com/quay/quay/commit/8f236edfd6923eb45517f7eaa147f3baca811da5): sync branches ([#5573](https://github.com/quay/quay/issues/5573))
### [Redhat-3.17] NO-ISSUE: Fix(Web)
- [bde17e770](https://github.com/quay/quay/commit/bde17e77031243da79b969b83cf0aaf038b52fc2): improve logo visibility ([#5637](https://github.com/quay/quay/issues/5637))
- [f3d36ee28](https://github.com/quay/quay/commit/f3d36ee289b6019fea9286e154fb0757e13f1edb): add missing react-redux dependency ([#5631](https://github.com/quay/quay/issues/5631))
### [Redhat-3.17] PROJQUAY-10664: Fix
- [5ff98e593](https://github.com/quay/quay/commit/5ff98e593232ae1d09469fd6c8d35c8aea4f5a86): add checks to export action logs callback URL ([#5665](https://github.com/quay/quay/issues/5665))
### [Redhat-3.17] PROJQUAY-10820: Feat(Org-Mirror)
- [1156c0c6a](https://github.com/quay/quay/commit/1156c0c6a37bcc87312bb0958a17a4260669b825): mark repos as Skipped when source is deleted or filtered out ([#5616](https://github.com/quay/quay/issues/5616))
### [Redhat-3.17] PROJQUAY-11025: Fix(Web)
- [ade7b0a7b](https://github.com/quay/quay/commit/ade7b0a7b653e59d74f34b8428eba06c33a1dbaf): use distinct labels for NEVER_RUN and SYNC_NOW org mirror repo statuses ([#5471](https://github.com/quay/quay/issues/5471))
### [Redhat-3.17] PROJQUAY-11026: Fix(Ui,Api)
- [eda555643](https://github.com/quay/quay/commit/eda5556431b03bfebfac186b9f4e8e66f49c5b4d): disable Sync Now button while repos are actively syncing ([#5538](https://github.com/quay/quay/issues/5538))
### [Redhat-3.17] PROJQUAY-11158: Fix(Web)
- [23dad40d5](https://github.com/quay/quay/commit/23dad40d55fc4ad3da36028578397c4018964ff9): restore Auto-Prune Policies tab for user namespace orgs ([#5607](https://github.com/quay/quay/issues/5607))
### [Redhat-3.17] PROJQUAY-11178: Fix(Web)
- [b22771830](https://github.com/quay/quay/commit/b22771830143a81240efc72c47fe3fd05abd435d): proxy cache config blocked when FEATURE_IMMUTABLE_TAGS disabled ([#5651](https://github.com/quay/quay/issues/5651))
### [Redhat-3.17] PROJQUAY-11213: Deps
- [c3bf9f9d2](https://github.com/quay/quay/commit/c3bf9f9d27be9e334d024d2690d8da5ec6175f12): updated immutable version to 5.1.5 ([#5680](https://github.com/quay/quay/issues/5680))
### [Redhat-3.17] PROJQUAY-7025: Fix(Api)
- [9f01e960f](https://github.com/quay/quay/commit/9f01e960f05cb51028ce344c0386c49fa586754a): grant superusers full visibility on foreign orgs and repos ([#5281](https://github.com/quay/quay/issues/5281))

<a name="v3.17.0"></a>
## [v3.17.0] - 2026-03-24
### Api
- [f3f15f3f6](https://github.com/quay/quay/commit/f3f15f3f6d456240263c5a75b920f1121df0da75): Add architecture_filter to mirror configuration API (PROJQUAY-10259) ([#4922](https://github.com/quay/quay/issues/4922))
- [074c88af1](https://github.com/quay/quay/commit/074c88af13ef69361e3895084a294ecb4aab31c0): Add sparse manifest capability detection endpoint (PROJQUAY-10258) ([#4870](https://github.com/quay/quay/issues/4870))
- [73ca687b4](https://github.com/quay/quay/commit/73ca687b4eb31bae2dde4f90ea595a64c5a440b3): fixing recovery endpoint routing (PROJQUAY-9807) ([#4578](https://github.com/quay/quay/issues/4578))
### Bug
- [6df17ffec](https://github.com/quay/quay/commit/6df17ffecf671a98a30687f079ec2ef621389a14): removing console warnings from repository page and usagelogs (PROJQUAY-9648) ([#4426](https://github.com/quay/quay/issues/4426))
### Chore
- [ce9b26b40](https://github.com/quay/quay/commit/ce9b26b40d6cff7900746e8f913aed93d5d8c5e2): add Marcusk19 to owners file (PROJQUAY-0000) ([#5061](https://github.com/quay/quay/issues/5061))
- [7a53d4acf](https://github.com/quay/quay/commit/7a53d4acfb1988d2c17aa499bea651e205e5e314): Add local Splunk dev environment and disable mailing in local dev (PROJQUAY-10169) ([#5045](https://github.com/quay/quay/issues/5045))
- [b67d1cdb2](https://github.com/quay/quay/commit/b67d1cdb21131c39223cb9e3891f4ca83eae4fe3): Add myself to OWNERS list ([#5021](https://github.com/quay/quay/issues/5021))
- [c7d51ace3](https://github.com/quay/quay/commit/c7d51ace377a16944156ba20f30fddeb8c62fe92): remove deprecated app registry (APPR/CNR) feature ([#4704](https://github.com/quay/quay/issues/4704))
- [c23ab6155](https://github.com/quay/quay/commit/c23ab615522c312f78475497df4b14b33854a365): allow OIDC tokens for fresh login required API endpoints (PROJQUAY-7804) ([#3691](https://github.com/quay/quay/issues/3691))
- [dd7716d6d](https://github.com/quay/quay/commit/dd7716d6d08b0f032276843701dcc9711367c676): pin dockerfile refs, rm deprecated syntax ([#4974](https://github.com/quay/quay/issues/4974))
- [52b0f54f1](https://github.com/quay/quay/commit/52b0f54f14504262b3e70ce337e0704c89748bcd): remove unused imports and hide unimplemented API field ([#4968](https://github.com/quay/quay/issues/4968))
- [452b360bd](https://github.com/quay/quay/commit/452b360bdb61a807e75a630f138bb58311c784ce): Remove Cloudwatch-syslog-container (PROJQUAY-9689) ([#4865](https://github.com/quay/quay/issues/4865))
- [e823e0152](https://github.com/quay/quay/commit/e823e0152f5593a84cba7e8937887a7c6c0fef31): bump dev env to postgres 18 ([#4845](https://github.com/quay/quay/issues/4845))
- [5159c7295](https://github.com/quay/quay/commit/5159c7295387269aa1c41fa9e81fb6f9f850e740): remove grafana dashboards (PROJQUAY-10165) ([#4846](https://github.com/quay/quay/issues/4846))
- [258735742](https://github.com/quay/quay/commit/258735742bdf0cb7fd1b20a7220473a79f2e8bdf): remove unused git sha code ([#4771](https://github.com/quay/quay/issues/4771))
- [f35a2a707](https://github.com/quay/quay/commit/f35a2a7078adccdda2d580ebbdc37e1917ee95a4): add reusable composite action for local dev stack ([#4763](https://github.com/quay/quay/issues/4763))
- [a06cc6fa4](https://github.com/quay/quay/commit/a06cc6fa4338d7f4a1a50e34860c5d8bb1b60794): update all black versions to 24.4.2 and run make black ([#4754](https://github.com/quay/quay/issues/4754))
- [0f2f96a51](https://github.com/quay/quay/commit/0f2f96a5143494527d17167ee749f44aefecab2b): update Makefile DOCKER variable and pre-commit version (PROJQUAY-10071) ([#4755](https://github.com/quay/quay/issues/4755))
- [a836de5f1](https://github.com/quay/quay/commit/a836de5f1633bffc97aefb7a402eff8dc1151073): update pre-commit to 4.5.0 (PROJQUAY-10028) ([#4744](https://github.com/quay/quay/issues/4744))
- [69b7aff5b](https://github.com/quay/quay/commit/69b7aff5b4fb42c809ad07cdf35412d64fd18128): add Playwright e2e test infrastructure ([#4688](https://github.com/quay/quay/issues/4688))
- [c06e123a1](https://github.com/quay/quay/commit/c06e123a12e2a794a92823cb7a4b45c1bbcb28b4): remove dependabot configuration ([#4719](https://github.com/quay/quay/issues/4719))
- [b0cc36b78](https://github.com/quay/quay/commit/b0cc36b78e444927c2b05a174b26e6d516df9ad0): expand pr-title-regex ([#4698](https://github.com/quay/quay/issues/4698))
- [73bca4743](https://github.com/quay/quay/commit/73bca47439ef3870e39351f8c35b9d48fc736dd9): drop mysql presubmit ([#4696](https://github.com/quay/quay/issues/4696))
- [f4957e3e2](https://github.com/quay/quay/commit/f4957e3e29e8c8100b1c3346620e73e0fe7d3a42): remove deprecated reCAPTCHA support ([#4690](https://github.com/quay/quay/issues/4690))
- [a5623749f](https://github.com/quay/quay/commit/a5623749f63d190dcc820f2f6167bb5d0160d904): chmod +x attachment script ([#4680](https://github.com/quay/quay/issues/4680))
- [86020012b](https://github.com/quay/quay/commit/86020012b9b68c6a68c163124ba6d411adb96f33): remove not needed load balancer on ROSA deployments (PROJQUAY-0000) ([#4673](https://github.com/quay/quay/issues/4673))
- [365f88cf0](https://github.com/quay/quay/commit/365f88cf0bc634c7c1734c08fbe0a3a1986a5022): remove debug css ([#4669](https://github.com/quay/quay/issues/4669))
- [c96d865f8](https://github.com/quay/quay/commit/c96d865f8d19cf9a12f3eac73aa36d8525bb1fa0): add workflow to label original PR on backport merge ([#4663](https://github.com/quay/quay/issues/4663))
- [44c720948](https://github.com/quay/quay/commit/44c7209481ce0ab8a0da6fe5903cb4144ecef932): resolve fork PR labeling 403 errors with workflow_run pattern ([#4644](https://github.com/quay/quay/issues/4644))
- [ec1b1ba30](https://github.com/quay/quay/commit/ec1b1ba30288b4fa56b67efa06fe49066b8320aa): add automated PR labeling workflow ([#4608](https://github.com/quay/quay/issues/4608))
- [e22619d4f](https://github.com/quay/quay/commit/e22619d4fa5377d4b19e16e6dd0d0eef7899a794): Add Nodeport svc to handle Ingress traffic (PROJQUAY-0000) ([#4626](https://github.com/quay/quay/issues/4626))
- [30b7c01b8](https://github.com/quay/quay/commit/30b7c01b80faeff6f3832485ead6d5fb40a8070b): Add Nodeport svc to handle Ingress traffic (PROJQUAY-0000) ([#4618](https://github.com/quay/quay/issues/4618))
- [9e269e0ab](https://github.com/quay/quay/commit/9e269e0ab7a0b5ed3d96a46a6c16818f11fd619a): Add Nodeport svc to handle Ingress traffic (PROJQUAY-0000) ([#4612](https://github.com/quay/quay/issues/4612))
- [32fa8f31d](https://github.com/quay/quay/commit/32fa8f31dc485e281a5dc4406329584240ec934c): add repomirror to local dev ([#4600](https://github.com/quay/quay/issues/4600))
- [bb31def22](https://github.com/quay/quay/commit/bb31def2206eb61718d80995f6804da416c3f702): fix account settings navigation ([#4607](https://github.com/quay/quay/issues/4607))
- [9336f46c0](https://github.com/quay/quay/commit/9336f46c0015c759523dc339a642c425c99c5774): add service account annotations to the ROSA template (PROJQUAY-9228) ([#4601](https://github.com/quay/quay/issues/4601))
- [c4847bc4b](https://github.com/quay/quay/commit/c4847bc4b84dbc57034423a74a86142fa85fc225): add /about and /security static pages to new UI ([#4592](https://github.com/quay/quay/issues/4592))
- [08153b666](https://github.com/quay/quay/commit/08153b666086a524b7ba882faf493cb5514bcb5c): CI runtime improvements ([#4586](https://github.com/quay/quay/issues/4586))
- [5de525bfa](https://github.com/quay/quay/commit/5de525bfa1d79862459bf2b8b5c4f21660eb6003): extract logo selection logic into reusable hook ([#4566](https://github.com/quay/quay/issues/4566))
- [b19b915aa](https://github.com/quay/quay/commit/b19b915aa3e92a016adb8a1a45f7420d31dc7389): don't show status code to users ([#4540](https://github.com/quay/quay/issues/4540))
- [92eddf2db](https://github.com/quay/quay/commit/92eddf2dbc266eeed2d138c6dcaa7fe38c5f7479): add create-plan-from-issue CC command ([#4531](https://github.com/quay/quay/issues/4531))
- [d972f3690](https://github.com/quay/quay/commit/d972f3690d35880396ac62fd84799f47969052d6): remove prop-types dependency usage in favor of TypeScript types ([#4510](https://github.com/quay/quay/issues/4510))
- [24f3cd31f](https://github.com/quay/quay/commit/24f3cd31f924aa3c45f8b05571b06e67ef0e9b75): enable FEATURE_UI_V2 as default ([#4511](https://github.com/quay/quay/issues/4511))
- [145681189](https://github.com/quay/quay/commit/1456811891fc366a47cf2119d26859afc288dbde): add ldap dev config ([#4497](https://github.com/quay/quay/issues/4497))
- [8aec3c0d3](https://github.com/quay/quay/commit/8aec3c0d398ee94c946da981b4e98db893d672a7): bump mypy python_version to 3.12 ([#4490](https://github.com/quay/quay/issues/4490))
- [51c9056c2](https://github.com/quay/quay/commit/51c9056c24687cbb610a61f397b15605d988252d): setup surge previews ([#4485](https://github.com/quay/quay/issues/4485))
- [c27f9b133](https://github.com/quay/quay/commit/c27f9b1337552164c469d7e51884e9f432e27b4f): ctrf cypress reporting ([#4486](https://github.com/quay/quay/issues/4486))
- [5270a2c6c](https://github.com/quay/quay/commit/5270a2c6c29930907ef8450f2ae11c08c676c13a): migrate SidebarState and AlertState from Recoil to React Context ([#4445](https://github.com/quay/quay/issues/4445))
- [12e0c0926](https://github.com/quay/quay/commit/12e0c0926f13ee4b2964fdba478929d66acf4526): add web/AGENTS.md ([#4478](https://github.com/quay/quay/issues/4478))
- [a5cfaa6b1](https://github.com/quay/quay/commit/a5cfaa6b167a822757c6d2a9af90d417f8d3e62b): implement lazy loading for route components ([#4439](https://github.com/quay/quay/issues/4439))
### Chore(Api)
- [8ca77f541](https://github.com/quay/quay/commit/8ca77f541af5082f58d5a2b49c4598af563b846d): reject repo mirror when org-level mirroring is enabled ([#5017](https://github.com/quay/quay/issues/5017))
### Chore(Build)
- [218590f1e](https://github.com/quay/quay/commit/218590f1eaf5bc8afa4930a70cbbaac668b151b2): move to UBI9 minimal images (PROJQUAY-9729) ([#4915](https://github.com/quay/quay/issues/4915))
- [b37b57e61](https://github.com/quay/quay/commit/b37b57e61fd0cbf31605eb7d5f5b9be272bc8494): avoid npm caches in images when building locally (PROJQUAY-9604) ([#4482](https://github.com/quay/quay/issues/4482))
### Chore(Ci)
- [b35df8067](https://github.com/quay/quay/commit/b35df8067a814a15dc7dfa12d9b1bf229cd3f77e): add initial OWNERS file ([#5006](https://github.com/quay/quay/issues/5006))
- [f94be72b4](https://github.com/quay/quay/commit/f94be72b407a9412f61be3b327aa2060c75c5ab6): support extra-config directly ([#4920](https://github.com/quay/quay/issues/4920))
- [bab1d97ed](https://github.com/quay/quay/commit/bab1d97edadf08f437d00d2f8cfb0192fa1840e2): add Docker build cache to Playwright workflow ([#4748](https://github.com/quay/quay/issues/4748))
### Chore(Deps)
- [c0d70ab97](https://github.com/quay/quay/commit/c0d70ab97ab18a613b9207010dbf1ed19839284f): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10085) ([#4821](https://github.com/quay/quay/issues/4821))
- [d30c3ced8](https://github.com/quay/quay/commit/d30c3ced8c66abd3605e4fb02f21d99951d84e9c): bump react-router and react-router-dom in /web ([#4804](https://github.com/quay/quay/issues/4804))
- [225f28f50](https://github.com/quay/quay/commit/225f28f50708421065e938212f4af7bb8b84f1fc): upgrade redis version, remove redis-py-cluster (PROJQUAY-9314) ([#4703](https://github.com/quay/quay/issues/4703))
- [312638673](https://github.com/quay/quay/commit/312638673c226acffebb5438af886346c0d44a89): bump golang.org/x/crypto from 0.40.0 to 0.45.0 in /config-tool ([#4727](https://github.com/quay/quay/issues/4727))
- [257078a08](https://github.com/quay/quay/commit/257078a08bf607dc2ab76d3c07bec2fed8e81b71): update dependency jws to v4.0.1 ([#4713](https://github.com/quay/quay/issues/4713))
- [63515d611](https://github.com/quay/quay/commit/63515d6118ac46783916e3fca1ec21dd8f44f1ad): update dependency [@types](https://github.com/types)/react-redux to v6.0.28 ([#4467](https://github.com/quay/quay/issues/4467))
- [40835d08f](https://github.com/quay/quay/commit/40835d08f178d678de87b57e71448258da1ed9f1): update dependency karma to v6.4.4 ([#4473](https://github.com/quay/quay/issues/4473))
- [7f43e36e6](https://github.com/quay/quay/commit/7f43e36e63d872b662f0257796cf3a90c0c653fa): update dependency karma-webpack to v5.0.1 ([#4474](https://github.com/quay/quay/issues/4474))
- [2b516804b](https://github.com/quay/quay/commit/2b516804bb330283dbe871f3f3d1e3c4cd5f586e): update dependency furl to v2.1.4 ([#4468](https://github.com/quay/quay/issues/4468))
- [e8790e844](https://github.com/quay/quay/commit/e8790e844dae78c27163dcf65512c2840bcf9d3a): update go version to 1.24.8 (PROJQUAY-9842) ([#4653](https://github.com/quay/quay/issues/4653))
### Chore(Gha)
- [dd72bfdeb](https://github.com/quay/quay/commit/dd72bfdebec2b42ee6f2a3323b2f42609ec71164): rework log collection into its own action ([#4932](https://github.com/quay/quay/issues/4932))
### Chore(Go)
- [522cbec31](https://github.com/quay/quay/commit/522cbec31544e2a4992dddf03b8207d62f048420): add Go CLI entrypoint, CI workflow, and linter config ([#5025](https://github.com/quay/quay/issues/5025))
### Chore(Mirror)
- [6a62cbee1](https://github.com/quay/quay/commit/6a62cbee19efc8df0d23e5b42bf652dc1ce82c68): fix sync-cancel handling for org-level mirror ([#4969](https://github.com/quay/quay/issues/4969))
### Chore(Org_mirror)
- [30782ea63](https://github.com/quay/quay/commit/30782ea63aa82212ffa6575a9aa8525f4aaab75e): require config param in delete_org_mirror_config ([#5008](https://github.com/quay/quay/issues/5008))
### Chore(Owners)
- [f116ad9db](https://github.com/quay/quay/commit/f116ad9db5bece14905ca62dbc3b56a0a2accc19): remove shaonrh ([#5012](https://github.com/quay/quay/issues/5012))
### Chore(Stack)
- [b002a9282](https://github.com/quay/quay/commit/b002a9282461061630e5c58c6d4c278c544360d7): disable SOMEOIDC_LOGIN_CONFIG by default ([#4985](https://github.com/quay/quay/issues/4985))
### Chore(Ui)
- [c42dae202](https://github.com/quay/quay/commit/c42dae202fa17c9413e070bdf091f0cf22d948f4): remove orphaned app registry routes that crash Angular init ([#5009](https://github.com/quay/quay/issues/5009))
### Chore(Web)
- [a4f7f3033](https://github.com/quay/quay/commit/a4f7f30331045c2a4ac0c0b881c72fd43fb0548e): don't render while config is loading ([#5005](https://github.com/quay/quay/issues/5005))
- [8497e9e60](https://github.com/quay/quay/commit/8497e9e608e81b746b9be8cd01a9c0cf93613f74): prevent JavaScript date rollover in DatePicker ([#4976](https://github.com/quay/quay/issues/4976))
- [1bde727a4](https://github.com/quay/quay/commit/1bde727a490c4348d2b91b0ee634f1971be8c129): playwright ci improvements with caching/reporting ([#4731](https://github.com/quay/quay/issues/4731))
### Claude
- [ee8113cc9](https://github.com/quay/quay/commit/ee8113cc98ab4395ef9438fa7dd4705c4162c183): adding commands for feature development ([#4757](https://github.com/quay/quay/issues/4757))
### Config
- [00a8f57b2](https://github.com/quay/quay/commit/00a8f57b2aad6f20dac65934ccea8b59ed151d1e): defaulting FEATURE_UI_MODELCARD to true (PROJQUAY-9915) ([#4678](https://github.com/quay/quay/issues/4678))
### Db
- [7a36fc5ac](https://github.com/quay/quay/commit/7a36fc5acc3479850bc5e3d37e7a70654a2aa38f): moving list_repository_tag_history to read replica (PROJQUAY-10291) ([#4924](https://github.com/quay/quay/issues/4924))
### Deploy
- [ef0d082ff](https://github.com/quay/quay/commit/ef0d082ff1dbe10edae1ff80b448b5ab73d0a675): add missing configmap from grafana dashboard (PROJQUAY-9388) ([#4735](https://github.com/quay/quay/issues/4735))
- [1749e9ac5](https://github.com/quay/quay/commit/1749e9ac59de6fac95f276c89439bd7e1e616b00): update SLO dashboard (PROJQUAY-9388) ([#4722](https://github.com/quay/quay/issues/4722))
- [2a279dfe6](https://github.com/quay/quay/commit/2a279dfe61216bdf945780822f0a93273a6a444e): remove GRPC service from the deployment template (PROJQUAY-0000) ([#4440](https://github.com/quay/quay/issues/4440))
### Deps
- [a6b75f5b1](https://github.com/quay/quay/commit/a6b75f5b186bffcf46c162679ad5ca3c15fb5e4f): Updated the react-router version to 7.13.0  (PROJQUAY-10239) ([#4970](https://github.com/quay/quay/issues/4970))
- [510ab6dc3](https://github.com/quay/quay/commit/510ab6dc301ff1e9ca1faa038ed1cc8f159d6fa6): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10368) ([#4950](https://github.com/quay/quay/issues/4950))
- [5ff95da13](https://github.com/quay/quay/commit/5ff95da13d67efdb23e42ec801e603cec0700fbe): upgrade of qs to 6.14.1 (PROJQUAY-10285) ([#4906](https://github.com/quay/quay/issues/4906))
- [44672c7e6](https://github.com/quay/quay/commit/44672c7e6e99a588a395d38adb4ecc77ee3ba72b): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4882](https://github.com/quay/quay/issues/4882))
- [fbc8cdfa5](https://github.com/quay/quay/commit/fbc8cdfa530361643c367342728e480d540766bb): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4873](https://github.com/quay/quay/issues/4873))
- [ece9f3879](https://github.com/quay/quay/commit/ece9f3879954a98aa3f10abba542def97e5653b2): updated jws package to 4.0.1 (PROJQUAY-10111) ([#4777](https://github.com/quay/quay/issues/4777))
- [a0372f49c](https://github.com/quay/quay/commit/a0372f49c7039fa15c913122e29e319cb2448f11): updated node-forge version to 1.3.2 (PROJQUAY-10108) ([#4774](https://github.com/quay/quay/issues/4774))
- [e0c4393f2](https://github.com/quay/quay/commit/e0c4393f2bb6a5abf32b2c7635f4b7eda084b7ea): updated axios version to 1.12.0 (PROJQUAY-9420) ([#4429](https://github.com/quay/quay/issues/4429))
### Docs
- [2cb6ace5b](https://github.com/quay/quay/commit/2cb6ace5b66d5ed9e18ca8edc17299a1e1bccbdc): add AI agent documentation with progressive disclosure (PROJQUAY-9897) ([#4752](https://github.com/quay/quay/issues/4752))
### Feat
- [b61970ec8](https://github.com/quay/quay/commit/b61970ec829d8e1d4385c35735b3a9adcadbeb90): add mediaType to action logs for manifest push/pull (PROJQUAY-9936) ([#4863](https://github.com/quay/quay/issues/4863))
- [4ac6522bd](https://github.com/quay/quay/commit/4ac6522bd5f17a9f2f5dbdc93289af1244e5e13a): add IRSA support when creating Quay.io clients (PROJQUAY-9228) ([#4312](https://github.com/quay/quay/issues/4312))
### Feat(Audit)
- [ea9e54b3f](https://github.com/quay/quay/commit/ea9e54b3f668c7a91a193e0db82924e2c24135d0): audit events for org mirror operations (PROJQUAY-10049) ([#4979](https://github.com/quay/quay/issues/4979))
### Feat(Config)
- [8bb56349e](https://github.com/quay/quay/commit/8bb56349e8ff312e6a3e9e410a7a6553641f5907): add ORG_MIRROR_INTERVAL setting (PROJQUAY-10050) ([#4975](https://github.com/quay/quay/issues/4975))
### Feat(Data)
- [aa0734647](https://github.com/quay/quay/commit/aa07346478c2cb1afe0b748588ed81cdef1d5a2d): add retroactive tag immutability enforcement (PROJQUAY-10160) ([#4982](https://github.com/quay/quay/issues/4982))
- [2e8295b7a](https://github.com/quay/quay/commit/2e8295b7a17f32cd8966062d12b7ee758bb76ed0): add immutability policy data layer (PROJQUAY-10160) ([#4933](https://github.com/quay/quay/issues/4933))
- [ce559b770](https://github.com/quay/quay/commit/ce559b770d0b1e807d0bbd7c39dfb1793f54051b): add quay.immutable manifest label support (PROJQUAY-10161) ([#4926](https://github.com/quay/quay/issues/4926))
- [2e3dd39ae](https://github.com/quay/quay/commit/2e3dd39ae8c3790d00bdc54ab3b4c703abfc68e4): add tag immutability enforcement layer (PROJQUAY-10158) ([#4822](https://github.com/quay/quay/issues/4822))
### Feat(Data,Web)
- [183909032](https://github.com/quay/quay/commit/1839090329d32acaa99572dd6bccf92cf8776233): add immutability-expiration conflict handling (PROJQUAY-10162) ([#5001](https://github.com/quay/quay/issues/5001))
### Feat(Endpoints)
- [73d2e2f44](https://github.com/quay/quay/commit/73d2e2f444b9b6dea461e653230e5868e585255e): add immutability policy API endpoints (PROJQUAY-10160) ([#4934](https://github.com/quay/quay/issues/4934))
- [a49ccd633](https://github.com/quay/quay/commit/a49ccd633362b60e6e35c4e0cf40546dc5e360df): add tag immutability API layer (PROJQUAY-10159) ([#4839](https://github.com/quay/quay/issues/4839))
### Feat(Endpoints,Web)
- [ced2c6ffa](https://github.com/quay/quay/commit/ced2c6ffa8a06de412bc765e3176b3c7b5519dd4): add audit logs for quota configuration (PROJQUAY-9859) ([#4692](https://github.com/quay/quay/issues/4692))
### Feat(Ldap)
- [8571c5e79](https://github.com/quay/quay/commit/8571c5e79ca0b7b41932210b82ed16ac4c0a6df4): add in-memory caching for permission checks (PROJQUAY-9366) ([#4721](https://github.com/quay/quay/issues/4721))
### Feat(Log)
- [d82bc4988](https://github.com/quay/quay/commit/d82bc4988c9ac6d6a7f6666dbf4fc5bad808c171): Add Splunk audit log read support for viewing logs in Quay UI (PROJQUAY-10318) ([#4973](https://github.com/quay/quay/issues/4973))
### Feat(Logs)
- [72314fcd1](https://github.com/quay/quay/commit/72314fcd1891867a2323c3a25b3cbed3b6cd4b95): add Splunk search client and field mapper for audit log reads (PROJQUAY-10317) ([#4941](https://github.com/quay/quay/issues/4941))
### Feat(Mirror)
- [3869d001a](https://github.com/quay/quay/commit/3869d001aec3e90271bd71ab7ed1490383254dca): organization-level mirroring sync operations (PROJQUAY-1266) ([#4944](https://github.com/quay/quay/issues/4944))
- [5d57130da](https://github.com/quay/quay/commit/5d57130da66f68405b016179da63e050818651c9): add architecture-filtered mirroring support (PROJQUAY-10257) ([#4921](https://github.com/quay/quay/issues/4921))
- [92b6f4729](https://github.com/quay/quay/commit/92b6f4729a5e29159f8864f923e5ea22081f9bb8): organization-level mirror config CRUD APIs (PROJQUAY-1266) ([#4923](https://github.com/quay/quay/issues/4923))
- [690daa320](https://github.com/quay/quay/commit/690daa320f7d10b6b43e7670395f43a7e55731c1): organization-level mirroring database models (PROJQUAY-10041) ([#4880](https://github.com/quay/quay/issues/4880))
### Feat(Org-Mirror)
- [97e64ef83](https://github.com/quay/quay/commit/97e64ef83a4cd5439a23754fd61f52560d7eb83a): metrics for org mirror configs and sync (PROJQUAY-10048) ([#5052](https://github.com/quay/quay/issues/5052))
- [bfc2a0081](https://github.com/quay/quay/commit/bfc2a0081d5dd5fdffc15941ded1ef25c8b949e1): organization-level mirroring UI (PROJQUAY-1266) ([#5022](https://github.com/quay/quay/issues/5022))
### Feat(Sentry)
- [e0c74cb33](https://github.com/quay/quay/commit/e0c74cb334ade9a057a5cf602011bc17de25f913): add more comprehensive filtering (PROJQUAY-9436) ([#4641](https://github.com/quay/quay/issues/4641))
### Feat(Ui)
- [544756be8](https://github.com/quay/quay/commit/544756be8498e1c3b7ad169a47c2e6bdb75321ec): add sparse manifest visualization (PROJQUAY-10261) ([#4935](https://github.com/quay/quay/issues/4935))
### Feat(Web)
- [10750498a](https://github.com/quay/quay/commit/10750498aa5d41253413a5c310d63859f4db7d61): add architecture filter to mirroring configuration (PROJQUAY-10260) ([#4958](https://github.com/quay/quay/issues/4958))
- [391e5204f](https://github.com/quay/quay/commit/391e5204f8959dc8be7d3e08b7514229d37449fe): add immutability policies UI for orgs and repos (PROJQUAY-10163) ([#4942](https://github.com/quay/quay/issues/4942))
- [8f3434310](https://github.com/quay/quay/commit/8f34343102b58f86439d091d816dcaf299aced77): tag immutability UI (PROJQUAY-10163) ([#4925](https://github.com/quay/quay/issues/4925))
- [5d6549327](https://github.com/quay/quay/commit/5d6549327a061532bd3b87f5550584bb167c7a71): add Recent Repo Builds to Information tab (PROJQUAY-9851) ([#4829](https://github.com/quay/quay/issues/4829))
- [ed6ebc3ff](https://github.com/quay/quay/commit/ed6ebc3ff6ab514e8530673fb57bafe3154583d8): show password setup prompt for OIDC users in CLI config (PROJQUAY-9898) ([#4681](https://github.com/quay/quay/issues/4681))
### Fix
- [8b0f9e821](https://github.com/quay/quay/commit/8b0f9e8212b6d7de6625ff7bea261bba3a61754c): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5020](https://github.com/quay/quay/issues/5020))
- [b66f942eb](https://github.com/quay/quay/commit/b66f942eb82deee603d8f1271a4c575d4cd607ed): Fix potential health check connection poisoning (PROJQUAY-10526) ([#5028](https://github.com/quay/quay/issues/5028))
- [1ecd027f3](https://github.com/quay/quay/commit/1ecd027f3e7964e5e13b97ded5de27c8f7a1356a): signal spec for prestop command (PROJQUAY-0000) ([#5023](https://github.com/quay/quay/issues/5023))
- [ba48efb90](https://github.com/quay/quay/commit/ba48efb904f811a8024ecbae74ad97aa6cffa0bb): Add logic to remove entries from blobupload table for removelocation script (PROJQUAY-10281) ([#4871](https://github.com/quay/quay/issues/4871))
- [f99f0fb1c](https://github.com/quay/quay/commit/f99f0fb1c6e7dd26f9c0e0f0e914035c78e06df0): Trigger Clair rescan after proxy cache completes blob downloads (PROJQUAY-9369) ([#4556](https://github.com/quay/quay/issues/4556))
- [e6de61b8c](https://github.com/quay/quay/commit/e6de61b8ccb7b1e8e490fec1d0d7f45c2c95879f): sparse manifest minor fixes (PROJQUAY-10262) ([#4972](https://github.com/quay/quay/issues/4972))
- [587dff07f](https://github.com/quay/quay/commit/587dff07f31a975099806fd9d1cc3f28e36751a4): Fix race conditions in pull metrics tracking and flushing (PROJQUAY-9776) ([#4561](https://github.com/quay/quay/issues/4561))
- [07a44e971](https://github.com/quay/quay/commit/07a44e9716381ba7017a531a25635924ad2fd9df): allow global readonly superusers to access quota limit endpoints (PROJQUAY-9804) ([#4567](https://github.com/quay/quay/issues/4567))
- [fbfd20b2b](https://github.com/quay/quay/commit/fbfd20b2bcfa08a262d7db248a488e79c0a9b87e): allow global readonly superusers to access all organization data without FULL_ACCESS (PROJQUAY-9798) ([#4549](https://github.com/quay/quay/issues/4549))
- [2beba31c0](https://github.com/quay/quay/commit/2beba31c08b4669fbd96044379e57f2bb167d6fc): allow global readonly superusers to access org logs without FULL_ACCESS (PROJQUAY-9790) ([#4535](https://github.com/quay/quay/issues/4535))
- [fb9bedc91](https://github.com/quay/quay/commit/fb9bedc91c4e414ba0edd1ef4dc7689bd5134f73): Added lazy initialization for redis to retry the connection after pod restart automatically connect when available (PROJQUAY-9791) ([#4538](https://github.com/quay/quay/issues/4538))
### Fix(Api)
- [1889e7c71](https://github.com/quay/quay/commit/1889e7c714e560eb9faff9fc0931938ca6e1c4c8): use usermanager for superuser check in org creation (PROJQUAY-9696) ([#4987](https://github.com/quay/quay/issues/4987))
- [7f03d8675](https://github.com/quay/quay/commit/7f03d86752d1d4a784b74cfe94247daa37ab8029): add request-scoped caching for global readonly superuser check (PROJQUAY-10426) ([#4983](https://github.com/quay/quay/issues/4983))
- [20dd65a04](https://github.com/quay/quay/commit/20dd65a04ded69f2d4297d1708d36bd2b880513d): return manifest pull stats for digest-only pulls (PROJQUAY-9877) ([#4668](https://github.com/quay/quay/issues/4668))
- [2511b45e8](https://github.com/quay/quay/commit/2511b45e891c69ca90fa5332cf6d4760f6b0b91e): superuser panel access without SUPERUSERS_FULL_ACCESS (PROJQUAY-9693) ([#4455](https://github.com/quay/quay/issues/4455))
### Fix(Ci)
- [1fffb76ce](https://github.com/quay/quay/commit/1fffb76cec544888ed3ea8fa5f2d265a10746cef): work around tox-docker gateway IP detection failure (PROJQUAY-0000) ([#5060](https://github.com/quay/quay/issues/5060))
- [98229e63e](https://github.com/quay/quay/commit/98229e63e3d49ba8623ef19935ec3f4aeabb1f2d): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5046](https://github.com/quay/quay/issues/5046))
### Fix(Config)
- [eaa996859](https://github.com/quay/quay/commit/eaa99685930867305bb80282fd52de07c67f8c88): lower cache TTL and disable immutability (PROJQUAY-0000) ([#5062](https://github.com/quay/quay/issues/5062))
### Fix(Config-Tool)
- [6b49b030e](https://github.com/quay/quay/commit/6b49b030ee05e2b96de928ab628b51a6c6503064): remove config-tool UI (PROJQUAY-10096) ([#4769](https://github.com/quay/quay/issues/4769))
### Fix(Data)
- [17344475d](https://github.com/quay/quay/commit/17344475d35e05c309bc0f180167435a8d0830e4): use LDAP result for restricted user check without whitelist (PROJQUAY-9696) ([#5014](https://github.com/quay/quay/issues/5014))
- [cf67feae4](https://github.com/quay/quay/commit/cf67feae483216eeea753414e8c839c9d6939329): use UNION for user repo permissions query (PROJQUAY-0000) ([#4996](https://github.com/quay/quay/issues/4996))
- [d7c24b4ef](https://github.com/quay/quay/commit/d7c24b4ef8b074fdd34498cea65d8f38efc9dfeb): apply org_filter in get_org_wide_permissions() (PROJQUAY-0000) ([#4993](https://github.com/quay/quay/issues/4993))
- [2f476b230](https://github.com/quay/quay/commit/2f476b23040f2333911f8fa82f98709da824f344): set expiry on manifest list tags for existing manifests (PROJQUAY-7245) ([#4798](https://github.com/quay/quay/issues/4798))
- [e0f76d955](https://github.com/quay/quay/commit/e0f76d955820c21aafd80e1be8ad0750045286a5): use peewee pragmas param for SQLite config (PROJQUAY-9799) ([#4830](https://github.com/quay/quay/issues/4830))
- [52a5a85f7](https://github.com/quay/quay/commit/52a5a85f7f6ea01a26d671fbc23fa49f723832c5): clear pull statistics when tags are deleted (PROJQUAY-9887) ([#4667](https://github.com/quay/quay/issues/4667))
### Fix(Deploy)
- [0a0d062e9](https://github.com/quay/quay/commit/0a0d062e9859754dd5acc2e8983295e269ac10f1): fix preStop hook for graceful nginx shutdown (PROJQUAY-8500) ([#4994](https://github.com/quay/quay/issues/4994))
### Fix(Endpoints)
- [4cbbedac0](https://github.com/quay/quay/commit/4cbbedac070104d93277f2d6bd7c5c1cd011d93f): route /health endpoint to server (PROJQUAY-10155) ([#4864](https://github.com/quay/quay/issues/4864))
### Fix(Ldap)
- [963a90ecd](https://github.com/quay/quay/commit/963a90ecddc85ce5a62ea61425b3e57c70ffe34b): eliminate redundant conn in user search methods (PROJQUAY-7057) ([#4720](https://github.com/quay/quay/issues/4720))
### Fix(Nginx)
- [f4b399ee8](https://github.com/quay/quay/commit/f4b399ee82b69d44c4a52b979ef288e770364fab): Add /logarchive endpoint to nginx config (PROJQUAY-6932) ([#4946](https://github.com/quay/quay/issues/4946))
- [c51c99e83](https://github.com/quay/quay/commit/c51c99e839c026be4338ae30ffc01bac716e27fc): route /buildlogs to backend for React UI (PROJQUAY-6767) ([#4725](https://github.com/quay/quay/issues/4725))
### Fix(Oauth)
- [a97ca5c23](https://github.com/quay/quay/commit/a97ca5c231c03f901d79d1019e5e3771fd126346): prevent redirect URI validation bypass (PROJQUAY-9849) ([#4635](https://github.com/quay/quay/issues/4635))
### Fix(Organization)
- [c3aaa87c4](https://github.com/quay/quay/commit/c3aaa87c475564299b64221b2b24c8922e351916): optimize get_organization_member_set to accept IDs directly (PROJQUAY-900) ([#4918](https://github.com/quay/quay/issues/4918))
### Fix(Quay-Rosa)
- [01bb1fb04](https://github.com/quay/quay/commit/01bb1fb0439e9bcd563e2864c8386252ad9879f8): service account annotation level (PROJQUAY-9228) ([#4697](https://github.com/quay/quay/issues/4697))
### Fix(Quota)
- [90803ded9](https://github.com/quay/quay/commit/90803ded9587f371e04ec32b18bb6335b7ccf9e8): block quota write operations without SUPERUSERS_FULL_ACCESS (PROJQUAY-9833) ([#4617](https://github.com/quay/quay/issues/4617))
### Fix(Secscan)
- [8b0eb84b4](https://github.com/quay/quay/commit/8b0eb84b43f3d726e46cbbdb012b078a29c135d6): Don't show inexistant stacktrace ([#4526](https://github.com/quay/quay/issues/4526))
### Fix(Sentry)
- [40d945805](https://github.com/quay/quay/commit/40d9458053c4ff33efd458dc91e845308deb3df4): filter out repo metadata when sending events (PROJQUAY-9436) ([#4723](https://github.com/quay/quay/issues/4723))
### Fix(Swagger)
- [786121f07](https://github.com/quay/quay/commit/786121f07bd4f2b60125b7d61f78a8d4beaf2747): duplicate parameters (PROJQUAY-0000) ([#4998](https://github.com/quay/quay/issues/4998))
### Fix(Tag)
- [72f892b7f](https://github.com/quay/quay/commit/72f892b7f9dbfa17b39183dc58a77034756a0d9e): add repo locking to retarget_tag (PROJQUAY-10340) ([#4966](https://github.com/quay/quay/issues/4966))
### Fix(Test)
- [71d219cc3](https://github.com/quay/quay/commit/71d219cc3557f0a4121bf1946bd5358cc06fa171): prevent MySQL deadlocks in parallel proxy model tests (PROJQUAY-0000) ([#4605](https://github.com/quay/quay/issues/4605))
### Fix(Ui)
- [5a0d7efec](https://github.com/quay/quay/commit/5a0d7efecd0c20e0fa70ca2c8c42757a3f0295cf): add label to show global readonly superuser in organizations list (PROJQUAY-9970) ([#4717](https://github.com/quay/quay/issues/4717))
- [36dff40df](https://github.com/quay/quay/commit/36dff40df782cb5cd7b5264f03ade7d5fcc0ed1e): show quota consumed column for all users in organizations list (PROJQUAY-9850) ([#4634](https://github.com/quay/quay/issues/4634))
- [9d0e3d29b](https://github.com/quay/quay/commit/9d0e3d29bc56d5c5eac023b76cf1c9fd15d092ab): preserve mirroring credentials when updating tag pattern (PROJQUAY-9608) ([#4410](https://github.com/quay/quay/issues/4410))
- [770e60b94](https://github.com/quay/quay/commit/770e60b9421c0e624e1dade19f362afb9cc5b186): Add OAuth state parameter for CSRF protection (PROJQUAY-9805) ([#4562](https://github.com/quay/quay/issues/4562))
- [129ca2ae2](https://github.com/quay/quay/commit/129ca2ae29725af758b2ecfe9e1d9d839da2170a): Enable organization/user visibility for read-only superusers (PROJQUAY-6882) ([#4545](https://github.com/quay/quay/issues/4545))
- [ebf9a06fd](https://github.com/quay/quay/commit/ebf9a06fd54e7a5caeae2fb7c01e14d4e95853c2): Add missing superuser routes to nginx to prevent 404 (PROJQUAY-9741) ([#4529](https://github.com/quay/quay/issues/4529))
- [a7d01d052](https://github.com/quay/quay/commit/a7d01d052d7eaee058feb60bda302cc700c41734): Add "Requires fresh login" checks for superuser operations (PROJQUAY-9658) ([#4451](https://github.com/quay/quay/issues/4451))
- [1863c0521](https://github.com/quay/quay/commit/1863c05213e8141f3ba4fd66d5630cb144475d90): Add infinite scroll and load more button to usage logs (PROJQUAY-9717) ([#4525](https://github.com/quay/quay/issues/4525))
- [decd22c42](https://github.com/quay/quay/commit/decd22c42508378a7436010e8a2fcd1128ad606f): Add missing operation types to usage logs chart (PROJQUAY-6881) ([#4530](https://github.com/quay/quay/issues/4530))
- [1541a5bea](https://github.com/quay/quay/commit/1541a5beafd0ed6aa4830262705dd02fa70269fc): Remove local dev test configs (PROJQUAY-9753) ([#4520](https://github.com/quay/quay/issues/4520))
- [ac5298f67](https://github.com/quay/quay/commit/ac5298f6790017cb436df5efd9ee148c5bf618cb): consolidate credential modals and fix state management issues (PROJQUAY-9630) ([#4472](https://github.com/quay/quay/issues/4472))
- [2448c7f33](https://github.com/quay/quay/commit/2448c7f332272d995d263421d385fd0e57690d71): superuser usage logs filter searches across all fields (PROJQUAY-9622) ([#4454](https://github.com/quay/quay/issues/4454))
- [6cd9b8535](https://github.com/quay/quay/commit/6cd9b8535edb49277b0b7bd13830820c71aa8dfd): fallback to user orgs when superuser API fails (PROJQUAY-9650) ([#4425](https://github.com/quay/quay/issues/4425))
- [38ced8eb0](https://github.com/quay/quay/commit/38ced8eb0ce50260184b659b0ecca705cfcbda15): add send recovery email option for superuser user management (PROJQUAY-9657) ([#4436](https://github.com/quay/quay/issues/4436))
- [44e363db5](https://github.com/quay/quay/commit/44e363db5c6edd6d890adfe43e1293cbc4adcb3d): add user status labels to organizations table (PROJQUAY-9656) ([#4431](https://github.com/quay/quay/issues/4431))
- [cb5796bfb](https://github.com/quay/quay/commit/cb5796bfbb118df22775d1b8cef32e4a3208f449): Add OAuth token authorization flow for assigned users (PROJQUAY-9632) ([#4428](https://github.com/quay/quay/issues/4428))
- [a37d9ba47](https://github.com/quay/quay/commit/a37d9ba47e9e8478d75683282ba0bdea9f24a646): display version and contact link on login page footer (PROJQUAY-9651) ([#4430](https://github.com/quay/quay/issues/4430))
- [7680d05c5](https://github.com/quay/quay/commit/7680d05c59ac209c241dc02259285c75c3de8862): remove team creation from robot user dropdown (PROJQUAY-9662) ([#4427](https://github.com/quay/quay/issues/4427))
- [1f434698a](https://github.com/quay/quay/commit/1f434698a4ffbb2107233c667fab2bd91c5d079f): display quota consumed for organizations and user namespaces (PROJQUAY-9641) ([#4422](https://github.com/quay/quay/issues/4422))
### Fix(Web)
- [6e57bced4](https://github.com/quay/quay/commit/6e57bced4903d3557499ea983eefea6796b46e87): conditionally show org email field based on FEATURE_MAILING (PROJQUAY-0000) ([#5063](https://github.com/quay/quay/issues/5063))
- [61481cd06](https://github.com/quay/quay/commit/61481cd0623f20b2ed4f5516289d72192d6b42da): prevent signin page branding flash (PROJQUAY-10089) ([#4986](https://github.com/quay/quay/issues/4986))
- [b97879cb5](https://github.com/quay/quay/commit/b97879cb5f830a6ddc57c46a620b860bcbafc025): Return standard error format for email failures (PROJQUAY-10418) ([#4952](https://github.com/quay/quay/issues/4952))
- [4a4d17fbd](https://github.com/quay/quay/commit/4a4d17fbda77a431813da8da7064f74a4ea2166d): clean up PluginMain (PROJQUAY-9124) ([#4881](https://github.com/quay/quay/issues/4881))
- [8e037dbc1](https://github.com/quay/quay/commit/8e037dbc1234563999a3ce278644adcff247ce0a): hide robot creation when ROBOTS_DISALLOW is enabled (PROJQUAY-7313) ([#4694](https://github.com/quay/quay/issues/4694))
- [c53a58426](https://github.com/quay/quay/commit/c53a58426423b41e55155d1b3c7c51ecfab42718): prevent signin page redirect loop (PROJQUAY-10090) ([#4770](https://github.com/quay/quay/issues/4770))
- [79a628cd8](https://github.com/quay/quay/commit/79a628cd859815be94915d09a023e6daf81c4274): display correct robot account permissions in modal (PROJQUAY-10084) ([#4766](https://github.com/quay/quay/issues/4766))
- [848595604](https://github.com/quay/quay/commit/8485956048a6eed715ca897cb51a6c9801726da4): display layers for multi-arch manifests (PROJQUAY-10020) ([#4761](https://github.com/quay/quay/issues/4761))
- [2c14bcadf](https://github.com/quay/quay/commit/2c14bcadf50f22c2c55543c56828f444aa267b91): hide the overview route for on prem (PROJQUAY-0000) ([#4737](https://github.com/quay/quay/issues/4737))
- [859300623](https://github.com/quay/quay/commit/85930062313afa0b696e07b1d3173240b6f226c5): sort Build ID column numerically as hex values (PROJQUAY-9895) ([#4701](https://github.com/quay/quay/issues/4701))
- [d04f98dbc](https://github.com/quay/quay/commit/d04f98dbcd508e7dc2e29744620aecd2ed992e2f): use template literals for Fetch Tag pull commands (PROJQUAY-9952) ([#4699](https://github.com/quay/quay/issues/4699))
- [63bb7af32](https://github.com/quay/quay/commit/63bb7af32b0b189f391c6c80d0971a92aa9a0b22): show error notification on org creation failure (PROJQUAY-9948) ([#4691](https://github.com/quay/quay/issues/4691))
- [c6d948e11](https://github.com/quay/quay/commit/c6d948e11b4875e3ee0e46a32380b7e8786d14e1): display 0.00 KiB instead of N/A for zero sizes (PROJQUAY-9860) ([#4686](https://github.com/quay/quay/issues/4686))
- [acfbf1cb6](https://github.com/quay/quay/commit/acfbf1cb6d2a27e4bca121c2d4aecd1242a0d068): enable user self-service email changes when FEATURE_MAILING enabled (PROJQUAY-9879) ([#4675](https://github.com/quay/quay/issues/4675))
- [9337b87f0](https://github.com/quay/quay/commit/9337b87f0e1d8039728cf850098cc7237e098ae8): disable buttons for global readonly superuser (PROJQUAY-9873) ([#4665](https://github.com/quay/quay/issues/4665))
- [754196f9a](https://github.com/quay/quay/commit/754196f9ac1031e40825d8a078d86315bb3e7f78): use correct terminology in user settings panel (PROJQUAY-9884) ([#4659](https://github.com/quay/quay/issues/4659))
- [0b8e74f5a](https://github.com/quay/quay/commit/0b8e74f5acedd65c1c27b95f86c71e81083c8945): resolve user settings log display issues (PROJQUAY-9881) ([#4657](https://github.com/quay/quay/issues/4657))
- [72d1e4f39](https://github.com/quay/quay/commit/72d1e4f39867fa5fa2f91c1f6d7636271c399bf2): show user namespace quota for non-superusers (PROJQUAY-9886) ([#4658](https://github.com/quay/quay/issues/4658))
- [6bc089b61](https://github.com/quay/quay/commit/6bc089b61ced32e194fca5b6573f00c247df5e39): use correct error modal titles for different operations (PROJQUAY-9874) ([#4655](https://github.com/quay/quay/issues/4655))
- [37ca1eaf2](https://github.com/quay/quay/commit/37ca1eaf2d229da72ebb55252396cd7c0a43bc76): hide Enable Team Sync when FEATURE_TEAM_SYNCING is false (PROJQUAY-9878) ([#4654](https://github.com/quay/quay/issues/4654))
- [cdd8259c1](https://github.com/quay/quay/commit/cdd8259c144be5fe718f2542e6439c4f1632058d): load external scripts only when BILLING enabled (PROJQUAY-9803) ([#4623](https://github.com/quay/quay/issues/4623))
- [79f75e24b](https://github.com/quay/quay/commit/79f75e24b6275375ab56ca41208a07c00b5315bb): display avatars for all entries in org table (PROJQUAY-9749) ([#4615](https://github.com/quay/quay/issues/4615))
- [b4f1ef63c](https://github.com/quay/quay/commit/b4f1ef63c6258961992a920fadbd981ebcc9fe92): hide Add Limit form in view-only quota pages (PROJQUAY-9845) ([#4622](https://github.com/quay/quay/issues/4622))
- [f5db7ddb5](https://github.com/quay/quay/commit/f5db7ddb5b153d8bf544349c34e16597ba19232e): sort Build History by timestamp instead of string (PROJQUAY-9686) ([#4619](https://github.com/quay/quay/issues/4619))
- [b352135a8](https://github.com/quay/quay/commit/b352135a857f99ca416424958ec46312734c0fe3): validate quota value input accepts only numbers (PROJQUAY-9837) ([#4614](https://github.com/quay/quay/issues/4614))
- [63cb0c092](https://github.com/quay/quay/commit/63cb0c09203d2ad48fdc553203f52c1c1bc0664a): add CSRF protection to assign_user_to_app endpoint (PROJQUAY-9836) ([#4616](https://github.com/quay/quay/issues/4616))
- [6160982a5](https://github.com/quay/quay/commit/6160982a576088134caf39e3a8877a04e8baf728): fetch build logs from separate endpoint in superuser panel (PROJQUAY-9714) ([#4493](https://github.com/quay/quay/issues/4493))
- [fadd126fc](https://github.com/quay/quay/commit/fadd126fcb97e0a411c0f8b62ab77573dbeba6e6): fix inline markdown code rendering (PROJQUAY-9809) ([#4569](https://github.com/quay/quay/issues/4569))
- [110956731](https://github.com/quay/quay/commit/110956731fe295a7aff2e9609c24c45a4fd13241): hide user tabs when superuser views other users (PROJQUAY-9753) ([#4547](https://github.com/quay/quay/issues/4547))
- [47f7e1c91](https://github.com/quay/quay/commit/47f7e1c9102e1ed49e121b3473b2ee81d7bc94d8): hide 'Last Updated' for OIDC team sync (PROJQUAY-9773) ([#4546](https://github.com/quay/quay/issues/4546))
- [842905a30](https://github.com/quay/quay/commit/842905a3002a943e73a4054c6d72c13ea4b07b71): use correct API endpoint for user quota (PROJQUAY-9785) ([#4541](https://github.com/quay/quay/issues/4541))
- [725132d45](https://github.com/quay/quay/commit/725132d45f351fd5ca11250c765565682305bc86): display backend-generated password in user creation (PROJQUAY-9780) ([#4542](https://github.com/quay/quay/issues/4542))
- [a123b72d0](https://github.com/quay/quay/commit/a123b72d02b7ad7fecaac14107c962a69e9ed05b): handle user deletion via Actions dropdown (PROJQUAY-9788) ([#4539](https://github.com/quay/quay/issues/4539))
- [573a03e98](https://github.com/quay/quay/commit/573a03e98b021c54fc0732ce45a3f431254aceb7): hide Create User button for external authentication in superuser panel (PROJQUAY-9736) ([#4495](https://github.com/quay/quay/issues/4495))
- [d7bf0f37f](https://github.com/quay/quay/commit/d7bf0f37fd74fedc6a320dc9548f95b7a1b694ea): hide change email/password for external auth in superuser panel (PROJQUAY-9747) ([#4503](https://github.com/quay/quay/issues/4503))
- [42775d4d9](https://github.com/quay/quay/commit/42775d4d9d1bcea5b5a1051b0b551367f8b69b34): use correct API endpoints for user namespace quota limits (PROJQUAY-9730) ([#4494](https://github.com/quay/quay/issues/4494))
- [2f9c862fe](https://github.com/quay/quay/commit/2f9c862fe7eb72c5839459a5f2b934f49417f8e8): redirect to username confirmation page after LDAP login (PROJQUAY-9735) ([#4500](https://github.com/quay/quay/issues/4500))
- [577b01725](https://github.com/quay/quay/commit/577b0172511c2dae811665d9b0c6d793bee84ef9): show correct error when email verification required (PROJQUAY-9661) ([#4489](https://github.com/quay/quay/issues/4489))
- [0630a7fcc](https://github.com/quay/quay/commit/0630a7fcc3d0ffdd08ef76271c617f0e5f2dedd5): display backend error message for INVITE_ONLY_USER_CREATION (PROJQUAY-9503) ([#4458](https://github.com/quay/quay/issues/4458))
- [b325396b4](https://github.com/quay/quay/commit/b325396b478d965abb37053c5caeadb7cdb939a4): support shorthand organization and repository URLs with redirect (PROJQUAY-9580) ([#4456](https://github.com/quay/quay/issues/4456))
- [faf1376d9](https://github.com/quay/quay/commit/faf1376d9d69ad70c3187e92a2a64412468303aa): display relative time for application token dates with tooltip (PROJQUAY-9631) ([#4443](https://github.com/quay/quay/issues/4443))
- [6ab2a5d6f](https://github.com/quay/quay/commit/6ab2a5d6f7184f198b5b0214d20440dbf2957698): use single quotes in container login commands (PROJQUAY-9683) ([#4446](https://github.com/quay/quay/issues/4446))
### Fix(Web,Data)
- [b5c68b164](https://github.com/quay/quay/commit/b5c68b164b923475961b52054f15c4ffd84a10e3): immutability policy fixes (PROJQUAY-10500) ([#5043](https://github.com/quay/quay/issues/5043))
### Metrics
- [c24a2fd22](https://github.com/quay/quay/commit/c24a2fd22f5f95552e15e0a974799215ede6fb7c): rename namespace label to avoid conflict (PROJQUAY-9388) ([#4746](https://github.com/quay/quay/issues/4746))
- [5cbdf7ba3](https://github.com/quay/quay/commit/5cbdf7ba3ca267fce84e7193bc1cbd68e0f566c6): add support for flask request buckets (PROJQUAY-9853) ([#4638](https://github.com/quay/quay/issues/4638))
### Mirror
- [2bc11ea06](https://github.com/quay/quay/commit/2bc11ea067307ba49033e51f1e111f217c52cb7c): Add architecture filter to RepoMirrorConfig (PROJQUAY-10255) ([#4852](https://github.com/quay/quay/issues/4852))
### NO-ISSUE: Deps
- [44ea017d6](https://github.com/quay/quay/commit/44ea017d635509939f95a244e5701e5750874a4a): update our build deps for 3.17 ([#5218](https://github.com/quay/quay/issues/5218))
### Oci
- [7eacbffd1](https://github.com/quay/quay/commit/7eacbffd118c91dc8333454f2bd6296557f423f1): Sparse index support for OCI indexes (PROJQUAY-3114) ([#4736](https://github.com/quay/quay/issues/4736))
### PROJQUAY-10588: Feat(Db)
- [c0f766ab5](https://github.com/quay/quay/commit/c0f766ab5301a102225482c34818fbbc4a1bc7aa): add OrganizationContactEmail table and migr… ([#5291](https://github.com/quay/quay/issues/5291))
### PROJQUAY-10683: Chore(Deps)
- [35a9ee536](https://github.com/quay/quay/commit/35a9ee536e8ab87356632c7e1b2b13b2cac123ae): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5260](https://github.com/quay/quay/issues/5260))
### Proxy
- [d31e30a3f](https://github.com/quay/quay/commit/d31e30a3f762f422fb60e3d877ee132842eb8506): Drop error 403 token requests for anonymous pulls (PROJQUAY-9012) ([#4235](https://github.com/quay/quay/issues/4235))
### Pullstats
- [3d2248d72](https://github.com/quay/quay/commit/3d2248d7231e64604048d6ab93484e27faf59049): updated bulk upsert function to track correct pull count and timestamp in case of race condition (PROJQUAY-9684) ([#4463](https://github.com/quay/quay/issues/4463))
### Revert
- [747d1694c](https://github.com/quay/quay/commit/747d1694cd8a08e9f8108a21603fe65412ba6415): tracing improving otlp handling (PROJQUAY-8902) ([#4438](https://github.com/quay/quay/issues/4438))
### Sentry
- [aa1188024](https://github.com/quay/quay/commit/aa1188024d9ebeed29d5bfe5fd6c22ef87d52ef3): added additional filtering for sentry events (PROJQUAY-9436) ([#4418](https://github.com/quay/quay/issues/4418))
### Test(Endpoints)
- [b7a5b448a](https://github.com/quay/quay/commit/b7a5b448a7aa1011be2bdd61b810d6dadc0862c3): add registry integration tests for immutability (PROJQUAY-10164) ([#5044](https://github.com/quay/quay/issues/5044))
### Test(Web)
- [86bb80857](https://github.com/quay/quay/commit/86bb8085733b5b95c46591bd7fd6f5cd7e90f23f): enable ignoreHTTPSErrors in playwright ([#5032](https://github.com/quay/quay/issues/5032))
- [04eca9c08](https://github.com/quay/quay/commit/04eca9c080c7b73ba530eae854cd4d6686d7fdf4): don't start webServer in prow ([#5013](https://github.com/quay/quay/issues/5013))
- [6045a28a2](https://github.com/quay/quay/commit/6045a28a201cb7c6eb0790efb1bb2c5dc33893e3): add auto-skip fixture for container runtime ([#4909](https://github.com/quay/quay/issues/4909))
- [6cb20da31](https://github.com/quay/quay/commit/6cb20da31da082d2e3ea5b9f49b46017df9a87f8): delete migrated files and migrate org settings ([#4889](https://github.com/quay/quay/issues/4889))
- [8851add61](https://github.com/quay/quay/commit/8851add610c46111d96ed62d173837ff719425ab): migrate signin.cy.ts to Playwright ([#4851](https://github.com/quay/quay/issues/4851))
- [2109cfeba](https://github.com/quay/quay/commit/2109cfeba24127dc3d5da24df59ab3cad7ce5081): migrate usage-logs e2e tests to Playwright ([#4844](https://github.com/quay/quay/issues/4844))
- [439a7ce23](https://github.com/quay/quay/commit/439a7ce2327728eb7e9560a8c96acffb3b9799cc): delete migrated cypress tests ([#4834](https://github.com/quay/quay/issues/4834))
- [5509c8555](https://github.com/quay/quay/commit/5509c85554e30f72f97a385b627fe3fcaa867948): migrate proxy-cache e2e tests from Cypress to Playwright ([#4789](https://github.com/quay/quay/issues/4789))
- [3c5fd96d4](https://github.com/quay/quay/commit/3c5fd96d4bc08364cc525e1167fa0ba05882ff4e): migrate update-user tests from Cypress to Playwright ([#4788](https://github.com/quay/quay/issues/4788))
- [31e8f5ff2](https://github.com/quay/quay/commit/31e8f5ff2182c4c793c2ebf81d34257ad1e9c138): more playwright migrations ([#4775](https://github.com/quay/quay/issues/4775))
- [c6eb6b573](https://github.com/quay/quay/commit/c6eb6b573d0fee7411ba5b9cbf175f77b7c18a67): migrate more tests to playwright ([#4773](https://github.com/quay/quay/issues/4773))
- [0638c1918](https://github.com/quay/quay/commit/0638c191837a1aee5809bb1d434f051eb34442e3): migrate more tests to playwright ([#4767](https://github.com/quay/quay/issues/4767))
- [e21a9caae](https://github.com/quay/quay/commit/e21a9caae2d44514dba265dbd6ea1df7b4db8a5d): fix service-keys tests failing due to past expiration dates ([#4768](https://github.com/quay/quay/issues/4768))
- [ef1974688](https://github.com/quay/quay/commit/ef1974688e4fa5dc2c78ac24234cbddfed05e013): migrate more tests to playwright ([#4762](https://github.com/quay/quay/issues/4762))
- [5a86c7a57](https://github.com/quay/quay/commit/5a86c7a57fc24f711e078ce9e90d9e07e019036a): migrate some tests and improve framework ([#4760](https://github.com/quay/quay/issues/4760))
- [05495a299](https://github.com/quay/quay/commit/05495a299566c8cc0fa0f4198ebf282a30d86588): migrate more tests to playwright ([#4741](https://github.com/quay/quay/issues/4741))
- [0ac849906](https://github.com/quay/quay/commit/0ac84990670fac61805c02f99d2939a51f1a4094): consolidate Playwright API utils into ApiClient class ([#4739](https://github.com/quay/quay/issues/4739))
- [c52deaa6b](https://github.com/quay/quay/commit/c52deaa6b334789b779f7808b31fb9d33c43f1be): migrate some cypress tests to playwright ([#4734](https://github.com/quay/quay/issues/4734))
- [95b4ee465](https://github.com/quay/quay/commit/95b4ee4656521d16585ea885cbd2c269a8bb2948): mark usage logs test as skipped due to flake ([#4718](https://github.com/quay/quay/issues/4718))
### Test(Web): @Auth
- [cda65e29d](https://github.com/quay/quay/commit/cda65e29d9da7cde43084409331ca990267a10ad): X auto-skip tag pattern ([#4793](https://github.com/quay/quay/issues/4793))
### Ui
- [e7988418f](https://github.com/quay/quay/commit/e7988418f9af8eca6d0156af0826de1878f3b566): ensure logout redirects to signin on network error (PROJQUAY-9792) ([#4652](https://github.com/quay/quay/issues/4652))
- [f57ac3f67](https://github.com/quay/quay/commit/f57ac3f67f794e6b70e1b16f257d6471e91f8f23): checking field content in superuser build logs (PROJQUAY-9714) ([#4640](https://github.com/quay/quay/issues/4640))
- [40ee3a546](https://github.com/quay/quay/commit/40ee3a5468917f2b99ecb29952c011a23e60aecb): prevent redirect to signin after OIDC username confirmation (PROJQUAY-9835) ([#4629](https://github.com/quay/quay/issues/4629))
- [4cddc368e](https://github.com/quay/quay/commit/4cddc368e9e12655172fee40cfa61d774ab16f41): surfacing re-prompt for password (PROJQUAY-9844) ([#4624](https://github.com/quay/quay/issues/4624))
- [b2141c1d6](https://github.com/quay/quay/commit/b2141c1d60aab1f62ca6afb6e9addb4575a53866): fix select during org delete bug (PROJQUAY-9843) ([#4628](https://github.com/quay/quay/issues/4628))
- [431094e24](https://github.com/quay/quay/commit/431094e244edcef7c865f757313bdacafd860723): normalize user settings tabs (PROJQUAY-9814) ([#4597](https://github.com/quay/quay/issues/4597))
- [fc913d0f1](https://github.com/quay/quay/commit/fc913d0f18df64fdb584feab59c7c95ebb10cd37): redirect new UI super user for fresh login when authentication type is OIDC (PROJQUAY-9748) ([#4571](https://github.com/quay/quay/issues/4571))
- [aa3079b2a](https://github.com/quay/quay/commit/aa3079b2a60b8d73aa9151c52db648e701fc4304): adding redirect to update info page (PROJQUAY-9744) ([#4579](https://github.com/quay/quay/issues/4579))
- [2bf41caba](https://github.com/quay/quay/commit/2bf41caba124955e6b4bdb9f53c5c65079e2ea64): removing feedback banner (PROJQUAY-9811) ([#4577](https://github.com/quay/quay/issues/4577))
- [dfc4137d3](https://github.com/quay/quay/commit/dfc4137d3698320aa1f1aaa02af1754c3112fee4): allow for team creation while creating notification (PROJQUAY-9727) ([#4570](https://github.com/quay/quay/issues/4570))
- [a9d2d8950](https://github.com/quay/quay/commit/a9d2d89505c823094fee430752f66fecb8bd084e): rendering error for splunk logs (PROJQUAY-6934) ([#4558](https://github.com/quay/quay/issues/4558))
- [db275c441](https://github.com/quay/quay/commit/db275c441b04989146194b60d7e0622be5794375): paginating application tokens (PROJQUAY-9778) ([#4523](https://github.com/quay/quay/issues/4523))
- [1b2649b3d](https://github.com/quay/quay/commit/1b2649b3d26c9dfa3781fd1ff4987c623b11dd34): fixing redirect on org deletion (PROJQUAY-9742) ([#4514](https://github.com/quay/quay/issues/4514))
### Uibug
- [bd25dcc34](https://github.com/quay/quay/commit/bd25dcc34c1480c6a9e927f5ea4eec1161f696f4): updated new UI to ask user to verify the mail when creating new account with email enabled (PROJQUAY-9655) ([#4432](https://github.com/quay/quay/issues/4432))
### [Redhat-3.17] Chore
- [459ce3e87](https://github.com/quay/quay/commit/459ce3e87ce769a8389893417e4539a0b7f59a54): disable supervisord logfile writing ([#5084](https://github.com/quay/quay/issues/5084))
### [Redhat-3.17] Chore(Deps): PROJQUAY-10551
- [1657d2b5a](https://github.com/quay/quay/commit/1657d2b5a778dcd93c38024885d69bade0913960): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5132](https://github.com/quay/quay/issues/5132))
### [Redhat-3.17] Deps
- [7550c2af4](https://github.com/quay/quay/commit/7550c2af48681b0a80f154bb554e2be52b0d68e0): upgrade of cryptography from 44.0.1 to 46.0.5 (PROJQUAY-10533) ([#5106](https://github.com/quay/quay/issues/5106))
### [Redhat-3.17] Feat(Web)
- [ac59f8e4e](https://github.com/quay/quay/commit/ac59f8e4ec5ef048bb169878bca0bed3f156f179): add manifest track visualization for tags (PROJQUAY-9592) ([#5123](https://github.com/quay/quay/issues/5123))
### [Redhat-3.17] Fix
- [bb1404391](https://github.com/quay/quay/commit/bb1404391223d4d6b61b6c2465f569cca94e9b87): log_action failed error message loses all context (PROJQUAY-10604) ([#5121](https://github.com/quay/quay/issues/5121))
- [9b8dada99](https://github.com/quay/quay/commit/9b8dada99d9fb6f9b833ed54d91d77ee57b20db9): use resolvable hostname in org mirror E2E tests (PROJQUAY-10630) ([#5113](https://github.com/quay/quay/issues/5113))
### [Redhat-3.17] Fix(Security)
- [729cfdfb1](https://github.com/quay/quay/commit/729cfdfb111f4916556585679bb463421a1e1b8c): prevent SSRF in org mirroring API (PROJQUAY-10572) ([#5112](https://github.com/quay/quay/issues/5112))
### [Redhat-3.17] Fix(Storage)
- [b0bf643df](https://github.com/quay/quay/commit/b0bf643df3695b3fef99fbe3b4efae326ac678b4): fall back to pure-Python rsa for CloudFront signing (PROJQUAY-10609) ([#5118](https://github.com/quay/quay/issues/5118))
### [Redhat-3.17] NO-ISSUE
- [1d6b55b47](https://github.com/quay/quay/commit/1d6b55b477700606cf7b381bf0cd94f8c0f99daa): freeze clock in expiration test to avoid midnight wrap ([#5364](https://github.com/quay/quay/issues/5364))
### [Redhat-3.17] NO-ISSUE: Chore(Ci)
- [d26e23255](https://github.com/quay/quay/commit/d26e232552c38d2afe561b26b5ce3a65cb9b9db3): allow branch prefix for cherrypicks ([#5142](https://github.com/quay/quay/issues/5142))
### [Redhat-3.17] NO-ISSUE: Chore(Config-Tool)
- [daed9ec1d](https://github.com/quay/quay/commit/daed9ec1df4ffe7f29cdc4187b11137403a34bb7): remove old package.json ([#5134](https://github.com/quay/quay/issues/5134))
### [Redhat-3.17] NO-ISSUE: Ci(Lint)
- [fbe2383db](https://github.com/quay/quay/commit/fbe2383dbe3a2b2b90c26dc27736fa7389201c2d): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5141](https://github.com/quay/quay/issues/5141))
### [Redhat-3.17] NO-ISSUE: Deps
- [10aa8a699](https://github.com/quay/quay/commit/10aa8a699e3ea839a7424ee0528efc1f0c232710): downgrade setuptools ([#5192](https://github.com/quay/quay/issues/5192))
- [ef70b4879](https://github.com/quay/quay/commit/ef70b487905577e57ffbf06b85b161fd7d56d554): update build requirements.txt ([#5188](https://github.com/quay/quay/issues/5188))
### [Redhat-3.17] NO-ISSUE: Feat(Ci)
- [f494bd03f](https://github.com/quay/quay/commit/f494bd03f668b61adcd95902aaa99ebe08bfeeb4): enable Clair security scanner in Playwright CI ([#5469](https://github.com/quay/quay/issues/5469))
### [Redhat-3.17] NO-ISSUE: Feat(Ui)
- [c84179a57](https://github.com/quay/quay/commit/c84179a5789a65a075548767e35fd1d167e56577): add timezone indicator to FormDateTimePicker ([#5379](https://github.com/quay/quay/issues/5379))
### [Redhat-3.17] NO-ISSUE: Fix(Ui)
- [3d59e8ad4](https://github.com/quay/quay/commit/3d59e8ad4021d9f8d8d40840cc0325bb346662af): crash on tags page for manifests without platform metadata ([#5455](https://github.com/quay/quay/issues/5455))
### [Redhat-3.17] NO-ISSUE: Test(E2e)
- [dcf81a8af](https://github.com/quay/quay/commit/dcf81a8af88bb5f35308bb1e62acfb9dbabb32c1): migrate superuser-org-actions from cy to pw ([#5160](https://github.com/quay/quay/issues/5160))
- [6a12da4b3](https://github.com/quay/quay/commit/6a12da4b3bc0559b132263bd467a3586f862e46e): migrate tags-expanded-view and tags-signatures from Cypress to Playwright ([#5173](https://github.com/quay/quay/issues/5173))
- [85f81ecba](https://github.com/quay/quay/commit/85f81ecbab1a2861a0a92a6b00e2ff2b2c1b2452): migrate manage-team-members from Cypress to Playwright ([#5164](https://github.com/quay/quay/issues/5164))
### [Redhat-3.17] PROJQUAY-10168: Fix(Security)
- [55c3e661c](https://github.com/quay/quay/commit/55c3e661cadab343b330625f609ed0b65ab318cf): harden Dockerfile with DROP ALL alignment ([#5338](https://github.com/quay/quay/issues/5338))
### [Redhat-3.17] PROJQUAY-10273: Fix(Web)
- [5d0f6ee3a](https://github.com/quay/quay/commit/5d0f6ee3a11ae9ce3e0fd617b541da5030ed57f8): add Docker Configuration tab to robot account credentials modal ([#5348](https://github.com/quay/quay/issues/5348))
### [Redhat-3.17] PROJQUAY-10419: Deps
- [c04f5ed5b](https://github.com/quay/quay/commit/c04f5ed5b33ec013ff52e2b0cd5921251e7aac83): Update lodash to version 4.17.23  ([#5144](https://github.com/quay/quay/issues/5144))
### [Redhat-3.17] PROJQUAY-10499: Fix(Data)
- [91e578a3a](https://github.com/quay/quay/commit/91e578a3a196cc62fabbffae3361e5ce4091ac40): prevent GC from deleting immutable tags with expiration ([#5380](https://github.com/quay/quay/issues/5380))
- [b35067daf](https://github.com/quay/quay/commit/b35067daff24ff4eb406587e5ec234bb6330b871): prevent GC from deleting immutable tags with expiration ([#5394](https://github.com/quay/quay/issues/5394))
### [Redhat-3.17] PROJQUAY-10500: Fix(Web)
- [58c710b1a](https://github.com/quay/quay/commit/58c710b1ad861d1a87fe20a7c1a130f45048ff16): prevent infinite loop crash when editing labels on tags ([#5451](https://github.com/quay/quay/issues/5451))
### [Redhat-3.17] PROJQUAY-10503: Feat(Web)
- [4f173cc39](https://github.com/quay/quay/commit/4f173cc395e610142858f6220f557f1ffd6b9df3): add bulk remove immutability action for tags ([#5452](https://github.com/quay/quay/issues/5452))
### [Redhat-3.17] PROJQUAY-10504: Fix(V2)
- [253735676](https://github.com/quay/quay/commit/253735676f4e2cee7352ddd9cd6fd403903797a6): block manifest deletion by digest when tags are immutable ([#5362](https://github.com/quay/quay/issues/5362))
### [Redhat-3.17] PROJQUAY-10506: Deps
- [abaa538a9](https://github.com/quay/quay/commit/abaa538a96f96f49a4e0afd8001e2f8e75db9531): upgrade of Authlib to 1.6.6  ([#5294](https://github.com/quay/quay/issues/5294))
### [Redhat-3.17] PROJQUAY-10508: Fix(Autoprune)
- [c28df5f79](https://github.com/quay/quay/commit/c28df5f7923f3531a7e6742cafbe26f57da963dd): handle immutable tags gracefully in prune_tags ([#5504](https://github.com/quay/quay/issues/5504))
### [Redhat-3.17] PROJQUAY-10544: Chore(Deps)
- [883eda62a](https://github.com/quay/quay/commit/883eda62a4bfe2188acdb31751916d80430f1e9c): bump axios from 1.12.0 to 1.13.5 in /web ([#5176](https://github.com/quay/quay/issues/5176))
### [Redhat-3.17] PROJQUAY-10573: Fix(Api)
- [61756a3da](https://github.com/quay/quay/commit/61756a3daba8d52013e22234e2798e734c2c99b0): mitigate ReDoS in immutability policy regex patterns ([#5409](https://github.com/quay/quay/issues/5409))
### [Redhat-3.17] PROJQUAY-10573: Fix(Data)
- [126f21ef7](https://github.com/quay/quay/commit/126f21ef7f466f8a6bbfec86dadc8dfe05d95dbf): Revert use RE2 engine for immutability policy regex to prevent ReDoS ([#5214](https://github.com/quay/quay/issues/5214))
- [28c4b6d2c](https://github.com/quay/quay/commit/28c4b6d2cfd36b13e76591ebad8a51b57ddca5f8): use RE2 engine for immutability policy regex to prevent ReDoS ([#5159](https://github.com/quay/quay/issues/5159))
### [Redhat-3.17] PROJQUAY-10574: Fix(Ui)
- [e579f4f2c](https://github.com/quay/quay/commit/e579f4f2c02db4c6bb47e94eb8dba36af20de59e): use string-based tab IDs in Settings ([#5363](https://github.com/quay/quay/issues/5363))
### [Redhat-3.17] PROJQUAY-10586: Fix(Splunk)
- [965106b96](https://github.com/quay/quay/commit/965106b96bd1a6b1aa29f05348a4562e42bf3d8c): datetime serialization in audit logs ([#5234](https://github.com/quay/quay/issues/5234))
### [Redhat-3.17] PROJQUAY-10625: Fix(Nginx)
- [7d7a467a6](https://github.com/quay/quay/commit/7d7a467a61780a426752e69736f59ec88c0a565c): catch all react rewrite ([#5171](https://github.com/quay/quay/issues/5171))
### [Redhat-3.17] PROJQUAY-10652: Deps
- [53240f65a](https://github.com/quay/quay/commit/53240f65a5650c3af4f8060da74213effc6bc813): upgrade of minimatch to 3.1.5  ([#5213](https://github.com/quay/quay/issues/5213))
### [Redhat-3.17] PROJQUAY-10656: Fix
- [be9865b52](https://github.com/quay/quay/commit/be9865b52debee825c3a1c1f6c7f216141d6af5d): preserve site-packages in PYTHONPATH for alembic migrations ([#5162](https://github.com/quay/quay/issues/5162))
### [Redhat-3.17] PROJQUAY-10665: Fix(Data)
- [74736c91d](https://github.com/quay/quay/commit/74736c91d12ce9291c336e869ac0262421ee592f): remove unbounded user cache in Splunk log mapper ([#5203](https://github.com/quay/quay/issues/5203))
### [Redhat-3.17] PROJQUAY-10668: Fix(Permissions)
- [000d0565e](https://github.com/quay/quay/commit/000d0565e35e557eb16d26f613d0e8aed36ed754): add batch team permission checking ([#5343](https://github.com/quay/quay/issues/5343))
### [Redhat-3.17] PROJQUAY-10673: Fix(Ui)
- [ba65dd21d](https://github.com/quay/quay/commit/ba65dd21dbd43766e17486632dca6ce83b49e40b): enforce mutual exclusion between Org Mirror, Proxy Cache, and Immutability tabs ([#5410](https://github.com/quay/quay/issues/5410))
### [Redhat-3.17] PROJQUAY-10674: Fix(Web)
- [e83788d49](https://github.com/quay/quay/commit/e83788d4905e84c46b58ca7d3642865b2aa68ada): add org_mirror events to Usage Logs chart ([#5257](https://github.com/quay/quay/issues/5257))
### [Redhat-3.17] PROJQUAY-10675: Fix(Orgmirror)
- [7d15c125a](https://github.com/quay/quay/commit/7d15c125a17cecef315459f6f8c07fc473a08712): omit public param when authenticated ([#5276](https://github.com/quay/quay/issues/5276))
### [Redhat-3.17] PROJQUAY-10691: Fix(Data)
- [6ce62b21b](https://github.com/quay/quay/commit/6ce62b21bc9c5afd2c2986dd2745140bf1d90d89): replace N+1 query with batch SELECT+INSERT in sync_discovered_repos ([#5361](https://github.com/quay/quay/issues/5361))
### [Redhat-3.17] PROJQUAY-10738: Fix(Web)
- [0c3c8e02f](https://github.com/quay/quay/commit/0c3c8e02fac1440f20e07b00e39c868914cd4e74): persist org mirror setup mode across tab switches ([#5321](https://github.com/quay/quay/issues/5321))
### [Redhat-3.17] PROJQUAY-10739: Fix(Web)
- [4274716ed](https://github.com/quay/quay/commit/4274716edb59210fe3d989adb32678f1501ebf06): replace datetime-local with DatePicker+TimePicker ([#5285](https://github.com/quay/quay/issues/5285))
### [Redhat-3.17] PROJQUAY-10779: Fix(Web)
- [9c7b8d3be](https://github.com/quay/quay/commit/9c7b8d3be5071e61609091ddc7002e9a4214d609): add missing change_tag_immutability log description ([#5246](https://github.com/quay/quay/issues/5246))
### [Redhat-3.17] PROJQUAY-10788: Fix(Conf)
- [bd0e54da0](https://github.com/quay/quay/commit/bd0e54da0acd4877c207fc112cf051a4db70e1d7): use PYTHONPATH env var in supervisord config ([#5245](https://github.com/quay/quay/issues/5245))
### [Redhat-3.17] PROJQUAY-10789: Fix(Web)
- [1c5df89a3](https://github.com/quay/quay/commit/1c5df89a39939f5578b50f9512ab0ba15c3ce8bc): use local time in formatDateForInput ([#5258](https://github.com/quay/quay/issues/5258))
### [Redhat-3.17] PROJQUAY-10800: Fix(Log)
- [c8ac322a7](https://github.com/quay/quay/commit/c8ac322a7e734297abfc362c6796a84091943e4a): make Splunk HEC search_token optional with graceful UI degradation ([#5369](https://github.com/quay/quay/issues/5369))
### [Redhat-3.17] PROJQUAY-10819: Fix(Orgmirror)
- [9d0b79e53](https://github.com/quay/quay/commit/9d0b79e53594e880802b6c132c2b1b88d2a64973): use Link header for Harbor pagination ([#5322](https://github.com/quay/quay/issues/5322))
### [Redhat-3.17] PROJQUAY-10824: Fix(Orgmirror)
- [ce90fd5d1](https://github.com/quay/quay/commit/ce90fd5d1913b173afa9f942ba356ba1b0440f10): enforce mutual exclusion between org mirror and repo-level features ([#5357](https://github.com/quay/quay/issues/5357))
### [Redhat-3.17] PROJQUAY-10827: Fix(Data)
- [226c86352](https://github.com/quay/quay/commit/226c86352f1d11dca56f870d6ff2f5b87d8a6c7b): invoke immutable label handler during manifest push ([#5396](https://github.com/quay/quay/issues/5396))
### [Redhat-3.17] PROJQUAY-10835: Fix(Permissions)
- [be3d84759](https://github.com/quay/quay/commit/be3d84759547c8b2b4611a42fb86121759781033): allow global readonly superusers to read org mirror config ([#5355](https://github.com/quay/quay/issues/5355))
### [Redhat-3.17] PROJQUAY-10837: Fix(Ui)
- [2f7e98d9f](https://github.com/quay/quay/commit/2f7e98d9fe8000bc86ffb4d18c42940752bb9900): disable tag expiration editing for non-NORMAL repositories ([#5421](https://github.com/quay/quay/issues/5421))
### [Redhat-3.17] PROJQUAY-10845: Secscan
- [de689d5cb](https://github.com/quay/quay/commit/de689d5cb99d1cfbe576af624a2b672703339fed): Skip sending artifact images for scanning ([#5328](https://github.com/quay/quay/issues/5328))
### [Redhat-3.17] PROJQUAY-10846: Fix(Repomirror)
- [a577099a1](https://github.com/quay/quay/commit/a577099a1f688cc14efb12eecf12cf9a0e240b5a): require FEATURE_SPARSE_INDEX for sparse manifest list push ([#5374](https://github.com/quay/quay/issues/5374))
### [Redhat-3.17] PROJQUAY-10848: Fix(Mirror)
- [05b11b73f](https://github.com/quay/quay/commit/05b11b73f6f433d96858b575e766b4f291ee0265): add size limits on manifest lists during architecture filtering ([#5375](https://github.com/quay/quay/issues/5375))
### [Redhat-3.17] PROJQUAY-10849: Fix(Mirror)
- [d9f8ff436](https://github.com/quay/quay/commit/d9f8ff43633a978f31dfd69ba23aa52af78d3bed): remove credentials from mirror worker logs ([#5376](https://github.com/quay/quay/issues/5376))
### [Redhat-3.17] PROJQUAY-10850: Fix(Web)
- [741a6caef](https://github.com/quay/quay/commit/741a6caef3c42034f2003704dd1718a8d306ea61): disable bulk delete actions when all selected tags are immutable ([#5382](https://github.com/quay/quay/issues/5382))
### [Redhat-3.17] PROJQUAY-10855: Deps
- [f0870cf89](https://github.com/quay/quay/commit/f0870cf898356838df1b641548ff6a5a19375b3e): upgrade of Authlib to 1.6.7 ([#5325](https://github.com/quay/quay/issues/5325))
### [Redhat-3.17] PROJQUAY-10860: Fix(Data)
- [3c4a7179c](https://github.com/quay/quay/commit/3c4a7179cb79e48af83f89da3fb4894b2a6cb846): add audit logs for policy-driven tag immutability ([#5377](https://github.com/quay/quay/issues/5377))
### [Redhat-3.17] PROJQUAY-10865: Fix(Orgmirror)
- [cbaa933c9](https://github.com/quay/quay/commit/cbaa933c91f9bc0db040e662a0e64739cf758499): respect no_proxy for all adapter requests ([#5408](https://github.com/quay/quay/issues/5408))
- [a3de6eaa0](https://github.com/quay/quay/commit/a3de6eaa0eada0f79f9ff82673b0145644d64f1b): pass no_proxy config to requests proxies dict ([#5356](https://github.com/quay/quay/issues/5356))
### [Redhat-3.17] PROJQUAY-10877: Fix(Mirror)
- [3b9cf944e](https://github.com/quay/quay/commit/3b9cf944eb3347d9be6df4637abc4aa4fc10c1c7): fallback to page-size heuristic when Harbor Link header is stripped ([#5407](https://github.com/quay/quay/issues/5407))
### [Redhat-3.17] PROJQUAY-10878: Fix(Orgmirror)
- [f327a882d](https://github.com/quay/quay/commit/f327a882dabc4a63c9a6159a57bc72249a1cb12d): make MAX_DISCOVERY_DURATION configurable ([#5458](https://github.com/quay/quay/issues/5458))
### [Redhat-3.17] PROJQUAY-10883: Fix(Ui)
- [b8a8442a6](https://github.com/quay/quay/commit/b8a8442a61faea5bd4ab8199690e8f121981a288): default robot permission dropdown to None ([#5420](https://github.com/quay/quay/issues/5420))
### [Redhat-3.17] PROJQUAY-10885: Fix(Data)
- [8a5f1ba34](https://github.com/quay/quay/commit/8a5f1ba34c2116be1d239c2e9a5d329ec718a0d7): use fullmatch() for immutability tag pattern matching ([#5445](https://github.com/quay/quay/issues/5445))
### [Redhat-3.17] PROJQUAY-10921: Fix(Mirror)
- [67f294523](https://github.com/quay/quay/commit/67f294523fa045a8e4b136bbdf406bd15171bd09): architecture filter not applying to single-arch tags ([#5397](https://github.com/quay/quay/issues/5397))
### [Redhat-3.17] PROJQUAY-10922: Fix
- [675fe0414](https://github.com/quay/quay/commit/675fe04146fbcde4f08495133ba53238643eb007): block architecture filter when FEATURE_SPARSE_INDEX is disabled ([#5401](https://github.com/quay/quay/issues/5401))
### [Redhat-3.17] PROJQUAY-10923: Fix(Api)
- [ca105bee5](https://github.com/quay/quay/commit/ca105bee542d93cde981fbde158dbee3dfe34fbf): detect sparse manifests for mirrored repos ([#5399](https://github.com/quay/quay/issues/5399))
### [Redhat-3.17] PROJQUAY-10932: Fix(Web)
- [4aec7dcd4](https://github.com/quay/quay/commit/4aec7dcd43c2ebfbff0e1a6a933072eeccee5e66): skip email validation when FEATURE_MAILING is disabled ([#5456](https://github.com/quay/quay/issues/5456))
### [Redhat-3.17] PROJQUAY-10933: Fix(Orgmirror)
- [b65addb9f](https://github.com/quay/quay/commit/b65addb9f4a94438a345faac4d7fcdd476106fe6): verify connection fails for Quay user namespaces ([#5418](https://github.com/quay/quay/issues/5418))
### [Redhat-3.17] PROJQUAY-10946: Chore(Deps)
- [d5b716a77](https://github.com/quay/quay/commit/d5b716a7767b3df26fae9dd2464df3d32318a951): bump authlib from 1.6.7 to 1.6.9 ([#5430](https://github.com/quay/quay/issues/5430))
### [Redhat-3.17] PROJQUAY-10956: Fix(Orgmirror)
- [0b6bddb32](https://github.com/quay/quay/commit/0b6bddb32c42a373263fd001ec12f4bffc7866e2): show repo sync status counts instead of misleading overall state ([#5459](https://github.com/quay/quay/issues/5459))
### [Redhat-3.17] PROJQUAY-10961: Fix(Orgmirror)
- [a8ae6c991](https://github.com/quay/quay/commit/a8ae6c991b76da001ea950aa46d1763b690a2946): improve sync failure logging and credential management ([#5457](https://github.com/quay/quay/issues/5457))
### [Redhat-3.17] PROJQUAY-10978: Fix(Api)
- [a4459ecb3](https://github.com/quay/quay/commit/a4459ecb38b6ebd8782616d97634cd81c619f57a): enforce mutual exclusion between proxy cache and org mirror ([#5460](https://github.com/quay/quay/issues/5460))
### [Redhat-3.17] PROJQUAY-11028: Fix(Ui)
- [2ed25afc2](https://github.com/quay/quay/commit/2ed25afc27dc549b244b4d57d83160cfef26cc79): show Organization state tab when IMMUTABLE_TAGS is disabled ([#5478](https://github.com/quay/quay/issues/5478))
### [Redhat-3.17] PROJQUAY-11080: Fix(Ui)
- [c6ce49d24](https://github.com/quay/quay/commit/c6ce49d242c602a57c37afb44708ff811babda31): show state tab when PROXY_CACHE/ORG_MIRROR disabled ([#5523](https://github.com/quay/quay/issues/5523))
### [Redhat-3.17] PROJQUAY-1920: Fix(Config-Tool)
- [1c2bff570](https://github.com/quay/quay/commit/1c2bff5702cd6b8c6d4efb4dba1971166c70e4f8): use dynamic redirect URL for OIDC validation ([#5136](https://github.com/quay/quay/issues/5136))
### [Redhat-3.17] PROJQUAY-6631: Fix(Web,Api)
- [a8e2011e3](https://github.com/quay/quay/commit/a8e2011e35447897cab670a97d8f8af13532e7f8): allow global readonly superusers to see all repositories ([#5309](https://github.com/quay/quay/issues/5309))
### [Redhat-3.17] PROJQUAY-9750: Fix(Ui)
- [c870d358b](https://github.com/quay/quay/commit/c870d358bddd19d517f158f90bcb32d2e281d14d): replace datetime-local inputs with PatternFly DatePicker + TimePicker ([#5354](https://github.com/quay/quay/issues/5354))

<a name="v3.16.8"></a>
## [v3.16.8] - 2026-12-01
### [Redhat-3.16] NO-ISSUE: Chore(Build)
- [71cfc91d6](https://github.com/quay/quay/commit/71cfc91d63d0722ab7a23107f235eae76fc1a3ea): remove unused RPM lockfile ([#8284](https://github.com/quay/quay/issues/8284))
### [Redhat-3.16] NO-ISSUE: Chore(Release)
- [42edb3ce3](https://github.com/quay/quay/commit/42edb3ce345d8ab6dd299ec5a4ffaf2135e591c9): remove stray CHANGELOG.mdn ([#8257](https://github.com/quay/quay/issues/8257))
### [Redhat-3.16] NO-ISSUE: Fix(Build)
- [c942959d6](https://github.com/quay/quay/commit/c942959d6535ff8886064ae3521cf3df506cee58): set QUAY_VERSION from ART BUILD_VERSION ([#8263](https://github.com/quay/quay/issues/8263))
### [Redhat-3.16] NO-ISSUE: Test(Registry)
- [f9e0f3550](https://github.com/quay/quay/commit/f9e0f35504fbe370445f8587c23c16883a19449c): import registry app in endpoint security tests ([#8079](https://github.com/quay/quay/issues/8079))
### [Redhat-3.16] PROJQUAY-11902: Fix(Web)
- [676a7283c](https://github.com/quay/quay/commit/676a7283c2879dd2671ab9c7cbe5036e9604d3b7): add downstream dark logo branding ([#8154](https://github.com/quay/quay/issues/8154))
### [Redhat-3.16] PROJQUAY-12786: Chore(Changelog)
- [bb33d9aef](https://github.com/quay/quay/commit/bb33d9aef6c9274c27770b8431014d908afcdb20): prepare v3.16.8 release notes ([#8246](https://github.com/quay/quay/issues/8246))
### [Redhat-3.16] PROJQUAY-13613: Fix(Cve)
- [56a219c20](https://github.com/quay/quay/commit/56a219c203fedb7792ca94a78690b173434c2d6a): bump brace-expansion ([#8024](https://github.com/quay/quay/issues/8024))
### [Redhat-3.16] PROJQUAY-14008: Fix(Cve): CVE-2026-114613
- [eb14f8318](https://github.com/quay/quay/commit/eb14f8318be59fcebfeae89fa0a38aa823d7775d): Bump msgpack to 1.2.3 ([#7959](https://github.com/quay/quay/issues/7959))
### [Redhat-3.16] PROJQUAY-14033: Fix(Cve): CVE-2026-114616
- [ddc1ca1e6](https://github.com/quay/quay/commit/ddc1ca1e63252ceb86a4564d87c603798702f625): Bump Authlib to 1.9.1 ([#7973](https://github.com/quay/quay/issues/7973))
### [Redhat-3.16] PROJQUAY-14182: Fix(Cve): CVE-2026-119194
- [5349d1675](https://github.com/quay/quay/commit/5349d16759d698db3e62649a39a2503adb3c3b58): Bump pyasn1 to 0.6.5 ([#7983](https://github.com/quay/quay/issues/7983))
### [Redhat-3.16] PROJQUAY-14237: Chore(Deps)
- [32c92906b](https://github.com/quay/quay/commit/32c92906b070c75693b2f6ecfb57f97b9762f4c0): update Python dependency pins ([#8042](https://github.com/quay/quay/issues/8042))
### [Redhat-3.16] PROJQUAY-14307: Fix(Cve)
- [42a328627](https://github.com/quay/quay/commit/42a3286274cfd6e51286d91a7ef58a50a1dc32ca): bump azure-core to 1.38.0 ([#8091](https://github.com/quay/quay/issues/8091))
### [Redhat-3.16] PROJQUAY-14418: Fix(Storage)
- [8d030a335](https://github.com/quay/quay/commit/8d030a33561c885f98fb2f1b3f0b81eb4279c8b0): disable default boto checksums for GCS ([#8086](https://github.com/quay/quay/issues/8086))
### [Redhat-3.16] PROJQUAY-14541: Fix(Cve)
- [49a32e8ab](https://github.com/quay/quay/commit/49a32e8ab0bacc0af8d0b22019fa5c2894040ef1): CVE-2026-119025 - bump open to 11.0.0 ([#8217](https://github.com/quay/quay/issues/8217))
### [Redhat-3.16] PROJQUAY-14583: Fix(Buildtrigger)
- [3b89dba90](https://github.com/quay/quay/commit/3b89dba9072299ae48a0b4af122eb97f87fed056): generate RSA 4096 SSH deploy keys ([#8193](https://github.com/quay/quay/issues/8193))
### [Redhat-3.16] PROJQUAY-14589: Fix(Web)
- [5cb2da561](https://github.com/quay/quay/commit/5cb2da561bff5ad1c0e0b1a5b372e29d2e51c486): bump react-query to 4.42 to fix stuck messages spinner ([#8199](https://github.com/quay/quay/issues/8199))
### [Redhat-3.16] PROJQUAY-14784: Fix(Build)
- [72687dae6](https://github.com/quay/quay/commit/72687dae6551a9e5256195163c52a419b0e46df6): ship tools/ in the image ([#8299](https://github.com/quay/quay/issues/8299))

<a name="v3.16.7"></a>
## [v3.16.7] - 2026-11-06
### Fix
- [485c3f415](https://github.com/quay/quay/commit/485c3f4151137587fefd991787a95b6b678f7093): add pushgateway submodule for redhat-3.16 ([#7450](https://github.com/quay/quay/issues/7450))
### NO-ISSUE: Fix(Keyserver)
- [04103a16a](https://github.com/quay/quay/commit/04103a16a03471fdb8fac5949505d8a85d7204b3): add validation to service key lifecycle operations
### PROJQUAY-12879: Fix(Cve)
- [540222f4e](https://github.com/quay/quay/commit/540222f4e1423e38f9df3afd6ea05a62236380e7): bump lxml to 6.1.3 for CVE-2026-49825 ([#7246](https://github.com/quay/quay/issues/7246))
### PROJQUAY-12963: Fix(Cve)
- [6e82a3430](https://github.com/quay/quay/commit/6e82a3430c03abc13afff5c79a36592311a9e641): CVE-2026-84292 - bump fast-uri ([#7124](https://github.com/quay/quay/issues/7124))
### [Redhat-3.16] NO-ISSUE: Chore(Ci)
- [a92dde144](https://github.com/quay/quay/commit/a92dde144069a0ac5aafb64585db3631188d508f): make e2e test coverage check non-blocking ([#7275](https://github.com/quay/quay/issues/7275))
### [Redhat-3.16] NO-ISSUE: Chore(Web)
- [fa9a65f59](https://github.com/quay/quay/commit/fa9a65f5931781a0543c2bdc5b8eaf8c035c2016): remove Cypress and all associated infrastructure ([#7369](https://github.com/quay/quay/issues/7369))
### [Redhat-3.16] NO-ISSUE: Ci(Sentinel)
- [1c160d5d9](https://github.com/quay/quay/commit/1c160d5d9314d0c3a63e15a4022c9a9643b0ebe4): skip web suites for workflow-only changes ([#7271](https://github.com/quay/quay/issues/7271))
### [Redhat-3.16] NO-ISSUE: Docs(Changelog)
- [a1d89d4ac](https://github.com/quay/quay/commit/a1d89d4ac5cf85193bc1db04830b12214c55aba0): add v3.16.7 release notes ([#7935](https://github.com/quay/quay/issues/7935))
### [Redhat-3.16] NO-ISSUE: Feat(CI)
- [f4d2de119](https://github.com/quay/quay/commit/f4d2de119364282691fe46e42bc975e3e6fe5079): Playwright update seed and verify tests. ([#7775](https://github.com/quay/quay/issues/7775))
### [Redhat-3.16] NO-ISSUE: Feat(Playwright)
- [bf4e6a210](https://github.com/quay/quay/commit/bf4e6a2101fddd660425da04aa5d65837ef966b7): attach server spans to failed tests and trace API requests ([#7357](https://github.com/quay/quay/issues/7357))
### [Redhat-3.16] NO-ISSUE: Fix
- [ea5e2cc9f](https://github.com/quay/quay/commit/ea5e2cc9f1062b2f45d356bc4df2ef819f01aeff): fix DOM XSS in OAuth local callback JSON response ([#7540](https://github.com/quay/quay/issues/7540))
### [Redhat-3.16] NO-ISSUE: Fix(CI)
- [f7b988165](https://github.com/quay/quay/commit/f7b988165f41df26766506b40e93cc1d2da5a419): seed confirmed robot team membership for upgrade tests ([#7776](https://github.com/quay/quay/issues/7776))
### [Redhat-3.16] NO-ISSUE: Fix(Ci)
- [673f248e0](https://github.com/quay/quay/commit/673f248e08320fbedbe34578305a95a7187d24f3): skip the web suite for repo-metadata-only changes ([#7412](https://github.com/quay/quay/issues/7412))
- [4f334d58d](https://github.com/quay/quay/commit/4f334d58d4205e452a7407e8d3fff97de2b8b697): skip the web suite for CI-irrelevant workflow edit. ([#7329](https://github.com/quay/quay/issues/7329))
### [Redhat-3.16] NO-ISSUE: Fix(Cve)
- [dae4581af](https://github.com/quay/quay/commit/dae4581afe27d5b64032653ea65ceebd9aff4a4e): bump compression to 1.8.2 ([#7317](https://github.com/quay/quay/issues/7317))
### [Redhat-3.16] NO-ISSUE: Fix(Playwright)
- [8bc266ebe](https://github.com/quay/quay/commit/8bc266ebe954c84ca6ec639fd650e3f384e10b07): disable path validation in orasAttach ([#7782](https://github.com/quay/quay/issues/7782))
- [c398e611c](https://github.com/quay/quay/commit/c398e611cfff44453445a5ee5e18dec8d34ece51): use exact repo locators in readonly-repos spec ([#7704](https://github.com/quay/quay/issues/7704))
- [4e6172ec4](https://github.com/quay/quay/commit/4e6172ec4986992916254c6e3f8b083c385f3259): raise expanded-view beforeAll timeout and log retry errors ([#7387](https://github.com/quay/quay/issues/7387))
- [fcf363b80](https://github.com/quay/quay/commit/fcf363b805fed42f4aceb3d4e975b8509d922a1c): pin CI image Chromium to lockfile version ([#7367](https://github.com/quay/quay/issues/7367))
- [92a716cfa](https://github.com/quay/quay/commit/92a716cfa7a77249eeb34d8e7e2da5c7fee690af): filter by name in superuser user-management assertions ([#7318](https://github.com/quay/quay/issues/7318))
- [66fd6698c](https://github.com/quay/quay/commit/66fd6698ca0197204139d161510d2133dd7890cd): credential the api fixture so the fresh-login retry is armed ([#7309](https://github.com/quay/quay/issues/7309))
- [315259ca0](https://github.com/quay/quay/commit/315259ca0e892987049fcb06caa8b681c30cc14e): clear leaked theme preference in the auto-theme test ([#7263](https://github.com/quay/quay/issues/7263))
- [516ab03ae](https://github.com/quay/quay/commit/516ab03aee4a3819199412a9e61ea9105a10a12c): wrap superuser API helpers i… ([#7256](https://github.com/quay/quay/issues/7256))
- [5d8dc81a9](https://github.com/quay/quay/commit/5d8dc81a993257af8538c92ca414fc80e309c81d): give each readonly-superuser describe its own org name ([#7255](https://github.com/quay/quay/issues/7255))
### [Redhat-3.16] NO-ISSUE: Fix(Ssrf)
- [3bcf1b706](https://github.com/quay/quay/commit/3bcf1b706902b5c4fea8f4f1df85210cec0fc053): proxy-aware validation for mirror and proxy cache ([#7453](https://github.com/quay/quay/issues/7453))
### [Redhat-3.16] NO-ISSUE: Fix(Web)
- [459b0027d](https://github.com/quay/quay/commit/459b0027d7b2067dc85305b729b6686868dc2c15): resolve Playwright TEST_USERS per auth mode ([#7884](https://github.com/quay/quay/issues/7884))
### [Redhat-3.16] NO-ISSUE: Fix(Web-Ui)
- [7b6dbac2a](https://github.com/quay/quay/commit/7b6dbac2a5877435d46899e26820cb2133b346b4): update valueRef synchronously in onChange to prevent stale-ref on blur ([#7904](https://github.com/quay/quay/issues/7904))
### [Redhat-3.16] NO-ISSUE: Optimize
- [5c51d192a](https://github.com/quay/quay/commit/5c51d192a2016e221058a3c6ffee79c2f8f550bc): Read all repo permissions in bulk rather than one at a time ([#7348](https://github.com/quay/quay/issues/7348))
### [Redhat-3.16] NO-ISSUE: Permissions
- [cd8ea4034](https://github.com/quay/quay/commit/cd8ea4034bb39edb4f49dfe42c09a7e0e61eacc2): Optimize loading of permissions on UI login ([#6230](https://github.com/quay/quay/issues/6230))
### [Redhat-3.16] NO-ISSUE: Test(Playwright)
- [26966be70](https://github.com/quay/quay/commit/26966be70f5169d26f4faac6273207f7701d7358): backport branding tests and prerequisites ([#7992](https://github.com/quay/quay/issues/7992))
- [460aac708](https://github.com/quay/quay/commit/460aac708326216a6f3af14e9b4feddb49b5dd6b): use exact superuser repository locator ([#7856](https://github.com/quay/quay/issues/7856))
- [28b0f1597](https://github.com/quay/quay/commit/28b0f1597c95f2f23972c244f867634ff54d6257): drop e2e tests for features absent from 3.16 ([#7683](https://github.com/quay/quay/issues/7683))
- [7f9e73909](https://github.com/quay/quay/commit/7f9e7390959ba0be2ac863494a8bad5e57ba8d93): tag webhook-receiving specs [@webhook](https://github.com/webhook) ([#7606](https://github.com/quay/quay/issues/7606))
- [ff9162c0c](https://github.com/quay/quay/commit/ff9162c0c6283854ec64cc5875167ff59785e793): retry all mail requests ([#7360](https://github.com/quay/quay/issues/7360)) ([#7362](https://github.com/quay/quay/issues/7362))
### [Redhat-3.16] PROJQUAY-10656, PROJQUAY-10788: Fix
- [8a2a75dc2](https://github.com/quay/quay/commit/8a2a75dc20f9f98d9072616aa12f4a346e8b0c28): preserve site-packages in PYTHONPATH for migrations and supervisord ([#7669](https://github.com/quay/quay/issues/7669))
### [Redhat-3.16] PROJQUAY-11177: Fix(Quota)
- [5ac958ec7](https://github.com/quay/quay/commit/5ac958ec7ed605e9636d6db7ba651daa05130373): route superuser org quota writes to superuser API ([#7462](https://github.com/quay/quay/issues/7462))
### [Redhat-3.16] PROJQUAY-11694: Oci
- [74fc20413](https://github.com/quay/quay/commit/74fc2041341d2ab292585a24aea99681687c4a51): Fix lazy manifest loader for OCI images to properly accept mixed indexes ([#6129](https://github.com/quay/quay/issues/6129))
### [Redhat-3.16] PROJQUAY-12223: Fix(Referrers)
- [1247a6b61](https://github.com/quay/quay/commit/1247a6b613fe89ce9460f50c2f12fe41e41b166e): invalidate cache on manifest push with subject ([#7276](https://github.com/quay/quay/issues/7276))
### [Redhat-3.16] PROJQUAY-13273: Fix(Playwright)
- [233f692a2](https://github.com/quay/quay/commit/233f692a27dff29191ce90ae120f590d77de9c2a): route superuser build GET through fresh-login retry ([#7248](https://github.com/quay/quay/issues/7248))
### [Redhat-3.16] PROJQUAY-13319: Fix(Superuser)
- [5b3f84df9](https://github.com/quay/quay/commit/5b3f84df9def75a897f226511020de182f2475b1): fix BuildTrigger.to_dict() AttributeError and BuildLogs loading race ([#7239](https://github.com/quay/quay/issues/7239))
### [Redhat-3.16] PROJQUAY-13322: Fix(Build-Logs)
- [e130b3242](https://github.com/quay/quay/commit/e130b32420a8f62e6b648810857c4cb6330189be): handle archived logs in superuser build logs page ([#7240](https://github.com/quay/quay/issues/7240))
### [Redhat-3.16] PROJQUAY-13335: Test(V2)
- [32b119f21](https://github.com/quay/quay/commit/32b119f21a8745110650106b2a1e7f4dbf5013c4): add quota enforcement integration tests for V2 registry push operations ([#7281](https://github.com/quay/quay/issues/7281))
### [Redhat-3.16] PROJQUAY-13337: Fix(Quota)
- [d1320c868](https://github.com/quay/quay/commit/d1320c868091081d51f00abae9b0daa7345da05b): cancel rejected blob uploads ([#7288](https://github.com/quay/quay/issues/7288))
### [Redhat-3.16] PROJQUAY-13350: Fix(Cve)
- [f47fdd961](https://github.com/quay/quay/commit/f47fdd961f87a918424c1d078c5495c1ee9d6a9f): bump source-map-js ([#7813](https://github.com/quay/quay/issues/7813))
### [Redhat-3.16] PROJQUAY-13419: Fix(Quota)
- [6dcb77bc7](https://github.com/quay/quay/commit/6dcb77bc7c5c866856c3c5010fe8fe0aaf376720): allow superusers to manage quota limits ([#7457](https://github.com/quay/quay/issues/7457))
### [Redhat-3.16] PROJQUAY-13436: Fix(Deps)
- [738d05e27](https://github.com/quay/quay/commit/738d05e27c214d2767a638237d3fb0024dd84a4f): bump pypdf, urllib3 and other CVE pins ([#7613](https://github.com/quay/quay/issues/7613))
### [Redhat-3.16] PROJQUAY-13453: Fix(Cve)
- [71b8b4f4e](https://github.com/quay/quay/commit/71b8b4f4eae4e23fc5b540c7f5171e2f6de66b42): CVE-2026-101918 - PyJWT ([#7598](https://github.com/quay/quay/issues/7598))
### [Redhat-3.16] PROJQUAY-13536: Fix(Deps)
- [f9d72d083](https://github.com/quay/quay/commit/f9d72d08358e80dd85006c12f91b6fbc299842ae): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7628](https://github.com/quay/quay/issues/7628))
### [Redhat-3.16] PROJQUAY-13568: Fix(Deps)
- [ba58ed470](https://github.com/quay/quay/commit/ba58ed470456ff7ab96b523140551b958c9c2cfc): bump click to 8.3.3 ([#7654](https://github.com/quay/quay/issues/7654))
### [Redhat-3.16] PROJQUAY-13741: Fix(Cve): CVE-2026-110642
- [8042a7acd](https://github.com/quay/quay/commit/8042a7acd73a570b8e6c056e9513676341dbe263): Bump xhtml2pdf to 0.2.19 ([#7950](https://github.com/quay/quay/issues/7950))
### [Redhat-3.16] PROJQUAY-13830: Fix(Cve)
- [36d932114](https://github.com/quay/quay/commit/36d932114e302f49ce4510c26c0a8435411d5480): CVE-2026-112390 - bump pillow ([#7894](https://github.com/quay/quay/issues/7894))
### [Redhat-3.16] PROJQUAY-13931: Fix(Ci)
- [818ca4754](https://github.com/quay/quay/commit/818ca4754c3d972c2bcbd1adea45e730a9a294ca): route e2e traffic through proxy env vars ([#7769](https://github.com/quay/quay/issues/7769))
### [Redhat-3.16] PROJQUAY-14044: Fix(Build-Logs)
- [ad338c92e](https://github.com/quay/quay/commit/ad338c92e2f90d73000d0068f6a2a33027311f2b): serve archived build logs that GCS already decoded ([#7851](https://github.com/quay/quay/issues/7851))
### [Redhat-3.16] PROJQUAY-14083: Fix(Labels)
- [fb93651f0](https://github.com/quay/quay/commit/fb93651f0b53873115c5385f33309fae954fa0f1): fix label-editor commit race and pin multiarch playwright fixture ([#7880](https://github.com/quay/quay/issues/7880))
### [Redhat-3.16] PROJQUAY-14101: Fix(Deps)
- [1ecd8d367](https://github.com/quay/quay/commit/1ecd8d3675d637eea2990358bdb5a00bbcb11d50): bump oauthlib to v4.0.0 ([#7922](https://github.com/quay/quay/issues/7922))
### [Redhat-3.16] PROJQUAY-8272: Fix(Oci)
- [aaf3270ee](https://github.com/quay/quay/commit/aaf3270ee9c51e4700faa3be58adc02f033e6d13): skip label validation for nested manifest indexes ([#7310](https://github.com/quay/quay/issues/7310))
### [Redhat-3.16] PROJQUAY-9314: Chore(Deps)
- [28df034c1](https://github.com/quay/quay/commit/28df034c19ba2af588c0d8128a9b3322b23e6822): upgrade redis version, remove redis-py-cluster ([#7272](https://github.com/quay/quay/issues/7272))
### [Redhat-3.16] QUAYIO-2183: Fix(Logging)
- [145050cfe](https://github.com/quay/quay/commit/145050cfec75d58bc2f36c0cb1b5b447b6e8eaca): downgrade client-caused bearer token errors from ERROR to WARNING ([#7336](https://github.com/quay/quay/issues/7336))
### Pull Requests
- Merge pull request [#46](https://github.com/quay/quay/issues/46) from Marcusk19/rosella-redhat-3.16
- Merge pull request [#28](https://github.com/quay/quay/issues/28) from bcaton85/redhat-3.16-CVE-2026-110697


<a name="v3.16.6"></a>
## [v3.16.6] - 2026-09-16
### PROJQUAY-12125: Chore(Deps)
- [747a41168](https://github.com/quay/quay/commit/747a411681ac1510addcba1334b956856849327a): override brace-expansion to address CVE-2026-13149 ([#6652](https://github.com/quay/quay/issues/6652))
### PROJQUAY-12212: Chore(Deps): Chore(Deps)
- [4994f02e3](https://github.com/quay/quay/commit/4994f02e3ed46b1b7afa9da71b7d9fc82fc3f64d): override js-yaml to address CVE-2026-59869 ([#6675](https://github.com/quay/quay/issues/6675))
### PROJQUAY-12357: Fix(Mirroring)
- [c33b81014](https://github.com/quay/quay/commit/c33b81014c820c2efa0413b6953b4e4067cf901e): prevent SSRF in repository sources ([#6723](https://github.com/quay/quay/issues/6723))
### PROJQUAY-12753: Fix(Deps)
- [c77e5576e](https://github.com/quay/quay/commit/c77e5576ead267b186d14eeb3cbb3b181036ca04): update fast-uri to >=3.1.4 for CVE-2026-16221 ([#7013](https://github.com/quay/quay/issues/7013))
### [Redhat-3.16] NO-ISSUE: Chore
- [537db63f5](https://github.com/quay/quay/commit/537db63f5013989207dd75cfebb48aa3ac7ffd53): v3.16.6 changelog bump ([#7008](https://github.com/quay/quay/issues/7008))
### [Redhat-3.16] NO-ISSUE: Chore(Ci)
- [1812ad023](https://github.com/quay/quay/commit/1812ad02337ed656c6d466345c34d08253c97380): backport workflow consolidation ([#6915](https://github.com/quay/quay/issues/6915))
### [Redhat-3.16] NO-ISSUE: Fix(Ci)
- [9fe66fadc](https://github.com/quay/quay/commit/9fe66fadcff704a3b6a4f8def806e41dc722f653): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6784](https://github.com/quay/quay/issues/6784))
### [Redhat-3.16] NO-ISSUE: Fix(Cve)
- [5fe64f4b8](https://github.com/quay/quay/commit/5fe64f4b895f5acbe9ea43f3ab7b111ee510be04): CVE-2026-73089 - bump browserslist ([#6965](https://github.com/quay/quay/issues/6965))
### [Redhat-3.16] PROJQUAY-11682: Fix(Autoprune)
- [1ce47b846](https://github.com/quay/quay/commit/1ce47b846a7a6e844575d0451843caa900d31f90): re-land Cosign tag exclusion with race-safe cascade ([#7012](https://github.com/quay/quay/issues/7012))
### [Redhat-3.16] PROJQUAY-12275: Chore(Deps)
- [e0c5f59a1](https://github.com/quay/quay/commit/e0c5f59a106ca9d6d569031f3eea82b8419636d3): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59885 ([#6593](https://github.com/quay/quay/issues/6593))
### [Redhat-3.16] PROJQUAY-12331: Chore(Deps)
- [321f35fc8](https://github.com/quay/quay/commit/321f35fc8ad644c16b91ff3809f70c5e8ee44703): Bump pillow to 12.3.0 ([#6621](https://github.com/quay/quay/issues/6621))
### [Redhat-3.16] PROJQUAY-12410: Fix(Ui)
- [2d00c64c1](https://github.com/quay/quay/commit/2d00c64c12158c5a80f43abce3d4ba8af6dd7a0b): match domainRoute keywords as path segments ([#6666](https://github.com/quay/quay/issues/6666))
### [Redhat-3.16] PROJQUAY-12473: Fix(Cve)
- [45a2af16d](https://github.com/quay/quay/commit/45a2af16d65e04df8d43e30e4a85e1e0d8c0513b): CVE-2026-69152 - brace-expansion ([#6827](https://github.com/quay/quay/issues/6827))
### [Redhat-3.16] PROJQUAY-12479: Fix(Cve)
- [2b5ac8dc9](https://github.com/quay/quay/commit/2b5ac8dc9717df2e5afda1f18b8de2a336bfcc31): CVE-2026-44705 - tmp ([#6846](https://github.com/quay/quay/issues/6846))
### [Redhat-3.16] PROJQUAY-12513: Deps
- [71839040d](https://github.com/quay/quay/commit/71839040d55056aa75654b5d796879e85524325b): Bump soupsieve to 2.8.4 ([#6879](https://github.com/quay/quay/issues/6879))
### [Redhat-3.16] PROJQUAY-12553: Fix(Api)
- [42150a208](https://github.com/quay/quay/commit/42150a20891b220e434e2692aa2dd5244918572f): hide robot account tokens from global readonly superusers ([#6760](https://github.com/quay/quay/issues/6760))
### [Redhat-3.16] PROJQUAY-12558: Ci(Web)
- [d28d44754](https://github.com/quay/quay/commit/d28d447542fe33f82ae9871e5710288eb1b84bb1): migrate web CI from Cypress to Playwright ([#6782](https://github.com/quay/quay/issues/6782))
### [Redhat-3.16] PROJQUAY-12591: Fix(Cve)
- [f63ddcd00](https://github.com/quay/quay/commit/f63ddcd001b4cb2312a38cc635dcba83f27ef14f): CVE-2026-56852 - x/text bump ([#6848](https://github.com/quay/quay/issues/6848))
### [Redhat-3.16] PROJQUAY-12634: Fix
- [defb45184](https://github.com/quay/quay/commit/defb4518465db2c17dcaa474a85448b1b99b7b4e): Set secscan endpoint to explicitly communicate via HTTP/1.1 ([#6806](https://github.com/quay/quay/issues/6806))
### [Redhat-3.16] PROJQUAY-12737: Fix(Cve)
- [5d52f8772](https://github.com/quay/quay/commit/5d52f8772927bf6cf597ec3570d427db70feb807): CVE-2026-67320 - bump axios to 1.19.0 ([#6922](https://github.com/quay/quay/issues/6922))
### [Redhat-3.16] PROJQUAY-12801: Fix
- [78611cb3f](https://github.com/quay/quay/commit/78611cb3f59d074d82538dfa243484e1a5f2ae48): Clean up orphaned multipart uploads as part of blob cleanup ([#6976](https://github.com/quay/quay/issues/6976))
### [Redhat-3.16] PROJQUAY-12851: Fix(Cve)
- [f2ada1143](https://github.com/quay/quay/commit/f2ada1143d957d59856e1fb4f425980c683c344b): CVE-2026-54770 - bump WebOb ([#7091](https://github.com/quay/quay/issues/7091))
### [Redhat-3.16] PROJQUAY-12884: Chore(Playwright)
- [5f79f4652](https://github.com/quay/quay/commit/5f79f4652479596a9c08147e3fd21504aa452b43): add registry clis and shared browsers to the e2e runner image ([#7028](https://github.com/quay/quay/issues/7028))
### [Redhat-3.16] PROJQUAY-12890: Fix(Cve): CVE-2026-59879
- [16789e3b2](https://github.com/quay/quay/commit/16789e3b277df6d00bb4e89c6347b0dd6781bb8f): Bump immutable to 5.1.9 ([#7114](https://github.com/quay/quay/issues/7114))
### [Redhat-3.16] PROJQUAY-12921: Fix(Cve)
- [8d25f2420](https://github.com/quay/quay/commit/8d25f24209eaf0ab1df9108565d876cd029b0392): CVE-2026-84375 bump  js-yaml to 3.15.2/4.3.2 ([#7067](https://github.com/quay/quay/issues/7067))
### [Redhat-3.16] PROJQUAY-12995: Fix(Cve): CVE-2026-82417
- [719342efa](https://github.com/quay/quay/commit/719342efaa97023f177960a868f67e6816d0bf8a): Bump qs to 6.16.0 ([#7179](https://github.com/quay/quay/issues/7179))
### [Redhat-3.16] PROJQUAY-13135: Cherrypick
- [a31cef364](https://github.com/quay/quay/commit/a31cef364c5cc3f03afec38f37e3853a75e63527): Excessive DNS query bursts from Quay v3.18 causing local resolver saturation ([#7064](https://github.com/quay/quay/issues/7064))
### [Redhat-3.16] PROJQUAY-9998: Feat(Secscan)
- [d393d8a1d](https://github.com/quay/quay/commit/d393d8a1d61373c947c7929eed8d4afbd550d2de): add retry limiting via metadata_json ([#6660](https://github.com/quay/quay/issues/6660))

<a name="v3.16.5"></a>
## [v3.16.5] - 2026-07-08
### PROJQUAY-11662: Fix(Cve)
- [7c8a9ea4e](https://github.com/quay/quay/commit/7c8a9ea4e9332e03fb9aa7cc8518b8450ef97c2e): CVE-2026-6322 - FastUri ([#6180](https://github.com/quay/quay/issues/6180))
### PROJQUAY-11677: Fix(Cve)
- [b2b7ed188](https://github.com/quay/quay/commit/b2b7ed188379087d6bbbe0e81b4cbff37278fdff): CVE-2026-48526 - PyJWT [redhat-3.16] ([#6116](https://github.com/quay/quay/issues/6116))
### PROJQUAY-11709: Deps
- [d41290c89](https://github.com/quay/quay/commit/d41290c8933eb7d8cab2b7cb9757700c03d8c6f5): Bump golang.org/x/net to version 0.55.0 ([#6256](https://github.com/quay/quay/issues/6256))
### PROJQUAY-11733: Fix(Cve)
- [bebdb706a](https://github.com/quay/quay/commit/bebdb706a6848cf4dc228c7a6d5a133b56d4a39c): CVE-2026-9277 - shell-quote ([#6182](https://github.com/quay/quay/issues/6182))
### PROJQUAY-12081: Fix(Cve)
- [e424e6830](https://github.com/quay/quay/commit/e424e6830d437da5ada1c01e8a1a1c3dbbfe5f40): CVE-2026-13676 - FastUri ([#6359](https://github.com/quay/quay/issues/6359))
### PROJQUAY-12119: Fix(Cve)
- [f05655a3f](https://github.com/quay/quay/commit/f05655a3f30d9306d7ae3e2edb6977eabc5bff6b): CVE-2026-45822 - decode-uri-component ([#6364](https://github.com/quay/quay/issues/6364))
### [Redhat-3.16] NO-ISSUE: Chore(Config-Tool)
- [15fb314ef](https://github.com/quay/quay/commit/15fb314ef9120217f08602d2a9202f2d1b08eff9): update Go base image to 1… ([#6248](https://github.com/quay/quay/issues/6248))
### [Redhat-3.16] NO-ISSUE: Ci
- [266a7dd64](https://github.com/quay/quay/commit/266a7dd64ae634ada9128075b9648c93e401311b): move vpc sg rule cleanup to dedicated workflow job ([#6207](https://github.com/quay/quay/issues/6207))
### [Redhat-3.16] NO-ISSUE: Fix
- [8e60c5c6a](https://github.com/quay/quay/commit/8e60c5c6a0c69e9bc5603529ed556d466a86072b): prevent deadlock in test_has_garbage under parallel execution (PROJQUAY-11089) ([#6222](https://github.com/quay/quay/issues/6222))
### [Redhat-3.16] NO-ISSUE: Fix(Ci)
- [3ff03f0c8](https://github.com/quay/quay/commit/3ff03f0c894bb0e823acb4c3e6363662ccb6c231): use larger runner for build-and-publish multi-arch job ([#6059](https://github.com/quay/quay/issues/6059))
### [Redhat-3.16] PROJQUAY-10893: Fix(Proxy)
- [86eecd51c](https://github.com/quay/quay/commit/86eecd51cc00967a19ca59f52f3c5f9bdae7d70e): prevent SSRF in proxy cache upstream registry configuration ([#6414](https://github.com/quay/quay/issues/6414))
### [Redhat-3.16] PROJQUAY-11492: Chore(Web)
- [3d0cd657b](https://github.com/quay/quay/commit/3d0cd657b4ae31c147fcb2ed09262335173b79af): bump axios to 1.15.2 ([#6022](https://github.com/quay/quay/issues/6022))
### [Redhat-3.16] PROJQUAY-11597: Fix(Cve)
- [3aba7fa1a](https://github.com/quay/quay/commit/3aba7fa1a94353769ac88f3337938f96dd65b3b2): CVE-2026-44432 - urllib3 ([#6131](https://github.com/quay/quay/issues/6131))
### [Redhat-3.16] PROJQUAY-11655: Fix(Templates)
- [0ad6665b3](https://github.com/quay/quay/commit/0ad6665b3bf9ecb8678548e6368187328a38fb67): remove hardcoded external CDN references ([#6092](https://github.com/quay/quay/issues/6092))
### [Redhat-3.16] PROJQUAY-11712: Chore(Deps)
- [3846e3132](https://github.com/quay/quay/commit/3846e313282727b9f32285cedb3f67a7779b4ae6): update go version to 1.25.0 ([#6306](https://github.com/quay/quay/issues/6306))
### [Redhat-3.16] PROJQUAY-11717: Fix(Cve)
- [5b56740d0](https://github.com/quay/quay/commit/5b56740d0230669bdd13c7d11c2e7168cb3c6926): CVE-2026-10143 - kafka-python bump ([#6194](https://github.com/quay/quay/issues/6194))
### [Redhat-3.16] PROJQUAY-11779: Chore(Web)
- [6c1bb9ad8](https://github.com/quay/quay/commit/6c1bb9ad89bd3571e981e9644977fc6a69a28c5f): bump axios to 1.16.1 ([#6174](https://github.com/quay/quay/issues/6174))
### [Redhat-3.16] PROJQUAY-11874: Fix(Cve)
- [3e5042d56](https://github.com/quay/quay/commit/3e5042d5684554e7b6ef4de9f6eb5d3af417420e): CVE-2026-12143 - form-data ([#6276](https://github.com/quay/quay/issues/6276))
### [Redhat-3.16] PROJQUAY-11964: Deps
- [41188726f](https://github.com/quay/quay/commit/41188726fc7b3712b724344d13367949695efee3): bump sanitize-html to 2.17.5 ([#6363](https://github.com/quay/quay/issues/6363))
### [Redhat-3.16] PROJQUAY-9369: Fix
- [7d1706312](https://github.com/quay/quay/commit/7d1706312f660cf3ba44d1cce92628dc670934ba): Trigger Clair rescan after proxy cache completes blob downloads ([#5018](https://github.com/quay/quay/issues/5018))

<a name="v3.16.4"></a>
## [v3.16.4] - 2026-05-19
### Fix
- [dcba31f6e](https://github.com/quay/quay/commit/dcba31f6ef64cae2188abc924639258b1d3c22d4): add react-redux to package.json to fix hermetic Konflux build ([#5936](https://github.com/quay/quay/issues/5936))
### NO-ISSUE: Chore(Deps)
- [358ec0277](https://github.com/quay/quay/commit/358ec027702b3d3a6bfae78f9027723b07f6c28e): Regenerate requirements-build.txt for redhat-3.16 ([#5778](https://github.com/quay/quay/issues/5778))
### PROJQUAY-11018: Deps
- [afe09e869](https://github.com/quay/quay/commit/afe09e86905b604db4c94005f6b637d9ecec65dd): Bump pgx to v5 [quay-3.16] ([#5701](https://github.com/quay/quay/issues/5701))
### PROJQUAY-11233: Deps
- [9616ac6a0](https://github.com/quay/quay/commit/9616ac6a05c835aac1fd713c8ce218131a6a45bd): Bump go-jose to v4.1.4 [redhat-3.16] ([#5873](https://github.com/quay/quay/issues/5873))
### Revert "[Redhat-3.16] PROJQUAY-10845: Secscan
- [20097e5e8](https://github.com/quay/quay/commit/20097e5e894639079e6abbe93318a81dbeef8fc0): Skip sending artifact images for scanning" ([#6018](https://github.com/quay/quay/issues/6018))
### [Redhat-3.16] NO-ISSUE: Test(Web)
- [4547f42e7](https://github.com/quay/quay/commit/4547f42e740c93e8e5810d85b670a7ed4599daed): backport Playwright tests from master ([#5880](https://github.com/quay/quay/issues/5880))
### [Redhat-3.16] PROJQUAY-10845: Secscan
- [4f692e372](https://github.com/quay/quay/commit/4f692e3723eacad0265d29d97d239916f4843f88): Skip sending artifact images for scanning ([#5327](https://github.com/quay/quay/issues/5327))
### [Redhat-3.16] PROJQUAY-10884: Feat(Web)
- [250d77f50](https://github.com/quay/quay/commit/250d77f503d324243de12b6d0113d3683d0169fe): backport PatternFly v5 to v6 migration to redhat-3.16 ([#5581](https://github.com/quay/quay/issues/5581))
### [Redhat-3.16] PROJQUAY-10928
- [1d05adfb3](https://github.com/quay/quay/commit/1d05adfb315536dbe09c4f97584e0344f98c4774): fix CVE-2026-29074 ([#5756](https://github.com/quay/quay/issues/5756))
### [Redhat-3.16] PROJQUAY-10989: Deps
- [fb7debebc](https://github.com/quay/quay/commit/fb7debebc2f692be3d27093e4389441333fb2c06): updated pyOpenSSL to 26.0.0 ([#5709](https://github.com/quay/quay/issues/5709))
### [Redhat-3.16] PROJQUAY-11086: Deps
- [732330aa9](https://github.com/quay/quay/commit/732330aa9e51e0752167ef57b8d10f8959aafde3): updated immutable version to 5.1.5 ([#5639](https://github.com/quay/quay/issues/5639))
### [Redhat-3.16] PROJQUAY-11190: Fix(Data)
- [65acbb0d2](https://github.com/quay/quay/commit/65acbb0d2308deb07e0cd7016991fbe32739a6b8): prevent RCE via unsafe pickle deserialization ([#5999](https://github.com/quay/quay/issues/5999))
### [Redhat-3.16] PROJQUAY-11285: Chore(Web)
- [b3820193f](https://github.com/quay/quay/commit/b3820193fe8ea5e33daa40c29eab0f8faa2c1ad3): bump axios to 1.15.0 ([#5949](https://github.com/quay/quay/issues/5949))
### [Redhat-3.16] PROJQUAY-11324: Fix(Actionlog)
- [f710a6e2f](https://github.com/quay/quay/commit/f710a6e2f082c21a6396e5b76ea3faba39835761): LogRotateWorker fails to archive logs due to a `TypeError` in `distributedstorage.py` ([#5737](https://github.com/quay/quay/issues/5737))
### [Redhat-3.16] PROJQUAY-11334: Fix(Config-Tool)
- [f0cc068f7](https://github.com/quay/quay/commit/f0cc068f7cada69675d0435379bd27967030e9b8): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5773](https://github.com/quay/quay/issues/5773))
### [Redhat-3.16] PROJQUAY-11435: Fix(Auth)
- [649a9f0eb](https://github.com/quay/quay/commit/649a9f0eb38eecfaf29a72b08d833e7ac2259e32): accept RFC 9068 at+jwt tokens in is_jwt routing ([#5857](https://github.com/quay/quay/issues/5857))
### [Redhat-3.16] PROJQUAY-11473: Chore(Web)
- [0de3794d0](https://github.com/quay/quay/commit/0de3794d093965046cd04cb870763a44810af829): remove es5-ext transitive dependency ([#5899](https://github.com/quay/quay/issues/5899))
### [Redhat-3.16] PROJQUAY-11477: Fix(Security)
- [08d3f556c](https://github.com/quay/quay/commit/08d3f556c4d91097c06851af5639fb0bb49f540d): CVE-2026-33894 ([#5909](https://github.com/quay/quay/issues/5909))
### [Redhat-3.16] PROJQUAY-11512: Chore(Deps)
- [98b3640b0](https://github.com/quay/quay/commit/98b3640b01f69cfcdb59c12c5c687bde637fe028): Bump cryptography to version 46.0.7 ([#5985](https://github.com/quay/quay/issues/5985))
### [Redhat-3.16] PROJQUAY-11544: Chore(Deps)
- [5848deae4](https://github.com/quay/quay/commit/5848deae4343c66bbd9dab80e0e625cac4a34f35): bump pillow and follow-redirects ([#5971](https://github.com/quay/quay/issues/5971))
### [Redhat-3.16] PROJQUAY-11544: Fix(Auth)
- [bcec05c87](https://github.com/quay/quay/commit/bcec05c87690e23a85055706455771511f8d4a39): OIDCUsers.has_password_set returns False to bypass fresh-login check ([#5970](https://github.com/quay/quay/issues/5970))
### [Redhat-3.16] PROJQUAY-11579: Fix(Web)
- [39c8816de](https://github.com/quay/quay/commit/39c8816dece5c156bd90e841d5d48bf77746f821): use PatternFly background token instead of hardcoded dark color ([#6015](https://github.com/quay/quay/issues/6015))

<a name="v3.16.3"></a>
## [v3.16.3] - 2026-04-02
### Feat(Web)
- [ddfd962f7](https://github.com/quay/quay/commit/ddfd962f7363d158aaa7927fdbb734478f5c5390): add manifest track visualization for tags (PROJQUAY-9592) ([#5126](https://github.com/quay/quay/issues/5126))
### Fix(Storage)
- [b54d38118](https://github.com/quay/quay/commit/b54d38118fc4209f56b26535f852ccda49b657ed): downgrade OTEL log calls from ERROR to DEBUG (PROJQUAY-10384) ([#5120](https://github.com/quay/quay/issues/5120))
### NO-ISSUE: Ci(Lint)
- [f3e472607](https://github.com/quay/quay/commit/f3e472607c0102bee09ca7352072b3bf07d96a8c): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5143](https://github.com/quay/quay/issues/5143))
### NO-ISSUE: Deps
- [1a869ff76](https://github.com/quay/quay/commit/1a869ff763f7bc63345d202b5a3da3ec2348abee): Update requirements-build.txt ([#5229](https://github.com/quay/quay/issues/5229))
### PROJQUAY-10803: Fix
- [b541cd1af](https://github.com/quay/quay/commit/b541cd1afea9bf062671bedf81ab4d2b4e9accd3): add checks to export action logs callback URL ([#5668](https://github.com/quay/quay/issues/5668))
### PROJQUAY-10999: Chore
- [606eb7422](https://github.com/quay/quay/commit/606eb7422fdbaac5378a4b65c35f94b587e208f7): fix CVE-2026-30922 in pyasn1 ([#5524](https://github.com/quay/quay/issues/5524))
### [Redhat-3.16] Chore
- [2300fd177](https://github.com/quay/quay/commit/2300fd1774fc59fc3b1da6e107c32326444d234e): disable supervisord logfile writing ([#5086](https://github.com/quay/quay/issues/5086))
- [e0777140c](https://github.com/quay/quay/commit/e0777140c9ed8166b1ebe01f74cf854cd754fb57): work around tox-docker gateway IP detection failure ([#5066](https://github.com/quay/quay/issues/5066))
### [Redhat-3.16] Chore: PROJQUAY-10551
- [2b245e969](https://github.com/quay/quay/commit/2b245e96968e6c465755d096de20d26139c098ca): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5133](https://github.com/quay/quay/issues/5133))
### [Redhat-3.16] Deps
- [fd924a03a](https://github.com/quay/quay/commit/fd924a03a861268ef7086e960588976b9855a7c3): upgrade of PyJWT to 2.12.0 (PROJQUAY-10915) ([#5566](https://github.com/quay/quay/issues/5566))
- [81207a7ec](https://github.com/quay/quay/commit/81207a7ec7e54cde94ce436a2da5bcbfacf96c91): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11065) ([#5545](https://github.com/quay/quay/issues/5545))
- [495ce4137](https://github.com/quay/quay/commit/495ce4137811f8aeca1ca0401c538a32b1aebbfd): upgrade of cryptography from 44.0.1 to 46.0.5 (PROJQUAY-10533) ([#5098](https://github.com/quay/quay/issues/5098))
### [Redhat-3.16] Fix
- [39e234504](https://github.com/quay/quay/commit/39e234504d62933d7bd9787e73ac21965531bc75): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5041](https://github.com/quay/quay/issues/5041))
### [Redhat-3.16] Fix(Ci)
- [d63051832](https://github.com/quay/quay/commit/d63051832bc0cc9913fa0e2f5c7acf737f87a215): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5426](https://github.com/quay/quay/issues/5426))
### [Redhat-3.16] Fix(Storage)
- [b124da997](https://github.com/quay/quay/commit/b124da9974176450d29a66e89a9d043a0c49e701): fall back to pure-Python rsa for CloudFront signing (PROJQUAY-10609) ([#5122](https://github.com/quay/quay/issues/5122))
### [Redhat-3.16] Fix(Web)
- [b5bffa15b](https://github.com/quay/quay/commit/b5bffa15b5a9bdacfb09cde060030cd4cc4dcae9): show error notification on org creation failure (PROJQUAY-9948) ([#5055](https://github.com/quay/quay/issues/5055))
### [Redhat-3.16] NO-ISSUE: Chore(Ci)
- [845033800](https://github.com/quay/quay/commit/845033800a479bce132e7ca0537abbc22510ccf2): allow branch prefix for cherrypicks ([#5146](https://github.com/quay/quay/issues/5146))
### [Redhat-3.16] PROJQUAY-10419: Deps
- [c09962c01](https://github.com/quay/quay/commit/c09962c0181ea225d5795ca19db8f24c7388f9c8): Update lodash to version 4.17.23 ([#5165](https://github.com/quay/quay/issues/5165))
### [Redhat-3.16] PROJQUAY-10506: Deps
- [740d2f3dd](https://github.com/quay/quay/commit/740d2f3dd6949d02a224b5504305a95e65f2af38): upgrade of Authlib to 1.6.6  ([#5296](https://github.com/quay/quay/issues/5296))
### [Redhat-3.16] PROJQUAY-10544: Deps
- [c563a6717](https://github.com/quay/quay/commit/c563a671728dd19b19438b4e24bc53dff53f0921): updated axios version to 1.13.15 ([#5157](https://github.com/quay/quay/issues/5157))
### [Redhat-3.16] PROJQUAY-10625: Fix(Nginx)
- [757942949](https://github.com/quay/quay/commit/75794294928ea1e56dfa5e1a946802ef15899e16): catch all react rewrite ([#5172](https://github.com/quay/quay/issues/5172))
### [Redhat-3.16] PROJQUAY-10652: Deps
- [2761e7274](https://github.com/quay/quay/commit/2761e72746b9d5e688552019c351b607bee5cd05): upgrade of minimatch to 3.1.5 ([#5209](https://github.com/quay/quay/issues/5209))
### [Redhat-3.16] PROJQUAY-10683: Chore(Deps)
- [d2b42611e](https://github.com/quay/quay/commit/d2b42611ee7cfe8e9f60473bd8455272f4fdd9f8): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5263](https://github.com/quay/quay/issues/5263))
### [Redhat-3.16] PROJQUAY-10855: Deps
- [8d55ba1f4](https://github.com/quay/quay/commit/8d55ba1f43fb4b89711d0c5f8b930c1d29a7e9f9): upgrade of Authlib to 1.6.7 ([#5326](https://github.com/quay/quay/issues/5326))
### [Redhat-3.16] PROJQUAY-10946: Chore(Deps)
- [8f01798de](https://github.com/quay/quay/commit/8f01798defd1e2700421c38a3669bb642bbce958): bump authlib from 1.6.7 to 1.6.9 ([#5429](https://github.com/quay/quay/issues/5429))
### [Redhat-3.16] PROJQUAY-1920: Fix(Config-Tool)
- [9c3c5de42](https://github.com/quay/quay/commit/9c3c5de4286e91000a2217329bf4df4feab941b7): use dynamic redirect URL for OIDC validation ([#5138](https://github.com/quay/quay/issues/5138))
### [Redhat-3.16] PROJQUAY-7025: Fix(Api)
- [26cd36264](https://github.com/quay/quay/commit/26cd36264bf686f02b584782a508b8ec51491ff0): grant superusers full visibilty on foreign orgs and repos ([#5389](https://github.com/quay/quay/issues/5389))

<a name="v3.16.2"></a>
## [v3.16.2] - 2026-02-11
### Deps
- [df1558336](https://github.com/quay/quay/commit/df15583368b36ba7f1aec6edb2ee2c0fa040dc93): Updated the react-router version to 7.13.0 (PROJQUAY-10239) ([#4977](https://github.com/quay/quay/issues/4977))
- [eef15088b](https://github.com/quay/quay/commit/eef15088b4b7f0fbf4bc3488fa8c542a70b9201e): updated jws package to 4.0.1 (PROJQUAY-10111)  ([#4819](https://github.com/quay/quay/issues/4819))
### [Redhat-3.16] Chore(Ci)
- [ecece03a4](https://github.com/quay/quay/commit/ecece03a42055020be092de9cb9566bc4883843c): add initial OWNERS file ([#5007](https://github.com/quay/quay/issues/5007))
### [Redhat-3.16] Chore(Deps)
- [ac9403358](https://github.com/quay/quay/commit/ac94033580a7c91ebaeef0eccf8024243a078507): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10085) ([#4824](https://github.com/quay/quay/issues/4824))
### [Redhat-3.16] Chore(Web)
- [79de772d9](https://github.com/quay/quay/commit/79de772d90e89234ef893548416e3ad8611cd48c): don't render while config is loading ([#5024](https://github.com/quay/quay/issues/5024))
### [Redhat-3.16] Deps
- [a43c0aefb](https://github.com/quay/quay/commit/a43c0aefb5f1b58b8f7a4d2cd336e5f7a12d73bb): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10368) ([#4960](https://github.com/quay/quay/issues/4960))
- [b6294d66a](https://github.com/quay/quay/commit/b6294d66a899b9c64d8bd4f85fe95437bb4dc383): upgrade of qs to 6.14.1 (PROJQUAY-10285) ([#4908](https://github.com/quay/quay/issues/4908))
- [2ceb25c35](https://github.com/quay/quay/commit/2ceb25c35a462c0e85674d67febf8b132f94c074): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4886](https://github.com/quay/quay/issues/4886))
- [e65747f53](https://github.com/quay/quay/commit/e65747f53a706ca84c2e7a7d192c9e8ea7dfccbe): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4879](https://github.com/quay/quay/issues/4879))
### [Redhat-3.16] Fix
- [72238c7cd](https://github.com/quay/quay/commit/72238c7cddb551b37e92f0ea3f60ed5f1bab45cf): Fix potential health check connection poisoning (PROJQUAY-10526) ([#5033](https://github.com/quay/quay/issues/5033))
### [Redhat-3.16] Fix(Api)
- [a821de078](https://github.com/quay/quay/commit/a821de078192635059353dc8395b86a381170db1): use usermanager for superuser check in org creation (PROJQUAY-9696) ([#4989](https://github.com/quay/quay/issues/4989))
### [Redhat-3.16] Fix(Data)
- [0b02618e6](https://github.com/quay/quay/commit/0b02618e6066dadc1fba5f9e1ed0839a728b23d8): use LDAP result for restricted user check without whitelistt (PROJQUAY-9696) ([#5014](https://github.com/quay/quay/issues/5014)) ([#5031](https://github.com/quay/quay/issues/5031))
- [e78ee342d](https://github.com/quay/quay/commit/e78ee342d8318f09640513bc7f8251adcb814d58): apply org_filter in get_org_wide_permissions() (PROJQUAY-0000) ([#4995](https://github.com/quay/quay/issues/4995))
- [92b7e271c](https://github.com/quay/quay/commit/92b7e271c476b03c61326ffde538ae4b0c64810f): set expiry on manifest list tags for existing manifests (PROJQUAY-7245) ([#4910](https://github.com/quay/quay/issues/4910))
### [Redhat-3.16] Fix(Endpoints)
- [64b0c7b7d](https://github.com/quay/quay/commit/64b0c7b7d98055b06fd4b780a9d8fbdf6ba643bc): route /health endpoint to server (PROJQUAY-10155) ([#4868](https://github.com/quay/quay/issues/4868))
### [Redhat-3.16] Fix(Nginx)
- [4316a9953](https://github.com/quay/quay/commit/4316a995333516742a8626de5d9c5d29055e95b7): Add /logarchive endpoint to nginx config (PROJQUAY-6932) ([#4947](https://github.com/quay/quay/issues/4947))
### [Redhat-3.16] Fix(Web)
- [d99eb65c7](https://github.com/quay/quay/commit/d99eb65c71cf3ece66c918242759502e6ab66eb3): prevent signin page branding flash (PROJQUAY-10089) ([#4991](https://github.com/quay/quay/issues/4991))

<a name="v3.16.1"></a>
## [v3.16.1] - 2026-01-08
### [Redhat-3.16] Deps
- [c1129abb2](https://github.com/quay/quay/commit/c1129abb242f6e4caa604a8fe99e9342ab2edeb9): updated node-forge version to 1.3.2 (PROJQUAY-10108) ([#4778](https://github.com/quay/quay/issues/4778))
### [Redhat-3.16] Fix(Nginx)
- [8338dbdfe](https://github.com/quay/quay/commit/8338dbdfe76e28cfda044437e838d1b8557ce1d7): route /buildlogs to backend for React UI (PROJQUAY-6767) ([#4792](https://github.com/quay/quay/issues/4792))
### [Redhat-3.16] Fix(Web)
- [69183b68b](https://github.com/quay/quay/commit/69183b68b3922452b233bf6d5ef76895e361257b): prevent signin page redirect loop (PROJQUAY-10090) ([#4782](https://github.com/quay/quay/issues/4782))

<a name="v3.16.0"></a>
## [v3.16.0] - 2025-12-04
### Alembic
- [54554080e](https://github.com/quay/quay/commit/54554080eea5eba2f6301af19bfdb9b5fba4fc7c): Install certs during alembic migrations (PROJQUAY-9135) ([#4125](https://github.com/quay/quay/issues/4125))
### Api
- [2172c6bd4](https://github.com/quay/quay/commit/2172c6bd4610937ea6c2861756ef2e0f2f05e1c7): add missing read permissions for readonly superuser (PROJQUAY-9156) ([#4132](https://github.com/quay/quay/issues/4132))
- [ed78a8bee](https://github.com/quay/quay/commit/ed78a8beeb7e2b293b80418df2416d8d8c85cdfd): Disallow push of manifests with negative layer size (PROJQUAY-8560) ([#3683](https://github.com/quay/quay/issues/3683))
### Bug
- [57101500e](https://github.com/quay/quay/commit/57101500ea73d64d8fd72926829c17b256483103): fixing pull statistics Redis flush worker with aggregation support (PROJQUAY-9607) ([#4407](https://github.com/quay/quay/issues/4407))
- [d10032d27](https://github.com/quay/quay/commit/d10032d27c135ebba8ef119b854f34c75218a118): Add configurable timeout to Splunk HEC requests (PROJQUAY-9375) ([#4248](https://github.com/quay/quay/issues/4248))
### Chore
- [4089487e1](https://github.com/quay/quay/commit/4089487e16e95d2923281e3f874a33f648a9572d): migrate server state from Recoil to React Query ([#4419](https://github.com/quay/quay/issues/4419))
- [b372b7136](https://github.com/quay/quay/commit/b372b713670f2f36ddcbf21ec26acd920a89baf5): cache deps and remove unnecessary seeding ([#4414](https://github.com/quay/quay/issues/4414))
- [cccab923e](https://github.com/quay/quay/commit/cccab923e9b5e36887087e7aff3d02a7e61254dc): set popperProps for leaking dropdowns ([#4387](https://github.com/quay/quay/issues/4387))
- [1be2da429](https://github.com/quay/quay/commit/1be2da429670a85aa2191637f2943895b5a7465f): skip flaky ui signin test ([#4379](https://github.com/quay/quay/issues/4379))
- [8de588929](https://github.com/quay/quay/commit/8de588929e550bf21542b51dd15f9e8bba49e6ff): npm audit fix ([#4363](https://github.com/quay/quay/issues/4363))
- [06a7eb000](https://github.com/quay/quay/commit/06a7eb0005069a61f114a4ac954b306117b874d6): remove path filters from workflows ([#4358](https://github.com/quay/quay/issues/4358))
- [719e27012](https://github.com/quay/quay/commit/719e270121640e98b72e94c7a63e9c60d7e3a503): add debug stmt to log token on stage env ([#4131](https://github.com/quay/quay/issues/4131))
### Ci
- [496530cbf](https://github.com/quay/quay/commit/496530cbf5094b7856d2bbc355fb350bb8fcd799): separate web CI jobs into dedicated workflow (PROJQUAY-9536) ([#4343](https://github.com/quay/quay/issues/4343))
- [9aaf639ac](https://github.com/quay/quay/commit/9aaf639ac9d7ce065033c955655fe116c2eae018): fix log archiving for cypress tests (PROJQUAY-9535) ([#4341](https://github.com/quay/quay/issues/4341))
- [096925447](https://github.com/quay/quay/commit/096925447f3a8cefe0c22c15096745bf1b62e9b8): updating branch sync to use BRANCH_SYNC_TARGET ([#4212](https://github.com/quay/quay/issues/4212))
- [5c1c21bb1](https://github.com/quay/quay/commit/5c1c21bb1bd1535a8f19f3c64fffc7213bb203a5): fixing app type import (PROJQUAY-8991) ([#4021](https://github.com/quay/quay/issues/4021))
### Db
- [ba57ee67e](https://github.com/quay/quay/commit/ba57ee67e6b76d8f3970e97c060ec5ffd5dc7605): Added TagPullStatistics and ManifestPullStatistics tables with migrations (PROJQUAY-8414) ([#4318](https://github.com/quay/quay/issues/4318))
- [4efbbd211](https://github.com/quay/quay/commit/4efbbd21158974dfd2f64de87d83c37d5f64539a): enable WAL mode and other PRAGMA stmts for SQLite to avoid db locking during concurrent writes (PROJQUAY-8758) ([#4193](https://github.com/quay/quay/issues/4193))
### Deploy
- [e35bb7364](https://github.com/quay/quay/commit/e35bb73640e98b68d08b4d557cca0b654520c7b3): create a dedicated template for ROSA deployment (PROJQUAY-0000) ([#4171](https://github.com/quay/quay/issues/4171))
### Deps
- [485540d3c](https://github.com/quay/quay/commit/485540d3ccac178ac567aa88c14e627f9f9c8846): update Authlib to version 1.6.5 (PROJQUAY-9442) ([#4344](https://github.com/quay/quay/issues/4344))
- [8d96c8f51](https://github.com/quay/quay/commit/8d96c8f51c597ccdeb1a83ea9e544c44a3f9a6bc): update sha.js to 2.4.12 (PROJQUAY-9332) ([#4216](https://github.com/quay/quay/issues/4216))
- [d2947906f](https://github.com/quay/quay/commit/d2947906fe9f183c2a6091a5768fa37a314a5144): update cipher-base to version 1.0.6 (PROJQUAY-9333) ([#4214](https://github.com/quay/quay/issues/4214))
- [148db8e4d](https://github.com/quay/quay/commit/148db8e4db6cdff9e755c8e9edb8289e1efbd694): removing unused raven dependencies (PROJQUAY-9198) ([#4179](https://github.com/quay/quay/issues/4179))
- [14e3e4aeb](https://github.com/quay/quay/commit/14e3e4aeb236195846f1e2169a9b28a858ebc0c6): upgrading crypto and azure config-tool packages (PROJQUAY-9159) ([#4180](https://github.com/quay/quay/issues/4180))
- [22290c981](https://github.com/quay/quay/commit/22290c9812c3af4eb97f46f9d3351db3132d57dc): updated raven dependency to be compatible with python 3.12 (PROJQUAY-9198) ([#4169](https://github.com/quay/quay/issues/4169))
- [39278d46c](https://github.com/quay/quay/commit/39278d46c48816b02440b4c259e7371d5c6e3dcf): update pbkfd2 to version 3.1.3 (PROJQUAY-9051) ([#4098](https://github.com/quay/quay/issues/4098))
- [147e41804](https://github.com/quay/quay/commit/147e41804bfcf1de6bf024665cbaf9e70d886ee2): updating python protobuf (PROJQUAY-9081) ([#4096](https://github.com/quay/quay/issues/4096))
- [fde6d6473](https://github.com/quay/quay/commit/fde6d6473d524a05a97bd436df1e780284fee91c): config-tool and setup tools packages (PROJQUAY-9015) ([#4053](https://github.com/quay/quay/issues/4053))
- [24243d603](https://github.com/quay/quay/commit/24243d603bf0a617af4d558b7c584d631843f8aa): updating cryptography (PROJQUAY-9008) ([#4050](https://github.com/quay/quay/issues/4050))
### Dockerfile
- [28d19eb5f](https://github.com/quay/quay/commit/28d19eb5f7f7297951c7b02673b4ce97e9534d24): Remove gevent preinstall as it is now available on pypi ([#4337](https://github.com/quay/quay/issues/4337))
- [03abd7c5b](https://github.com/quay/quay/commit/03abd7c5bdcbe26436152b9ed814fe70ac8f134d): update to nodejs-22 (PROJQUAY-9279) ([#4192](https://github.com/quay/quay/issues/4192))
- [17139a348](https://github.com/quay/quay/commit/17139a34836804f2712db843789fd2ac84974d6f): update nodejs-16 to nodejs-18 (PROJQUAY-0000) ([#4176](https://github.com/quay/quay/issues/4176))
### Docs(Oidc)
- [5b7ba94bc](https://github.com/quay/quay/commit/5b7ba94bc1cff263c1fff347f97c6e8b62368725): add PKCE implementation and validation documentation (PROJQUAY-9281) ([#4258](https://github.com/quay/quay/issues/4258))
### Feat
- [aad7ffc89](https://github.com/quay/quay/commit/aad7ffc89f31cc88d42a3d22e56b0a09c9ebb442): Added garbage collection hook for TagPullStatistics and ManifestPullStatistics tables (PROJQUAY-7176) ([#4405](https://github.com/quay/quay/issues/4405))
- [240d6441b](https://github.com/quay/quay/commit/240d6441ba830a181e65d800354ceaca34650749): Add image pull statistics API endpoints and UI integration (PROJQUAY-7176) ([#4382](https://github.com/quay/quay/issues/4382))
- [49ff0da0c](https://github.com/quay/quay/commit/49ff0da0c290025addc448c51c92739417c4b018): Added Redis database and Redis flush worker (PROJQUAY-7176) ([#4321](https://github.com/quay/quay/issues/4321))
- [296476445](https://github.com/quay/quay/commit/29647644550c06ef16f0f0701787d0a951fafa37): Instrument reconciliationworker (PROJQUAY-8960) ([#4357](https://github.com/quay/quay/issues/4357))
### Feat(Api V1)
- [d83e2c864](https://github.com/quay/quay/commit/d83e2c8647de7aafd7bb0b2bd764d143041f87fd): global readonly superuser support and app token visibility (PROJQUAY-8279) ([#4276](https://github.com/quay/quay/issues/4276))
### Feat(Api V2)
- [40add53f7](https://github.com/quay/quay/commit/40add53f7b40c4f097d64b81c60ba9e8aa9b478d): global readonly superuser support and registry auth behavior (PROJQUAY-8279) ([#4277](https://github.com/quay/quay/issues/4277))
### Feat(Oidc)
- [b9460aa33](https://github.com/quay/quay/commit/b9460aa3340140cd11695dfed40c39ed91d602be): add PKCE (S256/plain) support with session-verifier flow (PROJQUAY-9281) ([#4256](https://github.com/quay/quay/issues/4256))
### Feat(Ui)
- [57a5e3368](https://github.com/quay/quay/commit/57a5e3368fbcbe4f2f9c3d74ffa4e7d689619d03): add repository activity heatmap (PROJQUAY-9353) ([#4398](https://github.com/quay/quay/issues/4398))
- [76e579838](https://github.com/quay/quay/commit/76e5798385c91061e10938dbef45cf685060a14f): add system status banner (PROJQUAY-9494) ([#4417](https://github.com/quay/quay/issues/4417))
- [def6cc859](https://github.com/quay/quay/commit/def6cc859c6bb58adfd61d461003c15c01aefcf4): add footer (PROJQUAY-9152) ([#4338](https://github.com/quay/quay/issues/4338))
- [dcf66cff9](https://github.com/quay/quay/commit/dcf66cff91b34b9ab8adf346696398c87f0f1a7f): add Compact/Expanded view toggle to image tags page (PROJQUAY-9589) ([#4388](https://github.com/quay/quay/issues/4388))
- [bf24701ef](https://github.com/quay/quay/commit/bf24701ef3d29e46e91e70ae544bc56605a6bdaa): add Information tab as default for repository view (PROJQUAY-9556) ([#4386](https://github.com/quay/quay/issues/4386))
- [6ac9dc05d](https://github.com/quay/quay/commit/6ac9dc05d372a1c38996f96cc770c9b26b3845c4): read only settings mode and modal for token generation (PROJQUAY-9209) ([#4381](https://github.com/quay/quay/issues/4381))
- [a092721b7](https://github.com/quay/quay/commit/a092721b7394aa4844d82599a818e69a5707c065): add footer links to login page (PROJQUAY-9152) ([#4378](https://github.com/quay/quay/issues/4378))
- [7909f6009](https://github.com/quay/quay/commit/7909f6009cd5d2547cb4d9aabb2c67081cd74e59): add manifest layers tab to tag details (PROJQUAY-9269) ([#4364](https://github.com/quay/quay/issues/4364))
- [8f7036dd0](https://github.com/quay/quay/commit/8f7036dd093a82a1463b0d896a1ad3c8419210fb): display Cosign shield icon for signed tags (PROJQUAY-9579) ([#4372](https://github.com/quay/quay/issues/4372))
- [2b942639b](https://github.com/quay/quay/commit/2b942639b92b799ebdc487c89e9beb1d1dd70007): display customized REGISTRY_TITLE (PROJQUAY-9525) ([#4360](https://github.com/quay/quay/issues/4360))
### Federationuser(Ldap)
- [0e91a7aec](https://github.com/quay/quay/commit/0e91a7aec0f2ccaab6118acc4144af724bcaa9f8): avoid doing LDAP lookups for Robot accounts (PROJQUAY-5137) ([#2505](https://github.com/quay/quay/issues/2505))
### Fix
- [b46458e06](https://github.com/quay/quay/commit/b46458e06f9b509b324bf7f29aca2c219c5e5037): create_entitlement return object (PROJQUAY-8960) ([#4366](https://github.com/quay/quay/issues/4366))
- [57915a5ef](https://github.com/quay/quay/commit/57915a5ef3b0065d878f51fae3bae892f9c019e9): Fix Sentry transport KeyError in exception logging initialization (PROJQUAY-9198) ([#4295](https://github.com/quay/quay/issues/4295))
- [3654b22d0](https://github.com/quay/quay/commit/3654b22d03b8a7dc1d5a8e4b10dd6d497e05900c): added sentry initialization and logging (PROJQUAY-9198) ([#4241](https://github.com/quay/quay/issues/4241))
- [d0f45f545](https://github.com/quay/quay/commit/d0f45f545af01a239bdb463ad52f44a2790cbc9b): resolve Sentry/OpenTelemetry integration conflicts (PROJQUAY-9198) ([#4232](https://github.com/quay/quay/issues/4232))
- [8488ec9fc](https://github.com/quay/quay/commit/8488ec9fc804282f63264ded087a8590fdfa3bd2): ROSA deployment template improvements (PROJQUAY-0000) ([#4177](https://github.com/quay/quay/issues/4177))
- [ca4d71df1](https://github.com/quay/quay/commit/ca4d71df16607144af147b3e6f2e136ee8b35bf7): Build for ppc64le failing due to user permissions ([#4126](https://github.com/quay/quay/issues/4126))
- [84ad2b243](https://github.com/quay/quay/commit/84ad2b243adda4d71b73b963ecb49d1875a21cad): pin https-proxy-agent version to v5 (PROJQUAY-8793) ([#4090](https://github.com/quay/quay/issues/4090))
- [bf82e26c5](https://github.com/quay/quay/commit/bf82e26c56416ec3d0a812c051baa60ccdc76bea): migrate to logging.warning (PROJQUAY-8996) ([#3976](https://github.com/quay/quay/issues/3976))
- [753977a13](https://github.com/quay/quay/commit/753977a13029c30fb10f8db281f987abc987cab2): do not fail on splunk errors when flag set (PROJQUAY-8595) ([#3757](https://github.com/quay/quay/issues/3757))
### Fix(Openshift-Deploys)
- [2ce1bb434](https://github.com/quay/quay/commit/2ce1bb434f01f514ecac3e90bbb980e255246fc3): move DVO annotations to Deployment (PROJQUAY-9586) ([#4389](https://github.com/quay/quay/issues/4389))
### Fix(Ui)
- [6ebf38e9f](https://github.com/quay/quay/commit/6ebf38e9fa4b3821277e14db3871e83597324e18): display global messages on login page (PROJQUAY-9642) ([#4421](https://github.com/quay/quay/issues/4421))
- [2d42e46ec](https://github.com/quay/quay/commit/2d42e46ecab03b00a45d440f2559a7f833289256): OAuth token generation should not redirect to Old UI (PROJQUAY-9600) ([#4406](https://github.com/quay/quay/issues/4406))
- [5a05f3722](https://github.com/quay/quay/commit/5a05f3722f5304f4d652995957e0c0aa296365bf): hide security columns and tabs when scanner disabled (PROJQUAY-9624) ([#4409](https://github.com/quay/quay/issues/4409))
- [a07732b6b](https://github.com/quay/quay/commit/a07732b6ba785a29bfca79575eed493e810a82dd): display $app instead of username in application token credentials (PROJQUAY-9623) ([#4408](https://github.com/quay/quay/issues/4408))
- [943f7a1b5](https://github.com/quay/quay/commit/943f7a1b54056a1d60f264071ee8f2360d360a0c): validate email as required when creating organization (PROJQUAY-9578) ([#4403](https://github.com/quay/quay/issues/4403))
- [4c8fcc636](https://github.com/quay/quay/commit/4c8fcc636a4cc58227f2cff56534b44d9115f430): improve team sync UX with base DN display and proper group binding (PROJQUAY-6923) ([#4396](https://github.com/quay/quay/issues/4396))
- [3c6896d82](https://github.com/quay/quay/commit/3c6896d82056fa2673298fae0f44cf9f90f3fc57): return user friendly msg for 500 errs (PROJQUAY-9483) ([#4397](https://github.com/quay/quay/issues/4397))
- [180d2903e](https://github.com/quay/quay/commit/180d2903e7715af8f84000b7e548612c38d1381e): use BRANDING.logo for customizable logo URL (PROJQUAY-9462) ([#4393](https://github.com/quay/quay/issues/4393))
### Fix(Web)
- [1571aa779](https://github.com/quay/quay/commit/1571aa7794f55e8341b4f170fcef262de3e10d47): add CSRF protection to assign_user_to_app endpoint (PROJQUAY-9836) ([#4620](https://github.com/quay/quay/issues/4620))
- [92975bb0f](https://github.com/quay/quay/commit/92975bb0f3b2a7e050e597da081837a583425c26): enable Red Hat Quay Notification in new UI (PROJQUAY-9020) ([#4376](https://github.com/quay/quay/issues/4376))
- [dc7675c3d](https://github.com/quay/quay/commit/dc7675c3d8de0ae9b71c519a2237628c3151b947): prevent infinite re-render loop in tags list (PROJQUAY-9595) ([#4390](https://github.com/quay/quay/issues/4390))
### Frontend
- [77edd887a](https://github.com/quay/quay/commit/77edd887a3d2b0b800628407af618792d00c223d): upgrade react from 17 to 18 (PROJQUAY-8793) ([#3811](https://github.com/quay/quay/issues/3811))
### Healthchecks
- [e72688f13](https://github.com/quay/quay/commit/e72688f1330decebeb3ec39bd1bfd4c340fb29fd): Use httpGet for liveness and readiness probe checks (PROJQUAY-8747) ([#4095](https://github.com/quay/quay/issues/4095))
- [049a444a3](https://github.com/quay/quay/commit/049a444a38e183df3a9a13f432eaf739b686952f): Use httpGet for liveness and readiness probe checks (PROJQUAY-8747) ([#3864](https://github.com/quay/quay/issues/3864))
### Init
- [7c72cdd49](https://github.com/quay/quay/commit/7c72cdd49cd54ad21eaafea95614c3d6bfb86997): dynamically looking up python user base (PROJQUAY-9011) ([#4055](https://github.com/quay/quay/issues/4055))
### Konflux
- [0693587aa](https://github.com/quay/quay/commit/0693587aa5122a9ebe0e19283dcd1464d79dc9b6): update requirements-build dependencies ([#4374](https://github.com/quay/quay/issues/4374))
### Ldap
- [df8ced5bf](https://github.com/quay/quay/commit/df8ced5bf4acebeb89a67ce5191629bf03fe1b84): Get federated login identifier and use that when checking user privileges in FederatedUserManager (PROJQUAY-8879) (PROJQUAY-5880) ([#3978](https://github.com/quay/quay/issues/3978))
### Mirror
- [9be679eb5](https://github.com/quay/quay/commit/9be679eb58b40d71686e9fdb88b13e25aafdc82b): Add job timeout to mirror configurations (PROJQUAY-7249) ([#3723](https://github.com/quay/quay/issues/3723))
### Nginx
- [f63d25bdd](https://github.com/quay/quay/commit/f63d25bdd37d5bb6b69179d03a886be86de0192d): Add nginx routing logic to default to react UI for downstream (PROJQUAY-9207) ([#4252](https://github.com/quay/quay/issues/4252))
- [6d2e3fb1c](https://github.com/quay/quay/commit/6d2e3fb1c453b591b236ddefb04ff1146ca2e108): upgrading to 1.24 and removing server version (PROJQUAY-9060) ([#4308](https://github.com/quay/quay/issues/4308))
- [6273fb604](https://github.com/quay/quay/commit/6273fb6046db4e83f38337aed21761998b267dc6): remove rate_limit_key from nginx logs (PROJQUAY-9203) ([#4167](https://github.com/quay/quay/issues/4167))
- [5d5596f58](https://github.com/quay/quay/commit/5d5596f588e5a426ab1aff98391cfa99a14a1217): html encoded matching for regex pattern (PROJQUAY-9203) ([#4164](https://github.com/quay/quay/issues/4164))
- [515dab3d8](https://github.com/quay/quay/commit/515dab3d87dd5a414860f9bcb7f662e9acde6f34): rate limit on namespace (PROJQUAY-9203) ([#4159](https://github.com/quay/quay/issues/4159))
- [3bc13e6fe](https://github.com/quay/quay/commit/3bc13e6fed6eaf97efe3019963516a0285fd321e): update rate limits on auth endpoint to 120 req/s (PROJQUAY-9149) ([#4161](https://github.com/quay/quay/issues/4161))
### Notifications
- [d0f45ad37](https://github.com/quay/quay/commit/d0f45ad3752e8260950485f6275e07d7de87071c): Support slash in repository names (PROJQUAY-7538) ([#3778](https://github.com/quay/quay/issues/3778))
### Oauth
- [849da7625](https://github.com/quay/quay/commit/849da7625659ec1055bfca33a971a53c507b5abb): Fallback to using depricated_sub since rhsso now has a new value for sub field  (PROJQUAY-9124) ([#4152](https://github.com/quay/quay/issues/4152))
### Proxy
- [3f317fb74](https://github.com/quay/quay/commit/3f317fb74b7a615f0b57b3bf0e27541f7f0e680c): fix err on pulls from public repos if anonymous (PROJQUAY-9346) ([#4229](https://github.com/quay/quay/issues/4229))
### Proxycache
- [4dc25162d](https://github.com/quay/quay/commit/4dc25162d34f245640a6d5a716e6bedd0e812b82): fix references (PROJQUAY-9106) ([#4113](https://github.com/quay/quay/issues/4113))
- [ac562b4b7](https://github.com/quay/quay/commit/ac562b4b7505db0fae7fd2714625a3eda61d156d): include hidden manifests when querying for child manifests on tag creation (PROJQUAY-8536) ([#4097](https://github.com/quay/quay/issues/4097))
- [40031c235](https://github.com/quay/quay/commit/40031c2356540d8de5b052a29c1ad71e2d7a3042): fix queueitem payload for proxycachblobworker (PROJQUAY-9018) ([#4076](https://github.com/quay/quay/issues/4076))
- [ed70eff75](https://github.com/quay/quay/commit/ed70eff7522c709699e8b91289f606213d4404fe): Download blob not cached when pulling manifests with blobs available locally (PROJQUAY-6708) ([#4007](https://github.com/quay/quay/issues/4007))
### Quota
- [c843bf210](https://github.com/quay/quay/commit/c843bf2104d2cae9bbcd91f48887e9b438f1524a): only create notification if one doesn't already exist (PROJQUAY-8857) ([#4092](https://github.com/quay/quay/issues/4092))
### Refactor
- [42e194122](https://github.com/quay/quay/commit/42e1941229a43f2b1a49172057d9dc3ddc8db0ec): Optimize reconciliation worker API calls and improve metrics (PROJQUAY-8960) ([#4380](https://github.com/quay/quay/issues/4380))
### Revert "Chore
- [883bd7ab3](https://github.com/quay/quay/commit/883bd7ab37841707b8d3563052cddea3c0acbb5b): add debug stmt to log token on stage env" (PROJQUAY-9149) ([#4134](https://github.com/quay/quay/issues/4134))
### Script
- [7bd42ca67](https://github.com/quay/quay/commit/7bd42ca67355b5d112361065ef9db1f52c122889): prepopulate local quay instance ([#4400](https://github.com/quay/quay/issues/4400))
### Security
- [b135bfd6a](https://github.com/quay/quay/commit/b135bfd6ac57686fe85611102aadb718df7e7367): address golang vulnerabilities (PROJQUAY-8635) ([#4110](https://github.com/quay/quay/issues/4110))
### Sentry
- [ed5851e35](https://github.com/quay/quay/commit/ed5851e3566f74a8d6dd005890ccafd016366800): filtering out invalid token format errors (PROJQUAY-9436) ([#4323](https://github.com/quay/quay/issues/4323))
### Splunk
- [6c358ce3d](https://github.com/quay/quay/commit/6c358ce3d830eb4d2ec9291c531455ade3fc15b9): only raise error when ALLOW_WITHOUT_STRICT_LOGGING is unset (PROJQUAY-8595) ([#4082](https://github.com/quay/quay/issues/4082))
### Sqlite
- [cc637dd40](https://github.com/quay/quay/commit/cc637dd40e5f6f642aef3e76c949199987d46a07): Add retry with exponential backoff for sqlite (PROJQUAY-8758) ([#4240](https://github.com/quay/quay/issues/4240))
### Stripe
- [a13879f6b](https://github.com/quay/quay/commit/a13879f6b60fd25b4b78039f66e5ed8f1c30031d): apply trial periods for user credit card subscriptions (PROJQUAY-9253) ([#4172](https://github.com/quay/quay/issues/4172))
### Test(Oidc)
- [d3c0f10e1](https://github.com/quay/quay/commit/d3c0f10e16fe38da75fc2134b8548581e17e5b69): add comprehensive PKCE test coverage (PROJQUAY-9281) ([#4257](https://github.com/quay/quay/issues/4257))
### Tracing
- [89e758846](https://github.com/quay/quay/commit/89e758846f52b57389a0fa844931e26977ca604b): improving otlp handling (PROJQUAY-8902) ([#4198](https://github.com/quay/quay/issues/4198))
### Ui
- [54b52901e](https://github.com/quay/quay/commit/54b52901ecc895a2abf14341fe14af86eb7d1b32): adding DISABLE_ANGULAR_UI config param (PROJQUAY-9590) ([#4385](https://github.com/quay/quay/issues/4385))
- [dce7cb833](https://github.com/quay/quay/commit/dce7cb8339889c983fcd29a0444bd0fa1d877077): Add Superuser functionality to UI (PROJQUAY-6307) ([#4174](https://github.com/quay/quay/issues/4174))
- [de6af216b](https://github.com/quay/quay/commit/de6af216b4fb331025ceabf2318cf5eb1f9f5689): Rewrite OAuthError component for React (PROJQUAY-9498) ([#4383](https://github.com/quay/quay/issues/4383))
- [6c448cc91](https://github.com/quay/quay/commit/6c448cc915c5734192bc4b359f33f95d6867c829): Add account settings to the new UI (PROJQUAY-9209) ([#4367](https://github.com/quay/quay/issues/4367))
- [cfa726977](https://github.com/quay/quay/commit/cfa7269777a97c677de8244157e94cc735f53e9f): fix Popper positioning in FilterInput advanced search (PROJQUAY-9272) ([#4359](https://github.com/quay/quay/issues/4359))
- [427107dd4](https://github.com/quay/quay/commit/427107dd471e2fbd4df3c69ece9da3b0c3dc6f99): add show/hide signatures toggle for tags view (PROJQUAY-7019) ([#4334](https://github.com/quay/quay/issues/4334))
- [c725d025e](https://github.com/quay/quay/commit/c725d025e36ca8b1607c63525a7dafb81dd7e56a): mark regex search test as skipped (PROJQUAY-9272) ([#4342](https://github.com/quay/quay/issues/4342))
- [32f61efe8](https://github.com/quay/quay/commit/32f61efe8a562c1c3f4f49ffc565726fc2146c93): show custom REGISTRY_TITLE on login page (PROJQUAY-9461) ([#4333](https://github.com/quay/quay/issues/4333))
- [6031dd47f](https://github.com/quay/quay/commit/6031dd47f2e7b774e03b4919414c861a112b4f77): Add Quota management functionality to UI (PROJQUAY-8887) ([#4243](https://github.com/quay/quay/issues/4243))
- [fdc940753](https://github.com/quay/quay/commit/fdc940753bf6712332a84cd88272a68404083932): Add column sorting to all tables in UI (PROJQUAY-9271) ([#4255](https://github.com/quay/quay/issues/4255))
- [f5b2d246d](https://github.com/quay/quay/commit/f5b2d246d17815c571053b64caf9dbc7d45a8308): Add OAuth applications to UI (PROJQUAY-7737) ([#4165](https://github.com/quay/quay/issues/4165))
- [a8b5cf735](https://github.com/quay/quay/commit/a8b5cf735e8712e5506bc72bd4743921e36d24da): conditionally rendering site unavailable message (PROJQUAY-7270) ([#4201](https://github.com/quay/quay/issues/4201))
- [09ba46e02](https://github.com/quay/quay/commit/09ba46e02527a1e5a14275f6671c34f37dff9816): fixing flake by updating start date ([#4188](https://github.com/quay/quay/issues/4188))
- [dc8ad71ac](https://github.com/quay/quay/commit/dc8ad71acdef45e28fe8c6186d1892b91c839f64): add retry logic for user api to prevent infinite api call (PROJQUAY-9124) ([#4153](https://github.com/quay/quay/issues/4153))
- [e461c0019](https://github.com/quay/quay/commit/e461c0019257b2869db7704efe539c23b35954bf): add banner for console.redhat.com for SSO issue (PROJQUAY-9124) ([#4136](https://github.com/quay/quay/issues/4136))
- [71cf93066](https://github.com/quay/quay/commit/71cf930665609668f56a67ee8c730bf170245074): Add Mirroring to ui (PROJQUAY-8886) ([#4121](https://github.com/quay/quay/issues/4121))
- [3a53bfaf4](https://github.com/quay/quay/commit/3a53bfaf400ff9d8a2bde09088b28511d3d50234): loading repository list immediately (PROJQUAY-5752) ([#4086](https://github.com/quay/quay/issues/4086))
- [3377dcbf7](https://github.com/quay/quay/commit/3377dcbf72568ef61f09cbd5bfdbbd1062840779): Add notification drawer to ui (PROJQUAY-6305) ([#3870](https://github.com/quay/quay/issues/3870))
### Usagelogs
- [cc5663b5f](https://github.com/quay/quay/commit/cc5663b5f27bb30006f28df2ff44fabcbea95c0e): increasing elasticsearch conn timeout (PROJQUAY-9061) ([#4246](https://github.com/quay/quay/issues/4246))
### Web
- [dff9fa8af](https://github.com/quay/quay/commit/dff9fa8af8d92c81fe30c4c76d641105618b4510): consolidate organization hooks and fix cache invalidation (PROJQUAY-6522) ([#4325](https://github.com/quay/quay/issues/4325))
- [2bcc11c5a](https://github.com/quay/quay/commit/2bcc11c5aa95a50e4ead48b6ee505fd6f6cc28de): make team name clickable in Teams View (PROJQUAY-9347) ([#4324](https://github.com/quay/quay/issues/4324))
### Workers(Quotaregistrysize)
- [01908d64d](https://github.com/quay/quay/commit/01908d64db5443f750ca78deff06f25f6bc7ee83): fixed wrong condition to run quotasizeworker from PROJQUAY-8086 (PROJQUAY-9460) ([#4313](https://github.com/quay/quay/issues/4313))
- [456470fb8](https://github.com/quay/quay/commit/456470fb8bfb39bed2149a457d8b7a04133693ae): added to run quotasizeworker when SUPERUSERS are retrieved from LDAP (PROJQUAY-8086) ([#3322](https://github.com/quay/quay/issues/3322))
### [Redhat-3.16] Api
- [344e0654f](https://github.com/quay/quay/commit/344e0654fc36475418351df503e8303fb7625e0e): fixing recovery endpoint routing (PROJQUAY-9807) ([#4589](https://github.com/quay/quay/issues/4589))
### [Redhat-3.16] Bug
- [9aa32d506](https://github.com/quay/quay/commit/9aa32d506fbd27f219f51f56bba4f245fe6dbef9): removing console warnings from repository page and usagelogs (PROJQUAY-9648) ([#4543](https://github.com/quay/quay/issues/4543))
### [Redhat-3.16] Chore
- [de6666875](https://github.com/quay/quay/commit/de6666875f799d2e2ea22ddcc184356c30141d79): remove debug css ([#4671](https://github.com/quay/quay/issues/4671))
- [6ea3ef19f](https://github.com/quay/quay/commit/6ea3ef19f839b40dfb280506feba7403b2c538c5): add workflow to label original PR on backport merge ([#4664](https://github.com/quay/quay/issues/4664))
- [5716f6ba9](https://github.com/quay/quay/commit/5716f6ba995a5c61a75e060cb1f2196ec36e0395): resolve fork PR labeling 403 errors with workflow_run pattern ([#4649](https://github.com/quay/quay/issues/4649))
- [13d89ab55](https://github.com/quay/quay/commit/13d89ab55fc261dfbd551492cfac2d3795b1146c): add automated PR labeling workflow ([#4643](https://github.com/quay/quay/issues/4643))
- [116b9829d](https://github.com/quay/quay/commit/116b9829da67cf0e12033ff3a66fd373939869c0): fix account settings navigation ([#4609](https://github.com/quay/quay/issues/4609))
- [723f6e23f](https://github.com/quay/quay/commit/723f6e23f034297b3f87e43f43c55f965264f03b): CI improvements ([#4590](https://github.com/quay/quay/issues/4590))
- [8c826be0a](https://github.com/quay/quay/commit/8c826be0af4fa9845d1e56bed1e24231fadedba3): add /about and /security static pages to new UI ([#4595](https://github.com/quay/quay/issues/4595))
- [e57b688f7](https://github.com/quay/quay/commit/e57b688f79e905f5084925ac3a2211a6bbe2c9de): extract logo selection logic into reusable hook ([#4575](https://github.com/quay/quay/issues/4575))
- [4466135eb](https://github.com/quay/quay/commit/4466135ebaa0863cab011a33bc17757b75c2335b): don't show status code to users ([#4560](https://github.com/quay/quay/issues/4560))
- [1c7917e4c](https://github.com/quay/quay/commit/1c7917e4c9262d76a9ab83ebcfd0e1a8f94d108c): remove prop-types dependency usage in favor of TypeScript types ([#4528](https://github.com/quay/quay/issues/4528))
- [41eed9a2f](https://github.com/quay/quay/commit/41eed9a2f5e8d6c7cb86289f3c0326da23db49ea): enable FEATURE_UI_V2 as default ([#4513](https://github.com/quay/quay/issues/4513))
- [6e34f1ff3](https://github.com/quay/quay/commit/6e34f1ff338d6aa3f591e66b4002d0c73e7086fc): bump mypy python_version to 3.12 ([#4491](https://github.com/quay/quay/issues/4491))
- [d980b67d1](https://github.com/quay/quay/commit/d980b67d16bc588eec866e230c6e5bf83aea4096): add web/AGENTS.md ([#4479](https://github.com/quay/quay/issues/4479))
- [32602f5c3](https://github.com/quay/quay/commit/32602f5c32ff183e615ba65c968f39ea8df09344): migrate SidebarState and AlertState from Recoil to React Context ([#4481](https://github.com/quay/quay/issues/4481))
- [5fd4808d5](https://github.com/quay/quay/commit/5fd4808d510c3946dea9c7e793df7ccd8ccf0b7d): implement lazy loading for route components ([#4441](https://github.com/quay/quay/issues/4441))
### [Redhat-3.16] Chore(Deps)
- [fc61b839f](https://github.com/quay/quay/commit/fc61b839fb248442af9918f5388412c177f66111): update go version to 1.24.8 (PROJQUAY-9842) ([#4672](https://github.com/quay/quay/issues/4672))
### [Redhat-3.16] Config
- [8ace52b58](https://github.com/quay/quay/commit/8ace52b58ed1f9857a1ca80b85cdbc1dd48e70e4): defaulting FEATURE_UI_MODELCARD to true (PROJQUAY-9915) ([#4679](https://github.com/quay/quay/issues/4679))
### [Redhat-3.16] Deps
- [6ada63120](https://github.com/quay/quay/commit/6ada631200cf62ded93a8d70dc4e2d3814549aa9): updated axios version to 1.12.0 (PROJQUAY-9782) ([#4517](https://github.com/quay/quay/issues/4517))
### [Redhat-3.16] Feat(Web)
- [ddf90542f](https://github.com/quay/quay/commit/ddf90542f68f98b35e8cabc4286b7ccfcc3d7017): show password setup prompt for OIDC users in CLI config (PROJQUAY-9898) ([#4685](https://github.com/quay/quay/issues/4685))
### [Redhat-3.16] Fix
- [46b62049c](https://github.com/quay/quay/commit/46b62049c6ea825d6d8f11b4467f38c6c7007590): Fix race conditions in pull metrics tracking and flushing (PROJQUAY-9776) ([#4598](https://github.com/quay/quay/issues/4598))
- [5f6cbae22](https://github.com/quay/quay/commit/5f6cbae224e6660b4eab85d456f9817280f6286d): Added lazy initialization for redis to retry the connection after pod restart automatically connect when available (PROJQUAY-9791) ([#4551](https://github.com/quay/quay/issues/4551))
- [a1ea48453](https://github.com/quay/quay/commit/a1ea48453029c32ea47f393a012c784f245837e8): allow global readonly superusers to access quota limit endpoints (PROJQUAY-9804) ([#4574](https://github.com/quay/quay/issues/4574))
- [1f99757b5](https://github.com/quay/quay/commit/1f99757b5ef5d552f6a80584ecab4f2c4bcfeadf): allow global readonly superusers to access all organization data without FULL_ACCESS (PROJQUAY-9798) ([#4557](https://github.com/quay/quay/issues/4557))
### [Redhat-3.16] Fix(Api)
- [b8c3badca](https://github.com/quay/quay/commit/b8c3badca9d6a3faeedc43da9ac6a6f2a0469945): return manifest pull stats for digest-only pulls (PROJQUAY-9877) ([#4677](https://github.com/quay/quay/issues/4677))
- [57895ec08](https://github.com/quay/quay/commit/57895ec0819562e0c64fa10fd12c95ca40a20671): superuser panel access without SUPERUSERS_FULL_ACCESS (PROJQUAY-9693) ([#4512](https://github.com/quay/quay/issues/4512))
### [Redhat-3.16] Fix(Data)
- [ccb12e530](https://github.com/quay/quay/commit/ccb12e530eb88b31ce441effd63aa9d083a0e706): clear pull statistics when tags are deleted (PROJQUAY-9887) ([#4682](https://github.com/quay/quay/issues/4682))
### [Redhat-3.16] Fix(Oauth)
- [a8ae8b3e8](https://github.com/quay/quay/commit/a8ae8b3e82b21ba252a136158b40da2916d69eaf): prevent redirect URI validation bypass (PROJQUAY-9849) ([#4639](https://github.com/quay/quay/issues/4639))
### [Redhat-3.16] Fix(Quota)
- [9a37c8ff2](https://github.com/quay/quay/commit/9a37c8ff2316631f6fd450dab0a9d52107d26f33): block quota write operations without SUPERUSERS_FULL_ACCESS (PROJQUAY-9833) ([#4625](https://github.com/quay/quay/issues/4625))
### [Redhat-3.16] Fix(Test)
- [ba1698a05](https://github.com/quay/quay/commit/ba1698a058b1e14451c4ec8ecec4a9a5e5a62f94): prevent MySQL deadlocks in parallel proxy model tests (PROJQUAY-0000) ([#4610](https://github.com/quay/quay/issues/4610))
### [Redhat-3.16] Fix(Ui)
- [6d9c03f1e](https://github.com/quay/quay/commit/6d9c03f1e627f115e48cad86ddf973e9e6cc2c7e): show quota consumed column for all users in organizations list (PROJQUAY-9850) ([#4636](https://github.com/quay/quay/issues/4636))
- [0f71b4bb2](https://github.com/quay/quay/commit/0f71b4bb2d6bae68397110d0feaab6cee97ab0a5): preserve mirroring credentials when updating tag pattern (PROJQUAY-9608) ([#4602](https://github.com/quay/quay/issues/4602))
- [980a3bf23](https://github.com/quay/quay/commit/980a3bf23c24b21540cff8aa2790d7a0e7c653a7): Add OAuth state parameter for CSRF protection (PROJQUAY-9805) ([#4593](https://github.com/quay/quay/issues/4593))
- [4ddab2b6b](https://github.com/quay/quay/commit/4ddab2b6bea50819de16ba9b2299d72b6a5d1b29): Enable organization/user visibility for read-only superusers (PROJQUAY-6882) ([#4584](https://github.com/quay/quay/issues/4584))
- [07622ee03](https://github.com/quay/quay/commit/07622ee03e0339285f2df4610a58850a859f2354): Add missing superuser routes to nginx to prevent 404 (PROJQUAY-9741) ([#4554](https://github.com/quay/quay/issues/4554))
- [efbd14fd0](https://github.com/quay/quay/commit/efbd14fd0954415d11a190b29dcf32ddc3c5a067): Add "Requires fresh login" checks for superuser operations (PROJQUAY-9658) ([#4548](https://github.com/quay/quay/issues/4548))
- [919204313](https://github.com/quay/quay/commit/919204313a8f331949b12a98a3ed19552879d065): Add infinite scroll and load more button to usage logs (PROJQUAY-9717) ([#4533](https://github.com/quay/quay/issues/4533))
- [511425f41](https://github.com/quay/quay/commit/511425f418af7ab019d92176df929557f1b10203): Add missing operation types to usage logs chart (PROJQUAY-6881) ([#4532](https://github.com/quay/quay/issues/4532))
- [51ba541e5](https://github.com/quay/quay/commit/51ba541e5d7a4eca49d586c7073d4ab99ff2ad7d): Remove local dev test configs (PROJQUAY-9753) ([#4522](https://github.com/quay/quay/issues/4522))
- [f1ff178e3](https://github.com/quay/quay/commit/f1ff178e3bf85dffdb1008447bbab6953bc58314): consolidate credential modals and fix state management issues (PROJQUAY-9630) ([#4477](https://github.com/quay/quay/issues/4477))
- [80633214c](https://github.com/quay/quay/commit/80633214ce83fd88efcc2db453f6ac8cfdb78bad): fallback to user orgs when superuser API fails (PROJQUAY-9650) ([#4476](https://github.com/quay/quay/issues/4476))
- [675b2c7af](https://github.com/quay/quay/commit/675b2c7afa5f1fb06bb7fe2cafe54eb9643518ef): add user status labels to organizations table (PROJQUAY-9656) ([#4475](https://github.com/quay/quay/issues/4475))
- [2d99acdc3](https://github.com/quay/quay/commit/2d99acdc396861d23eda36907b794568714475cf): superuser usage logs filter searches across all fields (PROJQUAY-9622) ([#4457](https://github.com/quay/quay/issues/4457))
- [034dd9b11](https://github.com/quay/quay/commit/034dd9b116cc3644bc10a9af1105a43c9086c78f): add send recovery email option for superuser user management (PROJQUAY-9657) ([#4442](https://github.com/quay/quay/issues/4442))
- [d13b11796](https://github.com/quay/quay/commit/d13b11796ac992dda1ff2f0bf9d8ecec19fbdcbd): display quota consumed for organizations and user namespaces (PROJQUAY-9641) ([#4437](https://github.com/quay/quay/issues/4437))
- [6285f01d5](https://github.com/quay/quay/commit/6285f01d5a46687d8dac8083335cb282a2f73bd8): display version and contact link on login page footer (PROJQUAY-9651) ([#4434](https://github.com/quay/quay/issues/4434))
- [5c4702e74](https://github.com/quay/quay/commit/5c4702e7402e4aa0093409868c1465d30cb16513): remove team creation from robot user dropdown (PROJQUAY-9662) ([#4435](https://github.com/quay/quay/issues/4435))
- [d51de1ec3](https://github.com/quay/quay/commit/d51de1ec36ba3a3f66c3be1e448440cf90c7d97b): Add OAuth token authorization flow for assigned users (PROJQUAY-9632) ([#4433](https://github.com/quay/quay/issues/4433))
### [Redhat-3.16] Fix(Web)
- [d084bfbdb](https://github.com/quay/quay/commit/d084bfbdb1c3f26aaa57f9d930dcc51c971047a9): enable user self-service email changes when FEATURE_MAILING enabled (PROJQUAY-9879) ([#4684](https://github.com/quay/quay/issues/4684))
- [80760a4a9](https://github.com/quay/quay/commit/80760a4a945159c861ca60449b0b35ee801af49f): disable buttons for global readonly superuser (PROJQUAY-9873) ([#4670](https://github.com/quay/quay/issues/4670))
- [456a0c109](https://github.com/quay/quay/commit/456a0c1091f8358e3ccf9a52d9b638405b24a0ce): use correct error modal titles for different operations (PROJQUAY-9874) ([#4661](https://github.com/quay/quay/issues/4661))
- [ec8527b86](https://github.com/quay/quay/commit/ec8527b86400580cdc62ffb1f2d7b039b73843e8): show user namespace quota for non-superusers (PROJQUAY-9886) ([#4660](https://github.com/quay/quay/issues/4660))
- [b753640c8](https://github.com/quay/quay/commit/b753640c82decb58f3f0a059f957f55be160046d): resolve user settings log display issues (PROJQUAY-9881) ([#4662](https://github.com/quay/quay/issues/4662))
- [e5c3caa2b](https://github.com/quay/quay/commit/e5c3caa2bde42af12d70ea489fa0899455f17ba9): display avatars for all entries in org table (PROJQUAY-9749) ([#4637](https://github.com/quay/quay/issues/4637))
- [1bc22ec5e](https://github.com/quay/quay/commit/1bc22ec5ece198d803203135fc1e2f32824c1a1b): hide Enable Team Sync when FEATURE_TEAM_SYNCING is false (PROJQUAY-9878) ([#4656](https://github.com/quay/quay/issues/4656))
- [496234e99](https://github.com/quay/quay/commit/496234e9934f24b5d0f6860fdd1f306d1d086206): load external scripts only when BILLING enabled (PROJQUAY-9803) ([#4645](https://github.com/quay/quay/issues/4645))
- [9ca978917](https://github.com/quay/quay/commit/9ca9789174524f4a86223bbf9379ecee0888fc5b): sort Build History by timestamp instead of string (PROJQUAY-9686) ([#4627](https://github.com/quay/quay/issues/4627))
- [e8b4e0bf7](https://github.com/quay/quay/commit/e8b4e0bf7dd642336dc4b5d94db6a39d76709756): fetch build logs from separate endpoint in superuser panel (PROJQUAY-9714) ([#4581](https://github.com/quay/quay/issues/4581))
- [4e08ce572](https://github.com/quay/quay/commit/4e08ce572e7d8973764a25e3c7668d5a6cbd3b14): fix inline markdown code rendering (PROJQUAY-9809) ([#4572](https://github.com/quay/quay/issues/4572))
- [6eeb06dbf](https://github.com/quay/quay/commit/6eeb06dbfefd1b5a66d8edacd57cadf51d6cc185): handle user deletion via Actions dropdown (PROJQUAY-9788) ([#4544](https://github.com/quay/quay/issues/4544))
- [ccda98998](https://github.com/quay/quay/commit/ccda9899805beba616f757f1ab4247de3e421cf3): hide user tabs when superuser views other users (PROJQUAY-9753) ([#4559](https://github.com/quay/quay/issues/4559))
- [04985a63c](https://github.com/quay/quay/commit/04985a63cc7e946e8b542b9c1f046d63222101fd): use correct API endpoint for user quota (PROJQUAY-9785) ([#4553](https://github.com/quay/quay/issues/4553))
- [bdb5a20e8](https://github.com/quay/quay/commit/bdb5a20e81c515df67cbaf91a3a6262d587fb9ce): hide 'Last Updated' for OIDC team sync (PROJQUAY-9773) ([#4555](https://github.com/quay/quay/issues/4555))
- [8b78a59b7](https://github.com/quay/quay/commit/8b78a59b78bfa1f4f8b70793778e92bd1c4515e6): display backend-generated password in user creation (PROJQUAY-9780) ([#4552](https://github.com/quay/quay/issues/4552))
- [0d586f069](https://github.com/quay/quay/commit/0d586f069a5285c0ec2dfa0b472e6f0deb944b67): display relative time for application token dates with tooltip (PROJQUAY-9631) ([#4452](https://github.com/quay/quay/issues/4452))
- [ad02fc0c1](https://github.com/quay/quay/commit/ad02fc0c1a17581e79d5728d5541104ea6b8d5dd): hide Create User button for external authentication in superuser panel (PROJQUAY-9736) ([#4505](https://github.com/quay/quay/issues/4505))
- [0c3ffd70d](https://github.com/quay/quay/commit/0c3ffd70dc2701f2c793a11e27ff5436f5e39bab): hide change email/password for external auth in superuser panel (PROJQUAY-9747) ([#4504](https://github.com/quay/quay/issues/4504))
- [3f6062df6](https://github.com/quay/quay/commit/3f6062df602d546f8eb2cbeb9c9cf845de5d3038): use correct API endpoints for user namespace quota limits (PROJQUAY-9730) ([#4502](https://github.com/quay/quay/issues/4502))
- [031f7dcd0](https://github.com/quay/quay/commit/031f7dcd0cd55e185ba6103bc7d6f89bbd289320): redirect to username confirmation page after LDAP login (PROJQUAY-9735) ([#4501](https://github.com/quay/quay/issues/4501))
- [b06d86361](https://github.com/quay/quay/commit/b06d863614a1b032b31850d4630006fc08775c41): show correct error when email verification required (PROJQUAY-9661) ([#4492](https://github.com/quay/quay/issues/4492))
- [7337f459c](https://github.com/quay/quay/commit/7337f459c98644ceb92a136c6a45a41a9427dfab): display backend error message for INVITE_ONLY_USER_CREATION (PROJQUAY-9503) ([#4483](https://github.com/quay/quay/issues/4483))
- [821baa4d5](https://github.com/quay/quay/commit/821baa4d5cdcb6f2938495e096bee2f79fde24cc): use single quotes in container login commands (PROJQUAY-9683) ([#4447](https://github.com/quay/quay/issues/4447))
- [e697b5947](https://github.com/quay/quay/commit/e697b594753fb2aa714defb30405ec903da7b6e0): support shorthand organization and repository URLs with redirect (PROJQUAY-9580) ([#4459](https://github.com/quay/quay/issues/4459))
### [Redhat-3.16] Proxy
- [606024361](https://github.com/quay/quay/commit/60602436163cd5916cdb402a1dc6863e4140a344): Drop error 403 token requests for anonymous pulls (PROJQUAY-9012) ([#4448](https://github.com/quay/quay/issues/4448))
### [Redhat-3.16] Pullstats
- [0841a1227](https://github.com/quay/quay/commit/0841a122707e87c0a03890d510228044e2e18fb3): updated bulk upsert function to track correct pull count and timestamp in case of race condition (PROJQUAY-9684) ([#4527](https://github.com/quay/quay/issues/4527))
### [Redhat-3.16] Ui
- [37a801130](https://github.com/quay/quay/commit/37a80113021f796a6f8183f67125de79d764c70d): checking field content in superuser build logs (PROJQUAY-9714) ([#4642](https://github.com/quay/quay/issues/4642))
- [23cb07fac](https://github.com/quay/quay/commit/23cb07fac8a4b8501fd95556f46e16e6fe8f63cb): surfacing re-prompt for password (PROJQUAY-9844) ([#4631](https://github.com/quay/quay/issues/4631))
- [3c628b757](https://github.com/quay/quay/commit/3c628b757b667788394ae96b55aebb0e34dcc746): prevent redirect to signin after OIDC username confirmation (PROJQUAY-9835) ([#4632](https://github.com/quay/quay/issues/4632))
- [179ca5fd9](https://github.com/quay/quay/commit/179ca5fd99e569084a7d3753f86c8407931fb8b2): fix select during org delete bug (PROJQUAY-9843) ([#4630](https://github.com/quay/quay/issues/4630))
- [c057b7523](https://github.com/quay/quay/commit/c057b752373f1b1aea0f13ee035b93c6b86ff33e): normalize user settings tabs (PROJQUAY-9814) ([#4599](https://github.com/quay/quay/issues/4599))
- [60ed21cc0](https://github.com/quay/quay/commit/60ed21cc098999bf678f193b0daf327179932b93): redirect new UI super user for fresh login when authentication type is OIDC (PROJQUAY-9748) ([#4596](https://github.com/quay/quay/issues/4596))
- [9639a6b84](https://github.com/quay/quay/commit/9639a6b843128b08d93ec9a451dc215136218864): adding redirect to update info page (PROJQUAY-9744) ([#4594](https://github.com/quay/quay/issues/4594))
- [794e624fe](https://github.com/quay/quay/commit/794e624fe1d8fa67e7ca4b5145c2dcc261e3cd8a): removing feedback banner (PROJQUAY-9811) ([#4588](https://github.com/quay/quay/issues/4588))
- [9da9093de](https://github.com/quay/quay/commit/9da9093de07cbf758265ecebeb3490fc76d30580): allow for team creation while creating notification (PROJQUAY-9727) ([#4573](https://github.com/quay/quay/issues/4573))
- [1b896db94](https://github.com/quay/quay/commit/1b896db94e3acb97ee90bda4921dc78b72cb75f2): paginating application tokens (PROJQUAY-9778) ([#4563](https://github.com/quay/quay/issues/4563))
- [886999e1c](https://github.com/quay/quay/commit/886999e1c5c900c8a001f92166a654602cbbb122): rendering error for splunk logs (PROJQUAY-6934) ([#4564](https://github.com/quay/quay/issues/4564))
- [dbb7232b0](https://github.com/quay/quay/commit/dbb7232b002d78c90eafdbec73472c5a15edddb8): fixing redirect on org deletion (PROJQUAY-9742) ([#4519](https://github.com/quay/quay/issues/4519))
### [Redhat-3.16] Uibug
- [ef66ec692](https://github.com/quay/quay/commit/ef66ec6920da8ebbb772a87124556f8ff466136a): updated new UI to ask user to verify the mail when creating new account with email enabled (PROJQUAY-9655) ([#4450](https://github.com/quay/quay/issues/4450))
### BREAKING CHANGE

LDAP lookup of robot accounts in the UI for granting permission has been dropped in context of permissions granting. This impacts Users from LDAP if they have not logged in to Quay already (pre provisioning) as a Federation User will only be available after logging in or being part of a Team.


<a name="v3.15.9"></a>
## [v3.15.9] - 2026-11-06
### Chore
- [4c3576ea9](https://github.com/quay/quay/commit/4c3576ea951f7a48ad4ddcc83f27c556e1048fcc): remove NODE_OPTIONS=--openssl-legacy-provider (rejected by Node.js 22) ([#7625](https://github.com/quay/quay/issues/7625))
- [80c8395b8](https://github.com/quay/quay/commit/80c8395b8c47ecd964d8dae968836ded2737d47e): remove python-unversioned-command (not available on RHEL 8) ([#7619](https://github.com/quay/quay/issues/7619))
- [32c8877bb](https://github.com/quay/quay/commit/32c8877bb5479151fbfce2d4eebbc4536e4127ce): add pushgateway git submodule for ART builds ([#7567](https://github.com/quay/quay/issues/7567))
### Fix
- [9b3a9fd0f](https://github.com/quay/quay/commit/9b3a9fd0f434d26e1d97afc5e5ff7ad05a866029): specify site packages path for extra CA certificates
### NO-ISSUE: Fix(Keyserver)
- [09c6c4232](https://github.com/quay/quay/commit/09c6c4232259a9604507df90d9e86a2286be0f7e): add validation to service key lifecycle operations
### PROJQUAY-12878: Fix(Cve)
- [60a2b7560](https://github.com/quay/quay/commit/60a2b75604aa2acc388bcdfcc08f45c179a92760): bump lxml to 6.1.3 for CVE-2026-49825 ([#7282](https://github.com/quay/quay/issues/7282))
### [Redhat-3.15] NO-ISSUE: Fix(Cve)
- [a963c4b16](https://github.com/quay/quay/commit/a963c4b16df2a74392e8dcd3af79af5d4008340e): bump compression to 1.8.2 ([#7316](https://github.com/quay/quay/issues/7316))
### [Redhat-3.15] PROJQUAY-12853: Fix(Cve)
- [32b6b448d](https://github.com/quay/quay/commit/32b6b448d2598d142d71983f90e167d1d4e05810): CVE-2026-54770 - bump WebOb ([#7092](https://github.com/quay/quay/issues/7092))
### [Redhat-3.15] PROJQUAY-12892: Fix(Cve): CVE-2026-59879
- [ef9d036d7](https://github.com/quay/quay/commit/ef9d036d7253d4bb888d0d53e674a3a590b48fd2): Bump immutable to 5.1.9 ([#7115](https://github.com/quay/quay/issues/7115))
### [Redhat-3.15] PROJQUAY-12923: Fix(Cve)
- [daf22b65a](https://github.com/quay/quay/commit/daf22b65ac6e0dde3d5f324d7e499c3e3c6960f9): CVE-2026-84375 - Bump js-yaml to 3.15.2/4.3.2 ([#7071](https://github.com/quay/quay/issues/7071))
### [Redhat-3.15] PROJQUAY-12994: Fix(Cve): CVE-2026-82417
- [ac2592efb](https://github.com/quay/quay/commit/ac2592efbad2a3a5e73ffe22516a4f4d27ab2cbf): Bump qs to 6.16.0 ([#7180](https://github.com/quay/quay/issues/7180))
### [Redhat-3.15] PROJQUAY-13348: Fix(Cve)
- [f0ca50e6d](https://github.com/quay/quay/commit/f0ca50e6d0cb9e39f61cece7fc3ca1ffe76955c4): bump source-map-js ([#7814](https://github.com/quay/quay/issues/7814))
### [Redhat-3.15] PROJQUAY-13435: Fix(Deps)
- [56df14139](https://github.com/quay/quay/commit/56df1413946b4150c0ea8c6531b5dbd810d4dd10): bump pypdf, urllib3 and other CVE pins ([#7614](https://github.com/quay/quay/issues/7614))
### [Redhat-3.15] PROJQUAY-13452: Fix(Cve)
- [6b2b40ea1](https://github.com/quay/quay/commit/6b2b40ea1692026e741a65d6a18e21cdb9af3463): CVE-2026-101918 - PyJWT ([#7599](https://github.com/quay/quay/issues/7599))
### [Redhat-3.15] PROJQUAY-13537: Fix(Deps)
- [d104d5cfa](https://github.com/quay/quay/commit/d104d5cfaf14a6b80b06dac177f29606d2fd58e8): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7629](https://github.com/quay/quay/issues/7629))
### [Redhat-3.15] PROJQUAY-13569: Fix(Deps)
- [cdc64034b](https://github.com/quay/quay/commit/cdc64034b07f81bf19981eaa58aab6bd441964fa): bump click to 8.3.3 ([#7655](https://github.com/quay/quay/issues/7655))
### [Redhat-3.15] PROJQUAY-13745
- [175d9450b](https://github.com/quay/quay/commit/175d9450bf5b64f1cfe2bd13bb76be788680e9c9): Fix for quay onboarding issue ([#7691](https://github.com/quay/quay/issues/7691))
### [Redhat-3.15] PROJQUAY-13828: Fix(Cve)
- [58c81eb33](https://github.com/quay/quay/commit/58c81eb33d447c902cbca31f30f154a01be352d6): CVE-2026-112390 - bump pillow ([#7893](https://github.com/quay/quay/issues/7893))
### [Redhat-3.15] PROJQUAY-14100: Fix(Deps)
- [131a6f4a6](https://github.com/quay/quay/commit/131a6f4a6859fb83a2fa652c4620fb5c1bdb4020): bump oauthlib to v4.0.0 ([#7923](https://github.com/quay/quay/issues/7923))
### Pull Requests
- Merge pull request [#48](https://github.com/quay/quay/issues/48) from Marcusk19/rosella-redhat-3.15
- Merge pull request [#38](https://github.com/quay/quay/issues/38) from Marcusk19/redhat-3.15-site-packages
- Merge pull request [#29](https://github.com/quay/quay/issues/29) from bcaton85/redhat-3.15-CVE-2026-110697


<a name="v3.15.8"></a>
## [v3.15.8] - 2026-08-31
### PROJQUAY-12218: Chore(Deps): Chore(Deps)
- [c7ec50bfc](https://github.com/quay/quay/commit/c7ec50bfc9fe57f1020b7fab0260a61eeac11f1c): override js-yaml to address CVE-2026-59869 ([#6676](https://github.com/quay/quay/issues/6676))
### PROJQUAY-12359: Fix(Mirroring)
- [c231476dd](https://github.com/quay/quay/commit/c231476dd780fec106e208fcd0a0b0eb8f295560): prevent SSRF in repository sources ([#6721](https://github.com/quay/quay/issues/6721))
### [Redhat-3.15] NO-ISSUE: Fix(Ci)
- [d3976134d](https://github.com/quay/quay/commit/d3976134dbf77549b78c65030169c663c521a662): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6705](https://github.com/quay/quay/issues/6705))
### [Redhat-3.15] PROJQUAY-12431: Fix(Api)
- [f40ab6ae3](https://github.com/quay/quay/commit/f40ab6ae32f4a3a0bf1805c34fb3c10b5f410a61): hide robot account tokens from global readonly superusers ([#6860](https://github.com/quay/quay/issues/6860))
### [Redhat-3.15] PROJQUAY-12462: Fix(Cve)
- [bab881616](https://github.com/quay/quay/commit/bab881616d3e7e7145282aefd3450b3b5be4302f): CVE-2026-69153 - postcss ([#6940](https://github.com/quay/quay/issues/6940))
### [Redhat-3.15] PROJQUAY-12472: Fix(Cve)
- [24f0f7e6b](https://github.com/quay/quay/commit/24f0f7e6ba8993873087e8e0ce2cbf017315aac2): CVE-2026-69152 - brace-expansion ([#6837](https://github.com/quay/quay/issues/6837))
### [Redhat-3.15] PROJQUAY-12478: Fix(Cve)
- [7346d13f0](https://github.com/quay/quay/commit/7346d13f0be385b2f5a17f4a5c71548294f571fb): CVE-2026-44705 - tmp ([#6866](https://github.com/quay/quay/issues/6866))
### [Redhat-3.15] PROJQUAY-12514: Deps
- [f00128196](https://github.com/quay/quay/commit/f001281967ddf813c70a5d3475bc8232fab8104f): Bump soupsieve to 2.8.4 ([#6880](https://github.com/quay/quay/issues/6880))
### [Redhat-3.15] PROJQUAY-12571: Deps
- [101c10dec](https://github.com/quay/quay/commit/101c10dec987fa786c65bb3e5e2384da41c3bb89): Bump nanoid to 3.3.12 ([#6928](https://github.com/quay/quay/issues/6928))
### [Redhat-3.15] PROJQUAY-12584: Fix(Cve)
- [aa2e627a4](https://github.com/quay/quay/commit/aa2e627a4ef8008e3901c0104dbcef20c8b86b4f): CVE-2026-73089 - bump browserslist ([#6966](https://github.com/quay/quay/issues/6966))
### [Redhat-3.15] PROJQUAY-12585: Fix(Cve)
- [7a0b60a03](https://github.com/quay/quay/commit/7a0b60a038a2429e02e90f0f2d4d727ea71763c3): CVE-2026-56852 - x/text bump ([#6849](https://github.com/quay/quay/issues/6849))
### [Redhat-3.15] PROJQUAY-12736: Fix(Cve)
- [eae808b51](https://github.com/quay/quay/commit/eae808b513a21ca47625bb823fe681aa74538fb8): CVE-2026-67320 - bump axios to 1.19.0 ([#6923](https://github.com/quay/quay/issues/6923))

<a name="v3.15.7"></a>
## [v3.15.7] - 2026-07-31
### PROJQUAY-12124: Chore(Deps)
- [677025ffa](https://github.com/quay/quay/commit/677025ffa3abe095772ae39dfc0ca84067643f2d): override brace-expansion to address CVE-2026-13149 ([#6653](https://github.com/quay/quay/issues/6653))
### [Redhat-3.15] PROJQUAY-12115: Fix(Cve)
- [0efec40fd](https://github.com/quay/quay/commit/0efec40fd85c12afea475f78387f6fed32ee9d76): CVE-2026-45822 - decode-uri-component ([#6393](https://github.com/quay/quay/issues/6393))
### [Redhat-3.15] PROJQUAY-12274: Chore(Deps)
- [13d37c992](https://github.com/quay/quay/commit/13d37c9926915099e91365d4bd3781857385830b): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59885 ([#6594](https://github.com/quay/quay/issues/6594))
### [Redhat-3.15] PROJQUAY-12330: Chore(Deps)
- [5a5dc486e](https://github.com/quay/quay/commit/5a5dc486e69308c712452efe3bed4ee259fe33af): Bump pillow to 12.3.0 ([#6622](https://github.com/quay/quay/issues/6622))
### [Redhat-3.15] PROJQUAY-9998: Feat(Secscan)
- [b7e23c7e6](https://github.com/quay/quay/commit/b7e23c7e60ba6b6c08756ad71bd705b883098b56): add retry limiting via metadata_json for v1 and v2 scanners ([#6577](https://github.com/quay/quay/issues/6577)) ([#6644](https://github.com/quay/quay/issues/6644))
- [171136d92](https://github.com/quay/quay/commit/171136d9268d90137c19a6996b9f13c0dbe48aae): exhausted read ([#6638](https://github.com/quay/quay/issues/6638))

<a name="v3.15.6"></a>
## [v3.15.6] - 2026-07-21
### NO-ISSUE: Chore
- [1badb0cdf](https://github.com/quay/quay/commit/1badb0cdf1bfcc91d8cf34f29795d9b714e34d24): v3.15.6 Changelog Bump ([#6384](https://github.com/quay/quay/issues/6384))
### PROJQUAY-11675: Fix(Cve)
- [d26c34982](https://github.com/quay/quay/commit/d26c349826c41b483ec35fd698413a9f307f1336): CVE-2026-48526 - PyJWT [redhat-3.15] ([#6130](https://github.com/quay/quay/issues/6130))
### PROJQUAY-11713: Deps
- [dc060b919](https://github.com/quay/quay/commit/dc060b919244ef8392c069bb54ab1ffbe3540edf): Bump golang.org/x/net to version 0.55.0 ([#6333](https://github.com/quay/quay/issues/6333))
### [Redhat-3.15] NO-ISSUE: Chore(Config-Tool)
- [a589aeb99](https://github.com/quay/quay/commit/a589aeb99f0c58f36d3a7be7498c52031cc960ee): update Go base image to 1… ([#6251](https://github.com/quay/quay/issues/6251))
### [Redhat-3.15] NO-ISSUE: Ci
- [c06abf80c](https://github.com/quay/quay/commit/c06abf80c97f867bea3063b93b04849cd40af8a6): move vpc sg rule cleanup to dedicated workflow job ([#6208](https://github.com/quay/quay/issues/6208))
### [Redhat-3.15] PROJQUAY-10892: Fix(Proxy)
- [eb0690fb8](https://github.com/quay/quay/commit/eb0690fb841491bf8a5ac2014ddfb6f5745ab62c): prevent SSRF in proxy cache upstream registry configuration ([#6416](https://github.com/quay/quay/issues/6416))
### [Redhat-3.15] PROJQUAY-11596: Fix(Cve)
- [081e4f4e0](https://github.com/quay/quay/commit/081e4f4e0f0604ff657b64e19b7accd893ede36a): CVE-2026-44432 - urllib3 ([#6132](https://github.com/quay/quay/issues/6132))
### [Redhat-3.15] PROJQUAY-11712: Chore(Deps)
- [17ee5708d](https://github.com/quay/quay/commit/17ee5708df0cd76e3b4e53cdcc76b7cad6c607bc): update go version to 1.25.0 ([#6308](https://github.com/quay/quay/issues/6308))
### [Redhat-3.15] PROJQUAY-11719: Fix(Cve)
- [251df801e](https://github.com/quay/quay/commit/251df801eae4929faa9245a7956fe02db89b3279): CVE-2026-10143 - kafka-python bump ([#6195](https://github.com/quay/quay/issues/6195))
### [Redhat-3.15] PROJQUAY-11734: Fix(Cve)
- [db1d55937](https://github.com/quay/quay/commit/db1d55937ec140083d224fcb22426e66fcb80b16): CVE-2026-9277 - shell-quote ([#6184](https://github.com/quay/quay/issues/6184))
### [Redhat-3.15] PROJQUAY-11770: Chore(Web)
- [530a8fd20](https://github.com/quay/quay/commit/530a8fd20c110ac42740fcdbb419e3ecb48be1d3): bump axios to 1.16.1 ([#6175](https://github.com/quay/quay/issues/6175))
### [Redhat-3.15] PROJQUAY-11873: Fix(Cve)
- [c6afb1d52](https://github.com/quay/quay/commit/c6afb1d526e90d01248fa418c9af5ba5ea977d88): CVE-2026-12143 - form-data ([#6281](https://github.com/quay/quay/issues/6281))
### [Redhat-3.15] PROJQUAY-11959: Deps
- [5eb8f4b8e](https://github.com/quay/quay/commit/5eb8f4b8ece63778cb463614854af96dbbfde4a1): bump sanitize-html to 2.17.5 ([#6366](https://github.com/quay/quay/issues/6366))
### [Redhat-3.15] PROJQUAY-9369: Fix
- [d91500245](https://github.com/quay/quay/commit/d9150024590145f711378ed4df0f542abc5664de): Trigger Clair rescan after proxy cache completes blob downloads ([#5435](https://github.com/quay/quay/issues/5435))

<a name="v3.15.5"></a>
## [v3.15.5] - 2026-06-07
### PROJQUAY-11015: Deps
- [e8457c8ac](https://github.com/quay/quay/commit/e8457c8ac78d8f7d50785200aa21b9511c77454e): Bump pgx to v5 [quay-3.15] ([#5703](https://github.com/quay/quay/issues/5703))
### PROJQUAY-11231: Deps
- [91a6adb62](https://github.com/quay/quay/commit/91a6adb6289e4a8aeff36da2341a7b7de77a1cb1): Bump go-jose to v4.1.4 [redhat-3.15] ([#5874](https://github.com/quay/quay/issues/5874))
### PROJQUAY-11343: Chore(Deps)
- [ecef44380](https://github.com/quay/quay/commit/ecef443800cb7faa68e7fc8a678beb93b3bf315d): bump pillow and follow-redirects [redhat-3.15] ([#5972](https://github.com/quay/quay/issues/5972))
### [Redhat-3.15] PROJQUAY-10845: Secscan
- [ab0d1d8dc](https://github.com/quay/quay/commit/ab0d1d8dc5f9a004a248c84fa3b8a1bc7974ef3d): Skip sending artifact images for scanning ([#5329](https://github.com/quay/quay/issues/5329))
### [Redhat-3.15] PROJQUAY-10988: Deps
- [c0e7b2ebb](https://github.com/quay/quay/commit/c0e7b2ebb291829410362d7bc43190fd02b15ea9): updated pyOpenSSL to 26.0.0 ([#5711](https://github.com/quay/quay/issues/5711))
### [Redhat-3.15] PROJQUAY-11085: Deps
- [aaab576d6](https://github.com/quay/quay/commit/aaab576d6c467901a905dec3698f1b0d4411f55c): updated immutable version to 5.1.5 ([#5640](https://github.com/quay/quay/issues/5640))
### [Redhat-3.15] PROJQUAY-11190: Fix(Data)
- [2e6907fa8](https://github.com/quay/quay/commit/2e6907fa89b9e6fb0af1a99d4828b6d7391668e1): prevent RCE via unsafe pickle deserialization ([#6001](https://github.com/quay/quay/issues/6001))
### [Redhat-3.15] PROJQUAY-11211
- [323e2d6a7](https://github.com/quay/quay/commit/323e2d6a78b0c2ee419ac14153e7a63f6f10494a): fix CVE-2026-29074 ([#5757](https://github.com/quay/quay/issues/5757))
### [Redhat-3.15] PROJQUAY-11284: Chore(Web)
- [471805e31](https://github.com/quay/quay/commit/471805e310f0374a9c716099fd7cea40efa1c17a): bump axios to 1.15.0 ([#5950](https://github.com/quay/quay/issues/5950))
### [Redhat-3.15] PROJQUAY-11348: Fix(Config-Tool)
- [9f43d8f7c](https://github.com/quay/quay/commit/9f43d8f7c6bca420133e72715d35c6d4ba9cf07c): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5784](https://github.com/quay/quay/issues/5784))
### [Redhat-3.15] PROJQUAY-11473: Chore(Web)
- [0327e9afc](https://github.com/quay/quay/commit/0327e9afc581764755e9d0f61c14c3ec046c0278): remove es5-ext transitive dependency ([#5900](https://github.com/quay/quay/issues/5900))
### [Redhat-3.15] PROJQUAY-11491: Chore(Web)
- [11da64c6d](https://github.com/quay/quay/commit/11da64c6d0f9d430cbe6938aaa86bc8afee1e8d4): bump axios to 1.15.2 ([#6023](https://github.com/quay/quay/issues/6023))
### [Redhat-3.15] PROJQUAY-11511: Chore(Deps)
- [ea8e4c6ab](https://github.com/quay/quay/commit/ea8e4c6ab809ba5726478d28d814248aaf5d7895): Bump cryptography to version 46.0.7 ([#5986](https://github.com/quay/quay/issues/5986))
### [Redhat-3.16] PROJQUAY-11416: Fix(Security)
- [c6cabf1bc](https://github.com/quay/quay/commit/c6cabf1bc7cbef9a702d821fe76b4eb179d7a7c7): CVE-2026-33894 ([#5920](https://github.com/quay/quay/issues/5920))

<a name="v3.15.4"></a>
## [v3.15.4] - 2026-04-02
### PROJQUAY-10609: [Redhat-3.15] Fix(Storage)
- [1636d6a4d](https://github.com/quay/quay/commit/1636d6a4d258ec977a639473bbb68704a3e5b825): fall back to pure-Python rsa for CloudFront signing ([#5124](https://github.com/quay/quay/issues/5124))
### PROJQUAY-10806: Fix
- [530cc63b4](https://github.com/quay/quay/commit/530cc63b4929ea086a4e9a394b67e4623f7d9843): add callback URL validation to export action logs ([#5669](https://github.com/quay/quay/issues/5669))
### PROJQUAY-10998: Chore
- [9ff8b2c0b](https://github.com/quay/quay/commit/9ff8b2c0b529c2a52c0a4045401bf6daad7e0d37): fix CVE-2026-30922 in pyasn1 ([#5554](https://github.com/quay/quay/issues/5554))
### [Redhat-3.15] Chore
- [c8bc3e69f](https://github.com/quay/quay/commit/c8bc3e69f6e722551ad5f71a6f76410f195abf5f): disable supervisord logfile writing ([#5087](https://github.com/quay/quay/issues/5087))
- [db344b253](https://github.com/quay/quay/commit/db344b25346d2d1f7718a78e07835ecdbee322b1): work around tox-docker gateway IP detection failure ([#5067](https://github.com/quay/quay/issues/5067))
### [Redhat-3.15] Deps
- [2a9abc46e](https://github.com/quay/quay/commit/2a9abc46e9e315ee620f60a61426a3c43d02cc04): upgrade of PyJWT to 2.12.0 (PROJQUAY-10914) ([#5617](https://github.com/quay/quay/issues/5617))
- [c5e82c463](https://github.com/quay/quay/commit/c5e82c4638ceeb2ad5c8811948fdae2898a12fdd): upgrade of PyJWT to 2.12.0 (PROJQUAY-10914) ([#5567](https://github.com/quay/quay/issues/5567))
- [308be216b](https://github.com/quay/quay/commit/308be216b82220269bd31a59ef3869e5756993dd): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11062) ([#5557](https://github.com/quay/quay/issues/5557))
- [731627180](https://github.com/quay/quay/commit/7316271804c99660840fd021fa14f88e9364077c): upgrade of cryptography from 44.0.1 to 46.0.5 (PROJQUAY-10532) ([#5099](https://github.com/quay/quay/issues/5099))
- [b2f288e23](https://github.com/quay/quay/commit/b2f288e23aee7606d0d3e9a99ec555ccc273a5a3): Updated the react-router version to 7.13.0 (PROJQUAY-10238)  ([#4978](https://github.com/quay/quay/issues/4978))
### [Redhat-3.15] Fix
- [9f99aedb6](https://github.com/quay/quay/commit/9f99aedb67bcb7d28959c27a679e8f4dbe3651a1): Fix potential health check connection poisoning (PROJQUAY-10526) ([#5036](https://github.com/quay/quay/issues/5036))
- [d17d0a5b5](https://github.com/quay/quay/commit/d17d0a5b54dfcc0b0c0992a75b58e83a816b79be): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5037](https://github.com/quay/quay/issues/5037))
### [Redhat-3.15] Fix(Api)
- [015f389aa](https://github.com/quay/quay/commit/015f389aa333793c1cb438c04d39122a33c0bc2f): use usermanager for superuser check in org creation (PROJQUAY-9696) ([#4990](https://github.com/quay/quay/issues/4990))
### [Redhat-3.15] Fix(Ci)
- [c782c6a3c](https://github.com/quay/quay/commit/c782c6a3cda29fc08587f47732a94d6d9b8a8d34): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5047](https://github.com/quay/quay/issues/5047))
### [Redhat-3.15] Fix(Data)
- [7bc68bd51](https://github.com/quay/quay/commit/7bc68bd51d546c3d293d25544966c917716d6e6b): apply org_filter in get_org_wide_permissions() (PROJQUAY-0000) ([#4997](https://github.com/quay/quay/issues/4997))
### [Redhat-3.15] NO-ISSUE: Chore(Ci)
- [736976ae2](https://github.com/quay/quay/commit/736976ae29b884e164a9082262249fa5c04d8473): allow branch prefix for cherrypicks ([#5148](https://github.com/quay/quay/issues/5148))
### [Redhat-3.15] NO-ISSUE: Ci(Lint)
- [86fde9dbf](https://github.com/quay/quay/commit/86fde9dbfe383f944d96be7bac3fd372d9f2bc07): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5145](https://github.com/quay/quay/issues/5145))
### [Redhat-3.15] NO-ISSUE: Fix(Ci)
- [5695cbd6b](https://github.com/quay/quay/commit/5695cbd6ba035361bfe10ee7849af15a2903b388): Update requirements-build.txt ([#5236](https://github.com/quay/quay/issues/5236))
### [Redhat-3.15] PROJQUAY-10419: Deps
- [95411b4ea](https://github.com/quay/quay/commit/95411b4ea978c03439e26511a5bd0f701014f80f): Update lodash to version 4.17.23 ([#5166](https://github.com/quay/quay/issues/5166))
### [Redhat-3.15] PROJQUAY-10506: Deps
- [3ba346c7a](https://github.com/quay/quay/commit/3ba346c7a6135b2f2d73122353ef8bd0ef3dd0a2): upgrade of Authlib to 1.6.6  ([#5299](https://github.com/quay/quay/issues/5299))
### [Redhat-3.15] PROJQUAY-10543: Deps
- [8bcf07cd1](https://github.com/quay/quay/commit/8bcf07cd1bdb38e9e0efb88d7afd217d24c68a3e): updated axios version to 1.13.5 ([#5178](https://github.com/quay/quay/issues/5178))
### [Redhat-3.15] PROJQUAY-10550: Chore(Deps)
- [add971013](https://github.com/quay/quay/commit/add9710132075395f0cc2841e590e88d4c66d4d3): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5177](https://github.com/quay/quay/issues/5177))
### [Redhat-3.15] PROJQUAY-10651: Deps
- [b567d9f2b](https://github.com/quay/quay/commit/b567d9f2b14dfaa957dd9f725c8a2a7df60e12ad): upgrade of minimatch to 3.1.5 ([#5221](https://github.com/quay/quay/issues/5221))
### [Redhat-3.15] PROJQUAY-10682: Chore(Deps)
- [e79100ec3](https://github.com/quay/quay/commit/e79100ec3a68da47dbfb75580d249d11a99d73f0): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5267](https://github.com/quay/quay/issues/5267))
### [Redhat-3.15] PROJQUAY-10854: Deps
- [157686bf4](https://github.com/quay/quay/commit/157686bf46b00ba6496a0c9d2e81963e5074caee): upgrade of Authlib to 1.6.7 ([#5333](https://github.com/quay/quay/issues/5333))
### [Redhat-3.15] PROJQUAY-10946: Chore(Deps)
- [69c418eae](https://github.com/quay/quay/commit/69c418eaeeb371e0619c336bdc59d32f80a0229d): bump authlib from 1.6.7 to 1.6.9 ([#5428](https://github.com/quay/quay/issues/5428))
### [Redhat-3.15] PROJQUAY-1920: Fix(Config-Tool)
- [e9089e8c7](https://github.com/quay/quay/commit/e9089e8c77551c18d3210bd71ea8f8c874d19d93): use dynamic redirect URL for OIDC validation ([#5139](https://github.com/quay/quay/issues/5139))

<a name="v3.15.3"></a>
## [v3.15.3] - 2026-01-28
### Deps
- [28c5a382d](https://github.com/quay/quay/commit/28c5a382dba3d4d807b63a2f7ce23e292ebbcb5c): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10362) ([#4961](https://github.com/quay/quay/issues/4961))
- [2063a4570](https://github.com/quay/quay/commit/2063a4570eba5d3e2f0460bc8d3f804c7c15cd82): upgrade of qs to 6.14.1 (PROJQUAY-10103) ([#4911](https://github.com/quay/quay/issues/4911))
- [d229c8cef](https://github.com/quay/quay/commit/d229c8cef7010c251bcfdbf5db1e4d5deb149654): Update trove-classifiers to 2025.9.11.17 (PROJQUAY-10085) ([#4900](https://github.com/quay/quay/issues/4900))
- [0f7396bd3](https://github.com/quay/quay/commit/0f7396bd33e59d4131ede673f5475bf6a1f3d1ed): Update setuptools-scm to 9.2.0 (PROJQUAY-10085) ([#4890](https://github.com/quay/quay/issues/4890))
- [9907f1a49](https://github.com/quay/quay/commit/9907f1a4918d4dcc0018f38a04b4269b721162ab): updated node-forge version to 1.3.2 (PROJQUAY-9980) ([#4805](https://github.com/quay/quay/issues/4805))
- [d1db56a93](https://github.com/quay/quay/commit/d1db56a93fed48055e05ad6c6ff79b3b39376a99): updated jws package to 4.0.1 (PROJQUAY-10153) ([#4818](https://github.com/quay/quay/issues/4818))
- [5ce36b9cf](https://github.com/quay/quay/commit/5ce36b9cf4a8b2f2b4e854252c78a9e82ce1b376): updated axios version to 1.12.0 (PROJQUAY-9781) ([#4518](https://github.com/quay/quay/issues/4518))
### [Redhat-3.15] Bug
- [fc939a840](https://github.com/quay/quay/commit/fc939a840a8849f05a16253564b7fa15eb612411): Add configurable timeout to Splunk HEC requests (PROJQUAY-9375) ([#4249](https://github.com/quay/quay/issues/4249))
### [Redhat-3.15] Chore
- [f570d5702](https://github.com/quay/quay/commit/f570d5702b1c2ad5a541302a6047cda948e319a8): bump mypy python_version to 3.12 ([#4841](https://github.com/quay/quay/issues/4841))
- [bd2a6cb25](https://github.com/quay/quay/commit/bd2a6cb259605094c96b13da94ff422a3213b7f8): set popperProps for leaking dropdowns ([#4391](https://github.com/quay/quay/issues/4391))
### [Redhat-3.15] Chore(Deps)
- [39ea7704f](https://github.com/quay/quay/commit/39ea7704f62992f79fe151a4baf20a467b4d7760): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10010) ([#4825](https://github.com/quay/quay/issues/4825))
### [Redhat-3.15] Ci
- [38be3de66](https://github.com/quay/quay/commit/38be3de66ecf45f7e2c0d027920e78ac42243316): fix log archiving for cypress tests (PROJQUAY-9535) ([#4347](https://github.com/quay/quay/issues/4347))
### [Redhat-3.15] Deps
- [cdaa15409](https://github.com/quay/quay/commit/cdaa15409f35c8a3c3f241ab0a45228844acd3df): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4887](https://github.com/quay/quay/issues/4887))
- [d0b8d055e](https://github.com/quay/quay/commit/d0b8d055e91d918ef5f31c579daa8f9e25ee3ca5): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4874](https://github.com/quay/quay/issues/4874))
- [9f6988e92](https://github.com/quay/quay/commit/9f6988e928fe7a8a332191ae87a55c57b31ae0d0): update Authlib to version 1.6.5 (PROJQUAY-9442) ([#4515](https://github.com/quay/quay/issues/4515))
### [Redhat-3.15] Feat(Ui)
- [c1c6750a3](https://github.com/quay/quay/commit/c1c6750a3bec50ea2c01daed8496bc799faf64a6): add manifest layers tab to tag details (PROJQUAY-9269) ([#4373](https://github.com/quay/quay/issues/4373))
- [6ae6c963e](https://github.com/quay/quay/commit/6ae6c963eaf5a6ec73f8f774031e577e8625432b): display customized REGISTRY_TITLE (PROJQUAY-9525) ([#4361](https://github.com/quay/quay/issues/4361))
### [Redhat-3.15] Fix(Data)
- [3331ed5d3](https://github.com/quay/quay/commit/3331ed5d386242637d2d70986c73dd1a61dae040): set expiry on manifest list tags for existing manifests (PROJQUAY-7245) ([#4912](https://github.com/quay/quay/issues/4912))
### [Redhat-3.15] Fix(Ui)
- [0334a264f](https://github.com/quay/quay/commit/0334a264f2afdae0f16a96c5b981bf1ad4d3a82c): Remove local dev test configs (PROJQUAY-9774) ([#4786](https://github.com/quay/quay/issues/4786))
### [Redhat-3.15] Fix(Web)
- [b79bf0f9e](https://github.com/quay/quay/commit/b79bf0f9ed0b2e61bf9791266c3e4919538063d8): enable Red Hat Quay Notification in new UI (PROJQUAY-9020) ([#4394](https://github.com/quay/quay/issues/4394))
### [Redhat-3.15] Nginx
- [8f06bb273](https://github.com/quay/quay/commit/8f06bb273497cdeb8dfa35a62c5d5c18ac7cd9b8): upgrading to 1.24 and removing server version (PROJQUAY-9060) ([#4898](https://github.com/quay/quay/issues/4898))
### [Redhat-3.15] Notifications
- [590b1511d](https://github.com/quay/quay/commit/590b1511d3e1d0a1040059f2193a95d6bcf31b7a): Support slash in repository names (PROJQUAY-7538) ([#4424](https://github.com/quay/quay/issues/4424))
### [Redhat-3.15] Proxy
- [17313c6e5](https://github.com/quay/quay/commit/17313c6e5b1edfda77d3ac314d3d7bab51c6a7af): Drop error 403 token requests for anonymous pulls (PROJQUAY-9012) ([#4449](https://github.com/quay/quay/issues/4449))
### [Redhat-3.15] Ui
- [8710e7bdd](https://github.com/quay/quay/commit/8710e7bdd13ff62a4253aa4f42cbb302468616be): Add column sorting to all tables in UI (PROJQUAY-9271) ([#4319](https://github.com/quay/quay/issues/4319))
- [f0d4755f6](https://github.com/quay/quay/commit/f0d4755f6d6cfed4655a018033f3f45c47ec0f13): fix Popper positioning in FilterInput advanced search (PROJQUAY-9272) ([#4368](https://github.com/quay/quay/issues/4368))
- [af91487dc](https://github.com/quay/quay/commit/af91487dca3d2660c209f5cd0e4ea857758e355e): mark regex search test as skipped (PROJQUAY-9272) ([#4345](https://github.com/quay/quay/issues/4345))
- [9002eb818](https://github.com/quay/quay/commit/9002eb81898447cbc0379c0ac9fd72cf2ee35b4e): show custom REGISTRY_TITLE on login page (PROJQUAY-9522) ([#4335](https://github.com/quay/quay/issues/4335))
- [2ad79ee2d](https://github.com/quay/quay/commit/2ad79ee2dcba54f9ec6813498dfa8099c58a4c7d): Add OAuth applications to UI (PROJQUAY-7737) ([#4278](https://github.com/quay/quay/issues/4278))
### [Redhat-3.15] Web
- [56a378d72](https://github.com/quay/quay/commit/56a378d7255f4334cd6d630a50e1621fadba4da9): consolidate organization hooks and fix cache invalidation (PROJQUAY-9513) ([#4327](https://github.com/quay/quay/issues/4327))
- [48474af98](https://github.com/quay/quay/commit/48474af98cbcea991f3e075755fd32e349361f93): make team name clickable in Teams View (PROJQUAY-9512) ([#4326](https://github.com/quay/quay/issues/4326))
### [Redhat-3.15] Workers(Quotaregistrysize)
- [f01d0cb97](https://github.com/quay/quay/commit/f01d0cb978537eb57f59ba208a949d4a84886e6a): fixed wrong condition to run quotasizeworker from PROJQUAY-8086 (PROJQUAY-9460) ([#4314](https://github.com/quay/quay/issues/4314))
- [181b52918](https://github.com/quay/quay/commit/181b52918fe38930093376c2dbb1d66d71b62644): added to run quotasizeworker when SUPERUSERS are retrieved from LDAP (PROJQUAY-8086) ([#4282](https://github.com/quay/quay/issues/4282))

<a name="v3.15.2"></a>
## [v3.15.2] - 2025-09-02
### Deps
- [0ae79362e](https://github.com/quay/quay/commit/0ae79362ea81901d056c4e2cbd8bfb361079a360): upgrading crypto and azure config-tool packages (PROJQUAY-9159) ([#4185](https://github.com/quay/quay/issues/4185))
### [Redhat-3.15] Db
- [007f7aa7c](https://github.com/quay/quay/commit/007f7aa7ca73509f6115adcb5e6ad7a6ada76494): enable WAL mode and other PRAGMA stmts for SQLite to avoid db locking during concurrent writes (PROJQUAY-8758) ([#4209](https://github.com/quay/quay/issues/4209))
### [Redhat-3.15] Deps
- [f879ca548](https://github.com/quay/quay/commit/f879ca54890c3b6a0f1b1dd5fafbb3f257bf8e48): update cipher-base to version 1.0.6 (PROJQUAY-9333) ([#4215](https://github.com/quay/quay/issues/4215))
### [Redhat-3.15] Ldap
- [b62d25c9b](https://github.com/quay/quay/commit/b62d25c9be8577440506c428ffcee6857edda825): Get federated login identifier and use that when checking user privileges in FederatedUserManager (PROJQUAY-8879) (PROJQUAY-5880) ([#4181](https://github.com/quay/quay/issues/4181))
### [Redhat-3.15] Proxy
- [475dac7dd](https://github.com/quay/quay/commit/475dac7ddd31a1875d941e1a6239f978e0346640): fix err on pulls from public repos if anonymous (PROJQUAY-9346) ([#4230](https://github.com/quay/quay/issues/4230))
### [Redhat-3.15] Quota
- [c6110a148](https://github.com/quay/quay/commit/c6110a14804951bad39567f49e4fb123bd0fba88): only create notification if one doesn't already exist (PROJQUAY-8857) ([#4236](https://github.com/quay/quay/issues/4236))
### [Redhat-3.15] Ui
- [28499a8b4](https://github.com/quay/quay/commit/28499a8b4b98cecff3f1c42e5c3a9d1e4c1190ba): conditionally rendering site unavailable message (PROJQUAY-7270) ([#4203](https://github.com/quay/quay/issues/4203))
### [Redhat3.15] Deps
- [3f034c7e1](https://github.com/quay/quay/commit/3f034c7e18172d4660ea0c04f9d28cd49bbd5dfb): update sha.js to 2.4.12(PROJQUAY-9332) ([#4218](https://github.com/quay/quay/issues/4218))

<a name="v3.15.1"></a>
## [v3.15.1] - 2025-07-30
### Ui
- [2b93de872](https://github.com/quay/quay/commit/2b93de87288174ff4de059411aa5bc43f1f24c2c): enabling modelcard by default (PROJQUAY-9059) ([#4142](https://github.com/quay/quay/issues/4142))
### [Redhat-3.15] Alembic
- [2677f12df](https://github.com/quay/quay/commit/2677f12df2267790bd4bfca1ce380429e92e9b11): Install certs during alembic migrations (PROJQUAY-9135) ([#4128](https://github.com/quay/quay/issues/4128))
### [Redhat-3.15] Api
- [9b98b460b](https://github.com/quay/quay/commit/9b98b460b2d75ae1a76d53c9b1d094f81ad14e37): add missing read permissions for readonly superuser (PROJQUAY-9156) ([#4138](https://github.com/quay/quay/issues/4138))
### [Redhat-3.15] Deps
- [2d1d7962f](https://github.com/quay/quay/commit/2d1d7962fd6143ef5760d1a67ed2335439c27a92): updating cryptography (PROJQUAY-9008) ([#4156](https://github.com/quay/quay/issues/4156))
### [Redhat-3.15] Federationuser(Ldap)
- [a0c1f7b7e](https://github.com/quay/quay/commit/a0c1f7b7e9adab2a128423780c0e2b9853661e21): avoid doing LDAP lookups for Robot accounts (PROJQUAY-5137) ([#4145](https://github.com/quay/quay/issues/4145))
### [Redhat-3.15] Proxycache
- [c92ec3e89](https://github.com/quay/quay/commit/c92ec3e894379af1593560f4be08654278a5e8da): include hidden manifests when querying for child manifests on tag creation (PROJQUAY-8536) ([#4101](https://github.com/quay/quay/issues/4101))
### [Redhat-3.15] Ui
- [cf2518f66](https://github.com/quay/quay/commit/cf2518f6692016740c2e5305204d97032b864fef): Add Mirroring to ui (PROJQUAY-8886) ([#4129](https://github.com/quay/quay/issues/4129))
### BREAKING CHANGE

LDAP lookup of robot accounts in the UI for granting permission has been dropped in context of permissions granting. This impacts Users from LDAP if they have not logged in to Quay already (pre provisioning) as a Federation User will only be available after logging in or being part of a Team.


<a name="v3.15.0"></a>
## [v3.15.0] - 2025-07-16
### Api
- [888bf2eab](https://github.com/quay/quay/commit/888bf2eabb1e8bc627e0027b2ed1e537f6f22e09): looking up layer by artifact type (PROJQUAY-8644) ([#3701](https://github.com/quay/quay/issues/3701))
### App
- [82ad876b8](https://github.com/quay/quay/commit/82ad876b86ab9d300b7a2ea6b73fb539ab59e066): Alert user if TESTING is not properly set (PROJQUAY-8123) ([#3343](https://github.com/quay/quay/issues/3343))
### Billing
- [6720be4b8](https://github.com/quay/quay/commit/6720be4b8c6722fe44ab0c7a56d0bce20a688118): stop modifying subscription list that is being iterated over (PROJQUAY-8712) ([#3725](https://github.com/quay/quay/issues/3725))
### Bug
- [1c70c960b](https://github.com/quay/quay/commit/1c70c960b488935a3f944d1c517e85156bc7f34a): make changes to taghistory page to accept manually entered date (PROJQUAY-8633) ([#3752](https://github.com/quay/quay/issues/3752))
- [f0c153fab](https://github.com/quay/quay/commit/f0c153fab5820d674ec40628bd5a718908ab8075): Adding allow hidden flag while looking up for manifests (PROJQUAY-8536) ([#3722](https://github.com/quay/quay/issues/3722))
- [0ce3fc271](https://github.com/quay/quay/commit/0ce3fc27166e7335c7c2e8d42e452cb1d9654431): Fix security url template variable (PROJQUAY-8650) ([#3707](https://github.com/quay/quay/issues/3707))
### Build
- [25af1d271](https://github.com/quay/quay/commit/25af1d27156b33ee7270712f3d4d5e697c3fb7ed): updating hack script for gathering python dependencies on konflux (PROJQUAY-8804) ([#3950](https://github.com/quay/quay/issues/3950))
- [21bec82c8](https://github.com/quay/quay/commit/21bec82c80905954926ba10d92758536809f4527): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3954](https://github.com/quay/quay/issues/3954))
- [723102e64](https://github.com/quay/quay/commit/723102e641d794346882bb015f194aec92cfd993): move quay to python 3.12 (PROJQUAY-8800) ([#3780](https://github.com/quay/quay/issues/3780))
- [e395957d7](https://github.com/quay/quay/commit/e395957d7252f3ddcc291e45d0c7ac94aa1281f5): rpm lock for konflux builds (PROJQUAY-8930) ([#3888](https://github.com/quay/quay/issues/3888))
- [f99b7fb0d](https://github.com/quay/quay/commit/f99b7fb0d046261d719505d834ee4048a124e2fd): add artifacts lockfile (PROJQUAY-8931) ([#3889](https://github.com/quay/quay/issues/3889))
### Chore
- [88221a65d](https://github.com/quay/quay/commit/88221a65d97a87854f73cbdceaf93d59e019e1ef): reconciler lock match frequency (PROJQUAY-8933) ([#3965](https://github.com/quay/quay/issues/3965))
- [c874086e0](https://github.com/quay/quay/commit/c874086e063aba976e75f23c2d280b398caacee9): add systemName parameter to subscription create call (PROJQUAY-0000) ([#3955](https://github.com/quay/quay/issues/3955))
- [3e165571d](https://github.com/quay/quay/commit/3e165571dd7f520eb5662b5087c9ca12eb59bed9): update moment version in cdn (PROJQUAY-8781) ([#3766](https://github.com/quay/quay/issues/3766))
- [2fd0188f9](https://github.com/quay/quay/commit/2fd0188f9ce1500290ddb040be7ac5db4455ede1): move github runners to ubuntu-22.04 ([#3783](https://github.com/quay/quay/issues/3783))
- [91386aeea](https://github.com/quay/quay/commit/91386aeeadc984aa3b2e95d31074ad55c3446195): add test case for PROJQUAY-8712 (PROJQUAY-8712) ([#3728](https://github.com/quay/quay/issues/3728))
- [4cbe0a002](https://github.com/quay/quay/commit/4cbe0a002d8a40845a5656b51347b469afdf7d7a): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3706](https://github.com/quay/quay/issues/3706))
### Ci
- [f82780829](https://github.com/quay/quay/commit/f82780829fa34993b3813d840be4494ba782d078): updating release pipeline to generate correct changelog ([#3973](https://github.com/quay/quay/issues/3973))
- [3e45ca107](https://github.com/quay/quay/commit/3e45ca10736a66fadf5479553473d61a1cdfd070): getting full commit history and adding additional logging ([#3972](https://github.com/quay/quay/issues/3972))
- [6f51eae28](https://github.com/quay/quay/commit/6f51eae2826636086aac4285af450222e345f6f0): configuring user ([#3971](https://github.com/quay/quay/issues/3971))
- [b10afac75](https://github.com/quay/quay/commit/b10afac75ae0ad754d62044e7e0e7df3f0c7cb7c): adding git fetch to sync branches ci job ([#3970](https://github.com/quay/quay/issues/3970))
- [4f3f2b5bb](https://github.com/quay/quay/commit/4f3f2b5bb5925cf404347ac3802220347c5aaa8f): adding branch sync job ([#3969](https://github.com/quay/quay/issues/3969))
### Config
- [f3edf9603](https://github.com/quay/quay/commit/f3edf9603008d0ebdfac06458d367682a8ea1696): Add feature flag for user events (PROJQUAY-8839) ([#3830](https://github.com/quay/quay/issues/3830))
### Cve
- [92cc27f16](https://github.com/quay/quay/commit/92cc27f163428f4c70aa7a4bfd1a7a1a1c270d44): bumping cross-spawn to 6.0.6 and 7.0.6 (PROJQUAY-8210) ([#3932](https://github.com/quay/quay/issues/3932))
### Dashboard
- [5839b5f84](https://github.com/quay/quay/commit/5839b5f84fb2829e1a5cd065cc47ae1e6a7f105f): removed unused panels from slo dashboard (PROJQUAY-8881) ([#3847](https://github.com/quay/quay/issues/3847))
### Db
- [d674ab54c](https://github.com/quay/quay/commit/d674ab54cb472c17fa038c6879d444c32d5bdcf8): use iterator chain for _get_user_repo_permissions (PROJQUAY-8839) ([#3822](https://github.com/quay/quay/issues/3822))
- [36a552058](https://github.com/quay/quay/commit/36a552058abf9e6f19999ec9712f018a56dc7bcb): optimize _get_user_repo_permissions to send to read replica (PROJQUAY-8839) ([#3818](https://github.com/quay/quay/issues/3818))
- [3bf6e1b16](https://github.com/quay/quay/commit/3bf6e1b16bc52d4b0de814e32e5f5f75d2dba6a0): moving robot search and find repo to garbage collect queries to read replica (PROJQUAY-8792) ([#3795](https://github.com/quay/quay/issues/3795))
- [fda188e23](https://github.com/quay/quay/commit/fda188e23f7572afa44657321c9e919a96acc33e): revert get_namespace_user from read replica (PROJQUAY-8792) ([#3796](https://github.com/quay/quay/issues/3796))
- [43bc1db13](https://github.com/quay/quay/commit/43bc1db13e28a3902415780881992cbdc40ad2d0): moving get sorted matching repos and find repos to garbage collect to read replica (PROJQUAY-8792) ([#3782](https://github.com/quay/quay/issues/3782))
- [275b6e854](https://github.com/quay/quay/commit/275b6e8540c21a03013f37050e1eb211e5226598): moving robot search query to read replica (PROJQUAY-8792) ([#3781](https://github.com/quay/quay/issues/3781))
- [433124d95](https://github.com/quay/quay/commit/433124d95f7544598fbe444581cf923561619c48): moving get user from username query to read replica (PROJQUAY-8792) ([#3773](https://github.com/quay/quay/issues/3773))
- [58357ca84](https://github.com/quay/quay/commit/58357ca84f3bf2818cb3c6f26b6cd781c703b248): moving get user repo permissions query to read replica (PROJQUAY-8792) ([#3772](https://github.com/quay/quay/issues/3772))
### Deploy
- [140ee4ab8](https://github.com/quay/quay/commit/140ee4ab800f379d5cfe9f06c3266600ed092386): adding nodeselector for debug deployment (PROJQUAY-8954) ([#3974](https://github.com/quay/quay/issues/3974))
- [5d27fd009](https://github.com/quay/quay/commit/5d27fd009d8868a64f7468a6df2ba3cfffd9ab19): Adding graceful shutdown on pods (PROJQUAY-8760) ([#3831](https://github.com/quay/quay/issues/3831))
- [8052f75d8](https://github.com/quay/quay/commit/8052f75d8855fdfb7c485113e8c28a275e37e67e): remove anti-affinitfy for registry proxy (PROJQUAY-8839) ([#3852](https://github.com/quay/quay/issues/3852))
- [874b74a8f](https://github.com/quay/quay/commit/874b74a8fd77146e300254125372360e069dc325): add nodeselector to quay pods (PROJQUAY-8839) ([#3851](https://github.com/quay/quay/issues/3851))
- [5e2132192](https://github.com/quay/quay/commit/5e2132192dc0048705a3f6f4e59fd53dfd2fb17d): add anti-affinity for registry-proxy pods (PROJQUAY-8839) ([#3838](https://github.com/quay/quay/issues/3838))
- [c25be58e2](https://github.com/quay/quay/commit/c25be58e2319ec7784d8ffb3a913c2a738faa2cf): Adding graceful shutdown on pods (PROJQUAY-8760) ([#3753](https://github.com/quay/quay/issues/3753))
### Deps
- [1fd7cbde9](https://github.com/quay/quay/commit/1fd7cbde9d5ecf0fb275880d27e713e1f99cdd52): removing soupsieve ([#4000](https://github.com/quay/quay/issues/4000))
- [3e77dc470](https://github.com/quay/quay/commit/3e77dc4700e7e4e3bbd71ee31290d9c6761bc200): updating cython and cffi ([#3998](https://github.com/quay/quay/issues/3998))
- [feb2f2e45](https://github.com/quay/quay/commit/feb2f2e45947743531d3c51734ae7e7f4cb5a66a): upgrading gevent (PROJQUAY-8938) ([#3928](https://github.com/quay/quay/issues/3928))
- [8e9ee5674](https://github.com/quay/quay/commit/8e9ee567493c035ad6c6dee7e9e2b2751e533d21): updating angular to 1.6.4 (PROJQUAY-8781) ([#3872](https://github.com/quay/quay/issues/3872))
- [04a5552f8](https://github.com/quay/quay/commit/04a5552f824415c7bb32acf2110e5dbd2b468ef9): bump gunicorn (PROJQUAY-8726) ([#3731](https://github.com/quay/quay/issues/3731))
### Dockerfile
- [556545bd8](https://github.com/quay/quay/commit/556545bd8ba526655590bdc0835b8213034b68be): Fix permissions of passwd (PROJQUAY-8794) ([#3931](https://github.com/quay/quay/issues/3931))
- [8a548b80a](https://github.com/quay/quay/commit/8a548b80a23c3a3884c26d2552de2b5ee435f891): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#3802](https://github.com/quay/quay/issues/3802))
- [e20f68096](https://github.com/quay/quay/commit/e20f680964dc632656821699c6656fe96ecf6e7b): dockerfile changes for konflux (PROJQUAY-8804) ([#3817](https://github.com/quay/quay/issues/3817))
### Endpoints(V1/Superuser/Config)
- [8332d99da](https://github.com/quay/quay/commit/8332d99da49c90def0b2b356f6f409e63d059d53): adding a full config dump for compliance reasons (PROJQUAY-4559) ([#3253](https://github.com/quay/quay/issues/3253))
### Fix(Ui)
- [c7d2b6773](https://github.com/quay/quay/commit/c7d2b67733ff589f7b8fe2a600c0a5f2926972bf): corrected pull column alignment in tag view (PROJQUAY-8623) ([#3730](https://github.com/quay/quay/issues/3730))
### Gc
- [5c51ab85e](https://github.com/quay/quay/commit/5c51ab85e1af48298ee815e7e38998bd4f7b73db): garbage collect manifests not targetted by any tags when deleting repository (PROJQUAY-8136) ([#3797](https://github.com/quay/quay/issues/3797))
### Healthcheck
- [be08d4893](https://github.com/quay/quay/commit/be08d4893d85074ad00c1c53dc00dc44f2cf99d0): Make gunicorn health check timeout configurable (PROJQUAY-8757) ([#3746](https://github.com/quay/quay/issues/3746))
- [d1d675a49](https://github.com/quay/quay/commit/d1d675a4996352c5ff554afd25482f1d96bf3afa): add option to check preferred storage during instance check (PROJQUAY-5074) ([#2854](https://github.com/quay/quay/issues/2854))
### Healthchecks
- [ea1d18d45](https://github.com/quay/quay/commit/ea1d18d457c275f03f868c8d5568540d5a92f4a9): Use httpGet for liveness and readiness probe checks (PROJQUAY-8747) ([#3743](https://github.com/quay/quay/issues/3743))
### Logging
- [454f09ed8](https://github.com/quay/quay/commit/454f09ed8944a6cfe9317d140068042bea4f6b85): fix unreferenced variable from logging (PROJQUAY-8136) ([#3819](https://github.com/quay/quay/issues/3819))
### Marketplace
- [5e2fbd986](https://github.com/quay/quay/commit/5e2fbd986b62db44e5800ab1fef5da92115ad26d): free tier integration for reconciler (PROJQUAY-5698) ([#3589](https://github.com/quay/quay/issues/3589))
### Migration
- [8abbfc8ef](https://github.com/quay/quay/commit/8abbfc8ef0ee0903a8ec4b693b118e25eeb10c76): adding conditional check on manifestblob alter column type ([#3886](https://github.com/quay/quay/issues/3886))
- [d3bcbe061](https://github.com/quay/quay/commit/d3bcbe0610917ba4175efd9fe9b2c8adeb222f45): alter id column type for table manifestblob ([#3885](https://github.com/quay/quay/issues/3885))
### Modelcard
- [0e002a4e0](https://github.com/quay/quay/commit/0e002a4e09ef26f96d3923507898fb4697b1e3b2): Setting model card feature to false by default ([#3744](https://github.com/quay/quay/issues/3744))
### Nit
- [6bd8e8f42](https://github.com/quay/quay/commit/6bd8e8f4287f5b6fa8fe3f9363a031768ed73892): change ModelCard to Model Card (PROJQUAY-8716) ([#3727](https://github.com/quay/quay/issues/3727))
### Operations
- [beffc489d](https://github.com/quay/quay/commit/beffc489d69a5a8177806fafe694d68acc77e75d): removing unused datasources (PROJQUAY-8508) ([#3750](https://github.com/quay/quay/issues/3750))
- [68d13404d](https://github.com/quay/quay/commit/68d13404d938a1a4256a1bb5d1a3de259d7c57ba): corrected metric expression to span over all targets (PROJQUAY-8508) ([#3749](https://github.com/quay/quay/issues/3749))
- [87a88f589](https://github.com/quay/quay/commit/87a88f5891db7793c8b918a4871ad2c6b4766ddc): added ELB calculations to ALB based SLO timeseries (PROJQUAY-8508) ([#3747](https://github.com/quay/quay/issues/3747))
### Otel
- [7ca6f7c6e](https://github.com/quay/quay/commit/7ca6f7c6edf4753b9e1f74c2594e746680dcac79): fix dynatrace issue (PROJQUAY-8902) ([#3877](https://github.com/quay/quay/issues/3877))
### Proxy
- [944edd064](https://github.com/quay/quay/commit/944edd064b4d762ae8bf70cb9af95914f38ecad6): moving manifest check to after upstream manifest fetch (PROJQUAY-8536) ([#3814](https://github.com/quay/quay/issues/3814))
### Proxycache(Permissions)
- [be82aefb4](https://github.com/quay/quay/commit/be82aefb44d1cb3de1ed31906bf47bb134c28f41): CVE-2025-4374 (PROJQUAY-8892) ([#3941](https://github.com/quay/quay/issues/3941))
### Reconciler
- [401d059e7](https://github.com/quay/quay/commit/401d059e7399166a1fe0b0778eada4db33f40110): Remove database calls for storing/changing web customer ids (PROJQUAY-0000) ([#3799](https://github.com/quay/quay/issues/3799))
- [49a4228e1](https://github.com/quay/quay/commit/49a4228e1796fe17ad9cb19c09e2c54424ad8e6f): fix exception when user api is called with empty email (PROJQUAY-5698) ([#3798](https://github.com/quay/quay/issues/3798))
- [b629054fe](https://github.com/quay/quay/commit/b629054fe541dd05534a9c4ef206680c99ceccf0): fix typo in exception type (PROJQUAY-0000) ([#3779](https://github.com/quay/quay/issues/3779))
### Revert "Deploy
- [1861b3ad1](https://github.com/quay/quay/commit/1861b3ad1091c6ed9aa2a30a64903db775add2c4): Adding graceful shutdown on pods (PROJQUAY-8760)" ([#3775](https://github.com/quay/quay/issues/3775))
### Revert "Healthcheck
- [9000b9fcf](https://github.com/quay/quay/commit/9000b9fcf6276ec1dfb12469ec77d7fdce1d44ae): Make gunicorn health check timeout configurable (PROJQUAY-8757)" ([#3774](https://github.com/quay/quay/issues/3774))
### Revert "Healthchecks
- [cce4ca4fe](https://github.com/quay/quay/commit/cce4ca4fe7b9b71718101fadba0b9eccb134d505): Use httpGet for liveness and readiness probe checks (PROJQUAY-8747)" ([#3776](https://github.com/quay/quay/issues/3776))
### Revert "Util
- [405d34fb9](https://github.com/quay/quay/commit/405d34fb92032852930b08dee1b9ff15ca9226d0): Add opentelemetry support (PROJQUAY-8902) ([#3863](https://github.com/quay/quay/issues/3863))" ([#3999](https://github.com/quay/quay/issues/3999))
### Scripts
- [70ea70307](https://github.com/quay/quay/commit/70ea703079877e2184ad2143093e3b654b8c1737): clean up old container in frontend build script (PROJQUAY-0000) ([#3777](https://github.com/quay/quay/issues/3777))
### Storage
- [d9d5ed9cc](https://github.com/quay/quay/commit/d9d5ed9cc455692f9dc3f368b245a8d925804ca3): Increase proxy JWT expiry to 10 minutes (PROJQUAY-8894) ([#3865](https://github.com/quay/quay/issues/3865))
- [a6713a669](https://github.com/quay/quay/commit/a6713a669dc2f5a28e50ff9d298adcfe3c3f4d07): Enable multipart upload for Google Cloud Storage (PROJQUAY-6862) ([#3748](https://github.com/quay/quay/issues/3748))
### Tracing
- [a6be0c446](https://github.com/quay/quay/commit/a6be0c446d6e1bb50e30871ac97b86bfd5b63708): default to using http/protobuf for otlp (PROJQUAY-8902) ([#3878](https://github.com/quay/quay/issues/3878))
### Ui
- [1af42c0b5](https://github.com/quay/quay/commit/1af42c0b5a0b8cd9ff04163deb7f87b67b9e53bd): render modelcard markdown tables (PROJQUAY-8680) ([#3708](https://github.com/quay/quay/issues/3708))
### Util
- [e838a58b5](https://github.com/quay/quay/commit/e838a58b54a082b971754970aacf814629652e48): Add opentelemetry support (PROJQUAY-8902) ([#3863](https://github.com/quay/quay/issues/3863))
### Utils(Config/Schema)
- [d80f1ffc2](https://github.com/quay/quay/commit/d80f1ffc20470b7b64b849ce5f7987d612353fd2): updating schema for validation on `/api/v1/superuser/config` endpoint (PROJQUAY-4559) ([#3255](https://github.com/quay/quay/issues/3255))
### [Feature] Storage
- [acbe6c227](https://github.com/quay/quay/commit/acbe6c2278179e3950abb3dbf0ab645fba1496cd): Modify the STS S3 implementation of the storage backend to use Web Identity Tokens when available (PROJQUAY-8576) ([#3670](https://github.com/quay/quay/issues/3670))
### [Redhat-3.15] Ci
- [343a07517](https://github.com/quay/quay/commit/343a075172ab762385b13aae448684b1badba80d): fixing app type import (PROJQUAY-8991) ([#4023](https://github.com/quay/quay/issues/4023))
### [Redhat-3.15] Deps
- [43e93aef6](https://github.com/quay/quay/commit/43e93aef63b16806577f96ffb2488ceeda30fb2d): update pbkdf2 to version 3.1.3 (PROJQUAY-9051) ([#4103](https://github.com/quay/quay/issues/4103))
- [1256ca79f](https://github.com/quay/quay/commit/1256ca79f03a85bf65296ff6b3d4a0613df97333): updating python protobuf (PROJQUAY-9081) ([#4099](https://github.com/quay/quay/issues/4099))
- [c1f295151](https://github.com/quay/quay/commit/c1f2951512d623c48206d0050795ca2d7a80d966): config-tool and setup tools packages (PROJQUAY-9015) ([#4058](https://github.com/quay/quay/issues/4058))
### [Redhat-3.15] Fix
- [e480385ef](https://github.com/quay/quay/commit/e480385ef1bc005def8a6055ca5578d70d8aab8f): Build for ppc64le failing due to user permissions ([#4127](https://github.com/quay/quay/issues/4127))
- [d6164e4fa](https://github.com/quay/quay/commit/d6164e4fa6ba5005f558b5643fd67d462ed639f3): migrate to logging.warning (PROJQUAY-8996) ([#4028](https://github.com/quay/quay/issues/4028))
- [cf26ec399](https://github.com/quay/quay/commit/cf26ec39946bca582b6873cadd606b610e2cbc03): do not fail on splunk errors when flag set (PROJQUAY-8595) ([#4022](https://github.com/quay/quay/issues/4022))
### [Redhat-3.15] Frontend
- [3ead05c57](https://github.com/quay/quay/commit/3ead05c5738287f9b2f2a60fdb169876a8db19c2): upgrade react from 17 to 18 (PROJQUAY-8793) ([#4019](https://github.com/quay/quay/issues/4019))
### [Redhat-3.15] Init
- [fd91b3575](https://github.com/quay/quay/commit/fd91b3575366a4d2b192b6d76bf274b323f38d2e): dynamically looking up python user base (PROJQUAY-9011) ([#4057](https://github.com/quay/quay/issues/4057))
### [Redhat-3.15] Mirror
- [2d1d46e5b](https://github.com/quay/quay/commit/2d1d46e5b2231976ef548c0efd26e22988022e99): Add job timeout to mirror configurations (PROJQUAY-7249) ([#4051](https://github.com/quay/quay/issues/4051))
### [Redhat-3.15] Proxycache
- [76bcda6f9](https://github.com/quay/quay/commit/76bcda6f90c108034d28e1a4c23303506a71cba1): fix references (PROJQUAY-9106) ([#4118](https://github.com/quay/quay/issues/4118))
- [0cc01a11f](https://github.com/quay/quay/commit/0cc01a11f1cc69ecf959b52dc1d0027bae533f73): fix queueitem payload for proxycachblobworker (PROJQUAY-9018) ([#4081](https://github.com/quay/quay/issues/4081))
- [2ed0dd83d](https://github.com/quay/quay/commit/2ed0dd83da02081d350a969eb093d82b88c3fb00): Download blob not cached when pulling manifests with blobs available locally (PROJQUAY-6708) ([#4025](https://github.com/quay/quay/issues/4025))
### [Redhat-3.15] Splunk
- [5d2191f13](https://github.com/quay/quay/commit/5d2191f13c1414d53967049cd6a0dc379e8cfcb7): only raise error when ALLOW_WITHOUT_STRICT_LOGGING is unset (PROJQUAY-8595) ([#4083](https://github.com/quay/quay/issues/4083))
### [Redhat-3.15] Ui
- [8bc4c4e6b](https://github.com/quay/quay/commit/8bc4c4e6b1d9f18e1ea129b3fa3ddcbe6dfad48f): loading repository list immediately (PROJQUAY-5752) ([#4088](https://github.com/quay/quay/issues/4088))
- [0ec617c12](https://github.com/quay/quay/commit/0ec617c127d8036805ba54dd6efaa6de8614fc85): Add notification drawer to ui (PROJQUAY-6305) ([#4020](https://github.com/quay/quay/issues/4020))

<a name="v3.14.11"></a>
## [v3.14.11] - 2026-11-27
### [Redhat-3.14] NO-ISSUE: Test(Registry)
- [2c5755c99](https://github.com/quay/quay/commit/2c5755c999228559238f472bc1053e2c471f3085): import registry app in endpoint security tests ([#8081](https://github.com/quay/quay/issues/8081))
### [Redhat-3.14] PROJQUAY-13610: Fix(Cve)
- [51d331234](https://github.com/quay/quay/commit/51d3312349db4a8e7748fa6bded976c893e3263a): bump brace-expansion to 1.1.19 ([#8028](https://github.com/quay/quay/issues/8028))
### [Redhat-3.14] PROJQUAY-13739: Fix(Cve): CVE-2026-110642
- [652e5b4ce](https://github.com/quay/quay/commit/652e5b4ce7bd97b23b48401f288b5802dc36a8ad): Bump xhtml2pdf to 0.2.19 ([#7952](https://github.com/quay/quay/issues/7952))
### [Redhat-3.14] PROJQUAY-14006: Fix(Cve): CVE-2026-114613
- [05c190ffd](https://github.com/quay/quay/commit/05c190ffd1718c008b5c8eda33dbab000bf35e0c): Bump msgpack to 1.2.3 ([#7961](https://github.com/quay/quay/issues/7961))
### [Redhat-3.14] PROJQUAY-14032: Fix(Cve): CVE-2026-114616
- [5e0447696](https://github.com/quay/quay/commit/5e04476969ec1d90cc67137870404dff073c40d5): Bump Authlib to 1.9.1 ([#7975](https://github.com/quay/quay/issues/7975))
### [Redhat-3.14] PROJQUAY-14114: Fix(Cve)
- [c84a2ce21](https://github.com/quay/quay/commit/c84a2ce218f8ad01c3e93b5d7719124227bf1eab): CVE-2026-119025 - bump open to 11.0.0 ([#8219](https://github.com/quay/quay/issues/8219))
### [Redhat-3.14] PROJQUAY-14180: Fix(Cve): CVE-2026-119194
- [c44ae38e6](https://github.com/quay/quay/commit/c44ae38e6a9282bb44ee46a3a3d991b219d8fcc0): Bump pyasn1 to 0.6.5 ([#7985](https://github.com/quay/quay/issues/7985))
### [Redhat-3.14] PROJQUAY-14240: Chore(Deps)
- [15bdd5b59](https://github.com/quay/quay/commit/15bdd5b595d8c6847a7d6fef4770bc07d3fa3c09): update Python dependency pins ([#8039](https://github.com/quay/quay/issues/8039))
### [Redhat-3.14] PROJQUAY-14305: Fix(Cve)
- [2c03cd967](https://github.com/quay/quay/commit/2c03cd967d6fa63d871330900a88b15fcb9c1423): bump azure-core to 1.38.0 ([#8095](https://github.com/quay/quay/issues/8095))
### [Redhat-3.14] PROJQUAY-14425: Fix(Storage)
- [534c601f2](https://github.com/quay/quay/commit/534c601f265b32839d436ad45d888fd85e7e2980): disable default boto checksums for GCS ([#8112](https://github.com/quay/quay/issues/8112))
### [Redhat-3.14] PROJQUAY-14591: Fix(Buildtrigger)
- [1930060c2](https://github.com/quay/quay/commit/1930060c241ee08069951c0835926e5400fd7b62): generate RSA 4096 SSH deploy keys ([#8208](https://github.com/quay/quay/issues/8208))

<a name="v3.14.10"></a>
## [v3.14.10] - 2026-11-06
### Fix
- [4d715da83](https://github.com/quay/quay/commit/4d715da8311994b67368cbce0647be7b0682caaf): specify site packages path for extra CA certificates
### NO-ISSUE: Fix(Keyserver)
- [84270a95f](https://github.com/quay/quay/commit/84270a95f26d20b85aa8a7a06aac80940222e89e): add validation to service key lifecycle operations
### PROJQUAY-12877: Fix(Cve)
- [35bc19f78](https://github.com/quay/quay/commit/35bc19f78d90891c72601d8a0c24205538e13d48): bump lxml to 6.1.3 for CVE-2026-49825 ([#7283](https://github.com/quay/quay/issues/7283))
### PROJQUAY-12967: Fix(Cve)
- [862d89a70](https://github.com/quay/quay/commit/862d89a70306803f6f151aa782c3a431c977765c): CVE-2026-84292 - bump fast-uri ([#7123](https://github.com/quay/quay/issues/7123))
### PROJQUAY-13522: Fix(Deps)
- [3c2c1da5d](https://github.com/quay/quay/commit/3c2c1da5d3a8d97f0d3622fff9f7fe8e991c7a35): update proxy-addr to 2.0.8 ([#7915](https://github.com/quay/quay/issues/7915))
### [Redhat-3.14] NO-ISSUE: Fix(Cve): CVE-2026-59879
- [55cfa0e86](https://github.com/quay/quay/commit/55cfa0e866f833a13bc9c8d8812f653f70544ca2): Bump immutable to 5.1.9 ([#7116](https://github.com/quay/quay/issues/7116))
### [Redhat-3.14] PROJQUAY-12853: Fix(Cve)
- [94e544141](https://github.com/quay/quay/commit/94e5441417f9194ccb5ce5f76739092907e1bd20): CVE-2026-54770 - bump WebOb ([#7093](https://github.com/quay/quay/issues/7093))
### [Redhat-3.14] PROJQUAY-12993: Fix(Cve): CVE-2026-82417
- [60019b209](https://github.com/quay/quay/commit/60019b209e6612db144637292dcf6531cea95b44): Bump qs to 6.16.0 ([#7181](https://github.com/quay/quay/issues/7181))
### [Redhat-3.14] PROJQUAY-13198: Fix(Cve)
- [fb7acbe0b](https://github.com/quay/quay/commit/fb7acbe0b7ff5387cd5459c9fcab26ba34d79524): bump compression to 1.8.2 ([#7313](https://github.com/quay/quay/issues/7313))
### [Redhat-3.14] PROJQUAY-13349: Fix(Cve)
- [d2b352cff](https://github.com/quay/quay/commit/d2b352cff8cc812ad6dd7cefa0c271118c262048): bump source-map-js for CVE-2026-93749 ([#7828](https://github.com/quay/quay/issues/7828))
### [Redhat-3.14] PROJQUAY-13434: Fix(Deps)
- [dc5ab39a8](https://github.com/quay/quay/commit/dc5ab39a826b6763cc67d0f3bebf44f94194f5ed): bump pypdf, urllib3 and other CVE pins ([#7616](https://github.com/quay/quay/issues/7616))
### [Redhat-3.14] PROJQUAY-13451: Fix(Cve)
- [0941a9358](https://github.com/quay/quay/commit/0941a93582284144a64e731cbb98eaaa805dab64): CVE-2026-101918 - PyJWT ([#7600](https://github.com/quay/quay/issues/7600))
### [Redhat-3.14] PROJQUAY-13538: Fix(Deps)
- [d5a6c19c1](https://github.com/quay/quay/commit/d5a6c19c12f326ebc9fff1ec90648620f0303b3e): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7630](https://github.com/quay/quay/issues/7630))
### [Redhat-3.14] PROJQUAY-13570: Fix(Deps)
- [2350e7132](https://github.com/quay/quay/commit/2350e71320b25bf06cadb27897456e678c222bae): bump click to 8.3.3 ([#7656](https://github.com/quay/quay/issues/7656))
### [Redhat-3.14] PROJQUAY-13746
- [2af622dc3](https://github.com/quay/quay/commit/2af622dc3b354c75db856f11580d76352368ce99): Fix for quay onboarding issue ([#7692](https://github.com/quay/quay/issues/7692))
### [Redhat-3.14] PROJQUAY-13827: Fix(Cve)
- [7b92192d7](https://github.com/quay/quay/commit/7b92192d7bb79cf5041803e35802fb945da84a4e): CVE-2026-112390 - bump pillow ([#7892](https://github.com/quay/quay/issues/7892))
### [Redhat-3.14] PROJQUAY-14098: Fix(Deps)
- [a51c9e636](https://github.com/quay/quay/commit/a51c9e636b860a8ccf1ac270ccc298e1dade0d87): bump oauthlib to v4.0.0 ([#7924](https://github.com/quay/quay/issues/7924))
### Pull Requests
- Merge pull request [#47](https://github.com/quay/quay/issues/47) from Marcusk19/rosella-redhat-3.14
- Merge pull request [#37](https://github.com/quay/quay/issues/37) from Marcusk19/redhat-3.14-site-packages
- Merge pull request [#30](https://github.com/quay/quay/issues/30) from bcaton85/redhat-3.14-CVE-2026-110697


<a name="v3.14.9"></a>
## [v3.14.9] - 2026-09-04
### NO-ISSUE: Chore
- [9a53eec31](https://github.com/quay/quay/commit/9a53eec31339d7457fafe712f39cf51426c70f2e): v3.14.9 Changelog Bump ([#6854](https://github.com/quay/quay/issues/6854))
### NO-ISSUE: Fix(Ci)
- [1ac004699](https://github.com/quay/quay/commit/1ac0046996b07e505ea9fd8bb2b36ad0ef615833): update config-tool test container to Go 1.25.0 ([#6890](https://github.com/quay/quay/issues/6890))
### PROJQUAY-11616: Fix(Cve)
- [9d13e3d62](https://github.com/quay/quay/commit/9d13e3d626528c0604f8d8a3567f689168774928): CVE-2026-9277 - shell-quote ([#6187](https://github.com/quay/quay/issues/6187))
### PROJQUAY-11664: Fix(Cve)
- [1416d818b](https://github.com/quay/quay/commit/1416d818b1eb74c3f82d2787bbf3d1cda6860ca5): CVE-2026-6322 - FastUri ([#6204](https://github.com/quay/quay/issues/6204))
### PROJQUAY-11674: Fix(Cve)
- [87d95d065](https://github.com/quay/quay/commit/87d95d06506bfff8a3e6f7c62a474b78f4648728): CVE-2026-48526 - PyJWT ([#6143](https://github.com/quay/quay/issues/6143))
### PROJQUAY-11710: Deps
- [a96181dd8](https://github.com/quay/quay/commit/a96181dd890de637a381d34d421ba3e484767e96): Bump golang.org/x/net to version 0.55.0 ([#6339](https://github.com/quay/quay/issues/6339))
### PROJQUAY-12079: Fix(Cve)
- [094fc4746](https://github.com/quay/quay/commit/094fc474606ccae9baf30d8d60784d3ce6fd99dd): CVE-2026-13676 - FastUri ([#6360](https://github.com/quay/quay/issues/6360))
### PROJQUAY-12123: Chore(Deps)
- [ebc8bff74](https://github.com/quay/quay/commit/ebc8bff74ceb395cb119b0de908840494825085d): override brace-expansion to address CVE-2026-13149 ([#6654](https://github.com/quay/quay/issues/6654))
### PROJQUAY-12216: Chore(Deps): Chore(Deps)
- [11cb0eb8a](https://github.com/quay/quay/commit/11cb0eb8a0d41e821d241acea8ae1ad141c8e853): override js-yaml to address CVE-2026-59869 ([#6677](https://github.com/quay/quay/issues/6677))
### PROJQUAY-12354: Fix(Mirroring)
- [06c18778f](https://github.com/quay/quay/commit/06c18778f32260b5ec0ecb92752a06d32e3fe0e5): prevent SSRF in repository sources ([#6720](https://github.com/quay/quay/issues/6720))
### PROJQUAY-12753: Fix(Deps)
- [8bc369ae1](https://github.com/quay/quay/commit/8bc369ae1f7d8b4e8efea6d60d80c87aaf7ed8a0): update fast-uri to >=3.1.4 for CVE-2026-16221 ([#7031](https://github.com/quay/quay/issues/7031))
### [Redhat-3.14] NO-ISSUE: Chore(Config-Tool)
- [db5c28b83](https://github.com/quay/quay/commit/db5c28b83d798256cc83d2ce1e354244929916ca): update Go base image to 1… ([#6252](https://github.com/quay/quay/issues/6252))
### [Redhat-3.14] NO-ISSUE: Ci
- [2a393007f](https://github.com/quay/quay/commit/2a393007ff4cd1ceeed0d2d42be9d5b323825c3c): move vpc sg rule cleanup to dedicated workflow job ([#6209](https://github.com/quay/quay/issues/6209))
### [Redhat-3.14] NO-ISSUE: Fix(Ci)
- [8f4259c85](https://github.com/quay/quay/commit/8f4259c8506a0acbb3ba63959b46d40578079ee4): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6785](https://github.com/quay/quay/issues/6785))
- [4ebe14b4a](https://github.com/quay/quay/commit/4ebe14b4aaaf6d973be5aec2ca1ac5a2e37defc8): use larger runner for build-and-publish multi-arch job ([#6054](https://github.com/quay/quay/issues/6054))
### [Redhat-3.14] PROJQUAY-10891: Fix(Proxy)
- [388bfc0df](https://github.com/quay/quay/commit/388bfc0df7b9b427951e7baecb2c47ba49e587db): prevent SSRF in proxy cache upstream registry configuration ([#6417](https://github.com/quay/quay/issues/6417))
### [Redhat-3.14] PROJQUAY-11595: Fix(Cve)
- [cd1219725](https://github.com/quay/quay/commit/cd12197255a8284beee0bff6dce77e13dafa9790): CVE-2026-44432 - urllib3 ([#6133](https://github.com/quay/quay/issues/6133))
### [Redhat-3.14] PROJQUAY-11714: Fix(Cve)
- [b5cc52772](https://github.com/quay/quay/commit/b5cc527728e530de1ec1d83a041c868974006060): CVE-2026-10143 - kafka-python bump ([#6196](https://github.com/quay/quay/issues/6196))
### [Redhat-3.14] PROJQUAY-11782: Chore(Web)
- [0ddb5210b](https://github.com/quay/quay/commit/0ddb5210b48a4c6f4e523e20f3f87d5efb9b4660): bump axios to 1.16.1 ([#6176](https://github.com/quay/quay/issues/6176))
### [Redhat-3.14] PROJQUAY-11877: Fix(Cve)
- [cba76efc8](https://github.com/quay/quay/commit/cba76efc863d2c8d7d2c82424730e441872a8ea8): CVE-2026-12143 - form-data ([#6307](https://github.com/quay/quay/issues/6307))
### [Redhat-3.14] PROJQUAY-11957: Deps
- [3878589cd](https://github.com/quay/quay/commit/3878589cd9a71f0990df7bcce449f4f1c34fd6ad): bump sanitize-html to 2.17.5 ([#6367](https://github.com/quay/quay/issues/6367))
### [Redhat-3.14] PROJQUAY-12273: Chore(Deps)
- [093bb63ff](https://github.com/quay/quay/commit/093bb63ffa214be4b1a56733e43027290095a01c): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59885 ([#6598](https://github.com/quay/quay/issues/6598))
### [Redhat-3.14] PROJQUAY-12338: Chore(Deps)
- [d8a26fe03](https://github.com/quay/quay/commit/d8a26fe03aabf2024cd5c96ea5fdf47e06ff0e7c): Bump pillow to 12.3.0 ([#6624](https://github.com/quay/quay/issues/6624))
### [Redhat-3.14] PROJQUAY-12430: Fix(Api)
- [d28e5a655](https://github.com/quay/quay/commit/d28e5a65534863717e2fad9d8e279d5302063cd7): hide robot account tokens from global readonly superusers ([#6861](https://github.com/quay/quay/issues/6861))
### [Redhat-3.14] PROJQUAY-12460: Fix(Cve)
- [179de7081](https://github.com/quay/quay/commit/179de70815eb9b6dae4887c768a12bd1d8403da4): CVE-2026-69153 - postcss ([#6943](https://github.com/quay/quay/issues/6943))
### [Redhat-3.14] PROJQUAY-12469: Fix(Cve)
- [ea28e0b2f](https://github.com/quay/quay/commit/ea28e0b2f1f29c3e380c5395319980e01f02721a): CVE-2026-69152 - brace-expansion ([#6836](https://github.com/quay/quay/issues/6836))
### [Redhat-3.14] PROJQUAY-12482: Fix(Cve)
- [8545baf55](https://github.com/quay/quay/commit/8545baf559566af021077a669e38211d02a8e729): CVE-2026-44705 - tmp ([#6867](https://github.com/quay/quay/issues/6867))
### [Redhat-3.14] PROJQUAY-12515: Deps
- [af0f4dc1e](https://github.com/quay/quay/commit/af0f4dc1e730fb779bb18323c84bf53891946a51): Bump soupsieve to 2.8.4 ([#6881](https://github.com/quay/quay/issues/6881))
### [Redhat-3.14] PROJQUAY-12580: Fix(Cve)
- [ed7ce4387](https://github.com/quay/quay/commit/ed7ce4387dc182d3888470f6ddb2fca5ed2227f0): CVE-2026-73089 - bump browserslist ([#6967](https://github.com/quay/quay/issues/6967))
### [Redhat-3.14] PROJQUAY-12590: Fix(Cve)
- [8b757d1b9](https://github.com/quay/quay/commit/8b757d1b983da6de6f53674196503b6eb0225364): CVE-2026-56852 - x/text bump ([#6850](https://github.com/quay/quay/issues/6850))
### [Redhat-3.14] PROJQUAY-12734: Fix(Cve)
- [b86b9d583](https://github.com/quay/quay/commit/b86b9d5835dba5aade45e0e4bc88c9acfac224b4): CVE-2026-67320 - bump axios to 1.19.0 ([#6924](https://github.com/quay/quay/issues/6924))
### [Redhat-3.14] PROJQUAY-12916: Fix(Cve)
- [109d36d64](https://github.com/quay/quay/commit/109d36d642baf3a6b148b797354d48e2c097b8e1): CVE-2026-84375 - Bump js-yaml to 3.15.2/4.3.2 ([#7065](https://github.com/quay/quay/issues/7065))

<a name="v3.14.8"></a>
## [v3.14.8] - 2026-05-24
### NO-ISSUE: Chore(Deps)
- [64ee7bbc3](https://github.com/quay/quay/commit/64ee7bbc3a84f37f76254ccb93cbc0e95492f86b): Regenerate requirements-build.txt for redhat-3.14 ([#5780](https://github.com/quay/quay/issues/5780))
### PROJQUAY-11155
- [927735b7a](https://github.com/quay/quay/commit/927735b7ac26f2fe008e3fef92b5326d912db867): Bump google.golang.org/grpc to v1.79.3 ([#5921](https://github.com/quay/quay/issues/5921))
### PROJQUAY-11216: Fix(Mirror)
- [eb60821ea](https://github.com/quay/quay/commit/eb60821eab1af9738a791ba6ccbc74ab3f342e7c): strip skopeo_timeout_interval without rejecting request [redhat-3.14] ([#6039](https://github.com/quay/quay/issues/6039))
### PROJQUAY-11342: Chore(Deps)
- [259c91d3c](https://github.com/quay/quay/commit/259c91d3c97074a42f56b3d4861adc8df8870a42): bump pillow and follow-redirects [redhat-3.14] ([#5973](https://github.com/quay/quay/issues/5973))
### PROJQUAY-11440: Deps
- [2fa8d1987](https://github.com/quay/quay/commit/2fa8d1987fa170355bc317399ced3e162767fcbc): Bump go-jose to v4.1.4 [redhat-3.14] ([#5875](https://github.com/quay/quay/issues/5875))
### [Redhat-3.14] PROJQUAY-10927
- [1c7da88ce](https://github.com/quay/quay/commit/1c7da88ce6fb844fc7cc7a377d482efe4a49a01d): fix CVE-2026-29074 ([#5758](https://github.com/quay/quay/issues/5758))
### [Redhat-3.14] PROJQUAY-10987: Deps
- [94bd9bb34](https://github.com/quay/quay/commit/94bd9bb3472b2a7c5546c8901b1312bd4b335d56): updated pyOpenSSL to 26.0.0 ([#5716](https://github.com/quay/quay/issues/5716))
### [Redhat-3.14] PROJQUAY-11190: Fix(Data)
- [930ef8f55](https://github.com/quay/quay/commit/930ef8f557f2a90a7b02bf9b113ffc99ccf1db18): prevent RCE via unsafe pickle deserialization ([#6002](https://github.com/quay/quay/issues/6002))
### [Redhat-3.14] PROJQUAY-11283: Chore(Web)
- [c5655bc10](https://github.com/quay/quay/commit/c5655bc10b1fd7c9f8781026187971fa5611fd7b): bump axios to 1.15.0 ([#5951](https://github.com/quay/quay/issues/5951))
### [Redhat-3.14] PROJQUAY-11299: Deps
- [a2892b439](https://github.com/quay/quay/commit/a2892b439544f46f57c5322ab71ea389823e78b1): Bump pgx to v5 [quay-3.15] ([#5712](https://github.com/quay/quay/issues/5712))
### [Redhat-3.14] PROJQUAY-11335: Fix(Config-Tool)
- [f3e7670cb](https://github.com/quay/quay/commit/f3e7670cb226e176a4ef879fd854bc6ed939e99b): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5774](https://github.com/quay/quay/issues/5774))
### [Redhat-3.14] PROJQUAY-11473: Chore(Web)
- [d6325c912](https://github.com/quay/quay/commit/d6325c912503ff8f01174ff455eb27af064b3f3e): remove es5-ext transitive dependency ([#5901](https://github.com/quay/quay/issues/5901))
### [Redhat-3.14] PROJQUAY-11490: Chore(Web)
- [8d234d034](https://github.com/quay/quay/commit/8d234d0342d761e61d40da3c0ea05ccbf49666f1): bump axios to 1.15.2 ([#6024](https://github.com/quay/quay/issues/6024))
### [Redhat-3.14] PROJQUAY-11510: Chore(Deps)
- [c987d00c2](https://github.com/quay/quay/commit/c987d00c24df755c7adb2b34ef2ce134b60f3d0b): Bump cryptography to version 46.0.7 ([#5987](https://github.com/quay/quay/issues/5987))

<a name="v3.14.7"></a>
## [v3.14.7] - 2026-04-06
### NOISSUE: Changelog
- [0f4def0be](https://github.com/quay/quay/commit/0f4def0be4f4e524582a4a3faf6105087af3268a): v3.14.7 Changelog Bump ([#5682](https://github.com/quay/quay/issues/5682))
### PROJQUAY-10807: Fix
- [af958af82](https://github.com/quay/quay/commit/af958af82cdf1aec35b1f392be9352fe71aa6e30): add callback URL validation to export action logs ([#5670](https://github.com/quay/quay/issues/5670))
### PROJQUAY-10997: Chore
- [01d0377b5](https://github.com/quay/quay/commit/01d0377b5b4380f25e1a61ea33be4aac6999b871): fix CVE-2026-30922 in pyasn1 ([#5576](https://github.com/quay/quay/issues/5576))
### PROJQUAY-11216: Fix(Mirror)
- [1855b3a68](https://github.com/quay/quay/commit/1855b3a68aaa7ea2764b1b2682a43325765f747b): reject unknown fields in mirror create request ([#5683](https://github.com/quay/quay/issues/5683))
### [Redhat-3.14] Deps
- [9308fa7dc](https://github.com/quay/quay/commit/9308fa7dc18cc31d4858aa355376278773e533eb): regenerate requirements-build.txt (PROJQUAY-10913) ([#5620](https://github.com/quay/quay/issues/5620))
- [181675386](https://github.com/quay/quay/commit/18167538647efa6998f1339ae0a280d7ea88ac2f): upgrade of PyJWT to 2.12.0 (PROJQUAY-10913) ([#5568](https://github.com/quay/quay/issues/5568))
- [f4d3c55a6](https://github.com/quay/quay/commit/f4d3c55a645882b117192c7798a65b8d67f66529): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11056) ([#5558](https://github.com/quay/quay/issues/5558))
### [Redhat-3.14] Fix(Ci)
- [59729c315](https://github.com/quay/quay/commit/59729c3158926e36576ca1c0b13bdf129622cb1a): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5425](https://github.com/quay/quay/issues/5425))
### [Redhat-3.14] PROJQUAY-10946: Chore(Deps)
- [bf3503a7f](https://github.com/quay/quay/commit/bf3503a7fadd49e3b746985aa004fc1c933acbfa): bump authlib from 1.6.7 to 1.6.9 ([#5433](https://github.com/quay/quay/issues/5433))
### [Redhat-3.14] PROJQUAY-11084: Deps
- [cb82b1441](https://github.com/quay/quay/commit/cb82b14416dbe9238c82930624fc1abb630aaadf): updated immutable version to 5.1.5 ([#5641](https://github.com/quay/quay/issues/5641))

<a name="v3.14.6"></a>
## [v3.14.6] - 2026-03-09
### Build
- [3e6c8e1bb](https://github.com/quay/quay/commit/3e6c8e1bb594b45cb47cb2c381b1cc6d2448f93a): move quay to python 3.12 (PROJQUAY-10212) ([#4843](https://github.com/quay/quay/issues/4843))
### Deps
- [58234fd9d](https://github.com/quay/quay/commit/58234fd9dbc455ecd1541c68108e5592b0be9734): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10361) ([#4962](https://github.com/quay/quay/issues/4962))
- [2054baa10](https://github.com/quay/quay/commit/2054baa10fe9bf8388401b1c28af48ade8deac49): upgrade of qs to 6.14.1 (PROJQUAY-10102) ([#4913](https://github.com/quay/quay/issues/4913))
- [de676e761](https://github.com/quay/quay/commit/de676e7615642fbe0e398bdeb4d2a45acd699684): updated jws package to 4.0.1 (PROJQUAY-10124) ([#4812](https://github.com/quay/quay/issues/4812))
- [2864b4ede](https://github.com/quay/quay/commit/2864b4edeeacaf2e6b08d24242218875cc6f6191): updated node-forge version (PROJQUAY-9979) ([#4806](https://github.com/quay/quay/issues/4806))
- [2a19f6a04](https://github.com/quay/quay/commit/2a19f6a04dc3d3e8521c5dd9034bb8ee1901f40b): updated axios version to 1.12.0 (PROJQUAY-9420) ([#4603](https://github.com/quay/quay/issues/4603))
### [Redhat-3.14] Bug
- [600d6eaf6](https://github.com/quay/quay/commit/600d6eaf637a5056809d7dfc9c3c0087ca5b19f7): Add configurable timeout to Splunk HEC requests (PROJQUAY-9375) ([#4250](https://github.com/quay/quay/issues/4250))
### [Redhat-3.14] Chore
- [9be10bc7a](https://github.com/quay/quay/commit/9be10bc7a16141badeb31bac3f4ed0c1bcb4773e): disable supervisord logfile writing ([#5089](https://github.com/quay/quay/issues/5089))
- [c0e0d3e01](https://github.com/quay/quay/commit/c0e0d3e01678012ffffb482a3df70c986aa7d236): work around tox-docker gateway IP detection failure ([#5069](https://github.com/quay/quay/issues/5069))
### [Redhat-3.14] Chore(Deps)
- [e8f80baaa](https://github.com/quay/quay/commit/e8f80baaa5bcee9b0fe17a2f4515ebf550f01da4): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10009) ([#4826](https://github.com/quay/quay/issues/4826))
### [Redhat-3.14] Ci
- [5cdf5c495](https://github.com/quay/quay/commit/5cdf5c4950af8399abdd2c5f4f2c0098c894d9c2): fix log archiving for cypress tests (PROJQUAY-9535) ([#4348](https://github.com/quay/quay/issues/4348))
### [Redhat-3.14] Deps
- [be6c2da95](https://github.com/quay/quay/commit/be6c2da959953bb69867726fd4833f62fcce07bb): upgrade of cryptography from 44.0.1 to 46.0.5 (PROJQUAY-10531) ([#5100](https://github.com/quay/quay/issues/5100))
- [a827e039b](https://github.com/quay/quay/commit/a827e039b405508e7fc8887dc609c1f3c5666de5): Update trove-classifiers to 2025.9.11.17 (PROJQUAY-10085) ([#4901](https://github.com/quay/quay/issues/4901))
- [da6734119](https://github.com/quay/quay/commit/da67341198508a9c2bea9cd0d61bacc6714c9960): Update setuptools-scm to 9.2.0 (PROJQUAY-10085) ([#4891](https://github.com/quay/quay/issues/4891))
- [5fe116a57](https://github.com/quay/quay/commit/5fe116a5731743d6d6382d204c3c9b5a7f119582): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4888](https://github.com/quay/quay/issues/4888))
- [d99d842ca](https://github.com/quay/quay/commit/d99d842caad66aa29c0f3edc42369bb0f8fd4c21): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4875](https://github.com/quay/quay/issues/4875))
- [f29bfef18](https://github.com/quay/quay/commit/f29bfef18d17f7dfa6cec90dbebee4e42684c1a7): Bump soupsieve to 2.7 ([#4848](https://github.com/quay/quay/issues/4848))
- [17e23c3e6](https://github.com/quay/quay/commit/17e23c3e671988f64321fb0a4ea0b92be08b1936): update Authlib to version 1.6.5 (PROJQUAY-9440) ([#4349](https://github.com/quay/quay/issues/4349))
### [Redhat-3.14] Feat(Ui)
- [95f6a61cb](https://github.com/quay/quay/commit/95f6a61cb5cebadb048f88b4ab4041d945d86726): display customized REGISTRY_TITLE (PROJQUAY-9525) ([#4362](https://github.com/quay/quay/issues/4362))
### [Redhat-3.14] Fix
- [1798225a6](https://github.com/quay/quay/commit/1798225a6b9dc197f1450797933a544a30f9b94b): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5040](https://github.com/quay/quay/issues/5040))
### [Redhat-3.14] Fix(Ui)
- [44a8d6a8d](https://github.com/quay/quay/commit/44a8d6a8d551d2cc8fc8ed2dd117a0687232f7b3): Remove local dev test configs (PROJQUAY-9774) ([#4785](https://github.com/quay/quay/issues/4785))
### [Redhat-3.14] Init
- [876270514](https://github.com/quay/quay/commit/87627051491857067b95c942787d618d7f2295d8): dynamically looking up python user base (PROJQUAY-9011) ([#4927](https://github.com/quay/quay/issues/4927))
### [Redhat-3.14] NO-ISSUE: Chore(Ci)
- [10a67c1e4](https://github.com/quay/quay/commit/10a67c1e4b525f6dccb59ce05379fea20179bd6a): allow branch prefix for cherrypicks ([#5150](https://github.com/quay/quay/issues/5150))
### [Redhat-3.14] NO-ISSUE: Ci(Lint)
- [6cfd89762](https://github.com/quay/quay/commit/6cfd89762e929cbe2d85ebc6182a93b1baf93e9e): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5147](https://github.com/quay/quay/issues/5147))
### [Redhat-3.14] NO-ISSUE: Fix(Ci)
- [4c30482f1](https://github.com/quay/quay/commit/4c30482f1ea5c8df114eb17595e7c515d276f6c0): Update requirements-build.txt ([#5247](https://github.com/quay/quay/issues/5247))
### [Redhat-3.14] Nginx
- [c263c2dc0](https://github.com/quay/quay/commit/c263c2dc01f32f48d3fe1b3eabc5a4b45b23446e): upgrading to 1.24 and removing server version (PROJQUAY-9060) ([#4897](https://github.com/quay/quay/issues/4897))
### [Redhat-3.14] PROJQUAY-10419: Deps
- [d0dcd6096](https://github.com/quay/quay/commit/d0dcd6096d8f21a50b0d8f7337369b5e9dfb96c2): Update lodash to version 4.17.23 ([#5167](https://github.com/quay/quay/issues/5167))
### [Redhat-3.14] PROJQUAY-10506: Deps
- [29838758f](https://github.com/quay/quay/commit/29838758fb2178c18733b67f5b41bb031056f944): upgrade of Authlib to 1.6.6  ([#5300](https://github.com/quay/quay/issues/5300))
### [Redhat-3.14] PROJQUAY-10542: Deps
- [a5f22d8f5](https://github.com/quay/quay/commit/a5f22d8f516e4b017c6c720fb8cd6e950647d237): updated axios version to 1.13.5 ([#5179](https://github.com/quay/quay/issues/5179))
### [Redhat-3.14] PROJQUAY-10549: Chore(Deps)
- [5db17f6c6](https://github.com/quay/quay/commit/5db17f6c669c52188fcb179aad469db20b5e75a2): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5183](https://github.com/quay/quay/issues/5183))
### [Redhat-3.14] PROJQUAY-10650: Deps
- [b456023de](https://github.com/quay/quay/commit/b456023deada367b616f0a18314377f836319eec): upgrade of minimatch to 3.1.5 ([#5222](https://github.com/quay/quay/issues/5222))
### [Redhat-3.14] PROJQUAY-10681: Chore(Deps)
- [818a30f21](https://github.com/quay/quay/commit/818a30f2170a96b76663e746a3e7ade4ef2a8738): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5278](https://github.com/quay/quay/issues/5278))
### [Redhat-3.14] PROJQUAY-10853: Deps
- [c5d837370](https://github.com/quay/quay/commit/c5d837370a8a4544f03d9159a022171e544c11c6): upgrade of Authlib to 1.6.7 ([#5334](https://github.com/quay/quay/issues/5334))
### [Redhat-3.14] Ui
- [f9932d92c](https://github.com/quay/quay/commit/f9932d92ca5bac4ad33bbda3438d1755dde0caf3): fix Popper positioning in FilterInput advanced search (PROJQUAY-9272) ([#4369](https://github.com/quay/quay/issues/4369))
- [7e5fa8bf0](https://github.com/quay/quay/commit/7e5fa8bf0c989bc29d5add18dfec95c04a0b1ba6): mark regex search test as skipped (PROJQUAY-9272) ([#4346](https://github.com/quay/quay/issues/4346))
- [7b7f47ce8](https://github.com/quay/quay/commit/7b7f47ce8f35389e9771dc743e5bbb8babf10338): show custom REGISTRY_TITLE on login page (PROJQUAY-9523) ([#4336](https://github.com/quay/quay/issues/4336))
- [5844e0141](https://github.com/quay/quay/commit/5844e01414c5b28b3e6be98ce57e1168e0637124): Add OAuth applications to UI (PROJQUAY-7737) ([#4279](https://github.com/quay/quay/issues/4279))
### [Redhat-3.14] Web
- [36d5d654c](https://github.com/quay/quay/commit/36d5d654c969c8d22078194cbab2d6ac09dac6dc): consolidate organization hooks and fix cache invalidation (PROJQUAY-9517) ([#4331](https://github.com/quay/quay/issues/4331))
- [ebbec69c8](https://github.com/quay/quay/commit/ebbec69c8d2b86844e7ed1cdafa2e902439a5205): make team name clickable in Teams View (PROJQUAY-9514) ([#4329](https://github.com/quay/quay/issues/4329))
### [Redhat-3.14] Workers(Quotaregistrysize)
- [27ca7f7ea](https://github.com/quay/quay/commit/27ca7f7ea3a86f7f49c0ae0caaa9d190d473f8e7): fixed wrong condition to run quotasizeworker from PROJQUAY-8086 (PROJQUAY-9460) ([#4315](https://github.com/quay/quay/issues/4315))
- [96b4b3488](https://github.com/quay/quay/commit/96b4b34881787c24637c000b430f22abe6813515): added to run quotasizeworker when SUPERUSERS are retrieved from LDAP (PROJQUAY-8086) ([#4283](https://github.com/quay/quay/issues/4283))

<a name="v3.14.5"></a>
## [v3.14.5] - 2025-09-03
### Deps
- [f595cd2ff](https://github.com/quay/quay/commit/f595cd2ff83267698e6bb80d1a1fd671094c8f7e): upgrading crypto and azure config-tool packages (PROJQUAY-9159) ([#4186](https://github.com/quay/quay/issues/4186))
### Konflux
- [9eae31544](https://github.com/quay/quay/commit/9eae315449d44c90bfc06417c2b8349fcc075d81): update rpms lockfile (PROJQUAY-0000) ([#4213](https://github.com/quay/quay/issues/4213))
- [56a3c3fa7](https://github.com/quay/quay/commit/56a3c3fa7e52c4703ccfcc8d8a9165a0b75af99d): build platforms (PROJQUAY-8804) ([#4197](https://github.com/quay/quay/issues/4197))
- [3fa8a935c](https://github.com/quay/quay/commit/3fa8a935cb0e87f3ffa5e0599c58ce883d9eb1c4): update to nodejs-22 (PROJQUAY-9279) ([#4195](https://github.com/quay/quay/issues/4195))
- [90cb62bf2](https://github.com/quay/quay/commit/90cb62bf253c17decee8d1dc0188cc418f699c5f): add additional base images (PROJQUAY-9279) ([#4187](https://github.com/quay/quay/issues/4187))
- [f5fbd7936](https://github.com/quay/quay/commit/f5fbd79360e2d0d0e025c87c94b464cd5a9c5eec): update rpm lock file (PROJQUAY-0000) ([#4183](https://github.com/quay/quay/issues/4183))
### [Redhat 3.14] Deps
- [8caa4ee2f](https://github.com/quay/quay/commit/8caa4ee2f924adf22b325c6055a2f0d578ddf2c7): update sha.js to 2.4.12 (PROJQUAY-9340) ([#4219](https://github.com/quay/quay/issues/4219))
### [Redhat-3.14] Db
- [a54248353](https://github.com/quay/quay/commit/a542483538c261745ccbbc6acb73b317d3704e93): enable WAL mode and other PRAGMA stmts for SQLite to avoid db locking during concurrent writes (PROJQUAY-8758) ([#4208](https://github.com/quay/quay/issues/4208))
### [Redhat-3.14] Deps
- [191867530](https://github.com/quay/quay/commit/191867530acebb1d9baa8d4d4bec10ef1d2de548): update cipher-base to version 1.0.6 (PROJQUAY-9334) ([#4225](https://github.com/quay/quay/issues/4225))
### [Redhat-3.14] Dockerfile
- [c85ebb44b](https://github.com/quay/quay/commit/c85ebb44bc642110fcd463de4bd0d2e8fea98404): update nodejs-16 to nodejs-18 (PROJQUAY-0000) ([#4178](https://github.com/quay/quay/issues/4178))
### [Redhat-3.14] Ldap
- [ca378de84](https://github.com/quay/quay/commit/ca378de84cb275264a18c10a64f2bd4b09ce66fd): Get federated login identifier and use that when checking user privileges in FederatedUserManager (PROJQUAY-8879) (PROJQUAY-5880) ([#4182](https://github.com/quay/quay/issues/4182))
### [Redhat-3.14] Quota
- [54cbf8d61](https://github.com/quay/quay/commit/54cbf8d6169cdff8527ff7f36b568b20e2b3f65d): only create notification if one doesn't already exist (PROJQUAY-8857) ([#4237](https://github.com/quay/quay/issues/4237))
### [Redhat-3.14] Ui
- [6e81ac64e](https://github.com/quay/quay/commit/6e81ac64ea7b8c83749dcd20be099e6c9a9f9317): conditionally rendering site unavailable message (PROJQUAY-7270) ([#4204](https://github.com/quay/quay/issues/4204))

<a name="v3.14.4"></a>
## [v3.14.4] - 2025-08-05
### Chore
- [b26f4709a](https://github.com/quay/quay/commit/b26f4709afbdf762e8cf9d02ac1a97bf971880f5): add hermetic param to run oci script (PROJQUAY-0000) ([#4170](https://github.com/quay/quay/issues/4170))
### Federationuser(Ldap)
- [7b2e13cc3](https://github.com/quay/quay/commit/7b2e13cc37ece2917d8344eb7aec3b646b0dcea5): avoid doing LDAP lookups for Robot accounts (PROJQUAY-5137) ([#4147](https://github.com/quay/quay/issues/4147))
### Konflux
- [30a661bf8](https://github.com/quay/quay/commit/30a661bf838dec0bc10d97ac814969df1ca84c3e): hermetic script (PROJQUAY-0000) ([#4135](https://github.com/quay/quay/issues/4135))
### Ui
- [88cae8af6](https://github.com/quay/quay/commit/88cae8af673e5b35acbef182b28c7569f3a446f2): Add Mirroring to ui (PROJQUAY-8886) ([#4130](https://github.com/quay/quay/issues/4130))
### [Redhat-3.14] Alembic
- [91d70fb1d](https://github.com/quay/quay/commit/91d70fb1d086e63a46b668459baa4bb442f45f15): Install certs during alembic migrations (PROJQUAY-9135) ([#4143](https://github.com/quay/quay/issues/4143))
### [Redhat-3.14] Api
- [ce2b2c149](https://github.com/quay/quay/commit/ce2b2c14989363d87774ded7cd1ca53b7cc61874): add missing read permissions for readonly superuser (PROJQUAY-9156) ([#4137](https://github.com/quay/quay/issues/4137))
### BREAKING CHANGE

LDAP lookup of robot accounts in the UI for granting permission has been dropped in context of permissions granting. This impacts Users from LDAP if they have not logged in to Quay already (pre provisioning) as a Federation User will only be available after logging in or being part of a Team.

* adding get_username

---------


<a name="v3.14.3"></a>
## [v3.14.3] - 2025-07-03
### Build
- [af89caf08](https://github.com/quay/quay/commit/af89caf084a32d0a6031b4f834586ec59ed451ce): Konflux 3.14 (PROJQUAY-8970) ([#4040](https://github.com/quay/quay/issues/4040))
### Cherrypick
- [3060c2b81](https://github.com/quay/quay/commit/3060c2b818c6898921d739f80921b356de92840e): updating hack script for gathering python dependencies on konflux (PROJQUAY-0000) ([#3977](https://github.com/quay/quay/issues/3977))
### Chore(Deps)
- [1d3326142](https://github.com/quay/quay/commit/1d332614222900fee360c7f08a971ddf50f3a750): update konflux references ([#4014](https://github.com/quay/quay/issues/4014))
- [bbf3a83f3](https://github.com/quay/quay/commit/bbf3a83f31c0d18c1f0a79e86869737b5ae46946): update konflux references ([#3913](https://github.com/quay/quay/issues/3913))
### Deps
- [4e2e0fd6f](https://github.com/quay/quay/commit/4e2e0fd6f6de2f3a475af8fccd912c5d9444c695): updating python protobuf (PROJQUAY-9081) ([#4096](https://github.com/quay/quay/issues/4096)) ([#4100](https://github.com/quay/quay/issues/4100))
- [97730e994](https://github.com/quay/quay/commit/97730e994f4fb9d5679fcb52610e57762c3c9942): downgrading maturin to 1.7.5 ([#4078](https://github.com/quay/quay/issues/4078))
- [b20cd9228](https://github.com/quay/quay/commit/b20cd9228eabfb1f0c3208425ef47a60d3a005f1): removing maturin ([#4077](https://github.com/quay/quay/issues/4077))
- [c0cba59d1](https://github.com/quay/quay/commit/c0cba59d19dd09bef23893ab7c2f91c2f6b7382f): updating setuptools-rust ([#4075](https://github.com/quay/quay/issues/4075))
### [Redhat-3.14] Build
- [e99eb3309](https://github.com/quay/quay/commit/e99eb330995afd1ef820c2dfb1bfd311fbcd5f6b): rpm lock for konflux builds (PROJQUAY-8930) ([#3947](https://github.com/quay/quay/issues/3947))
- [9779ee340](https://github.com/quay/quay/commit/9779ee3405ef5876c6215cd427f369b26224a039): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3968](https://github.com/quay/quay/issues/3968))
### [Redhat-3.14] Ci
- [551d7c994](https://github.com/quay/quay/commit/551d7c994a1d46b87c5b2f66dc0d3eae5338f1bb): fixing app type import (PROJQUAY-8991) ([#4034](https://github.com/quay/quay/issues/4034))
- [db8a7f402](https://github.com/quay/quay/commit/db8a7f4027424050ca8dbe4530da38573ea6c339): Oci fix (PROJQUAY-0000) ([#4027](https://github.com/quay/quay/issues/4027))
### [Redhat-3.14] Deps
- [24c853fa2](https://github.com/quay/quay/commit/24c853fa296a4c8e22e90b2ff071e00bd75d6976): update pbkfd2 to version 3.1.3 (PROJQUAY-9089) ([#4104](https://github.com/quay/quay/issues/4104))
- [a9311654c](https://github.com/quay/quay/commit/a9311654c5d6b79ee50acfd1d864641a533265eb): config-tool and setup tools packages (PROJQUAY-9015) ([#4059](https://github.com/quay/quay/issues/4059))
- [024bbc6a4](https://github.com/quay/quay/commit/024bbc6a464b04e38e576920251921d3aad0976c): updating cryptography (PROJQUAY-9008) ([#4052](https://github.com/quay/quay/issues/4052))
- [51087ff76](https://github.com/quay/quay/commit/51087ff76da4530a9a3d9b12412b66eb01b0988d): bump gunicorn (PROJQUAY-8726) ([#4049](https://github.com/quay/quay/issues/4049))
### [Redhat-3.14] Dockerfile
- [0025d9afa](https://github.com/quay/quay/commit/0025d9afa7263112702b5fccf9993f8c759e334e): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#4018](https://github.com/quay/quay/issues/4018))
### [Redhat-3.14] Proxycache
- [ba447a31c](https://github.com/quay/quay/commit/ba447a31ce74fa1d3bda1c7a5bf31bae49cf98c5): include hidden manifests when querying for child manifests on tag creation (PROJQUAY-8536) ([#4102](https://github.com/quay/quay/issues/4102))

<a name="v3.14.2"></a>
## [v3.14.2] - 2025-05-27
### Deps
- [283b0173f](https://github.com/quay/quay/commit/283b0173fd79288ad7f3c894bbf9c16b267acfa6): updating cffi ([#3951](https://github.com/quay/quay/issues/3951))
- [956cfc650](https://github.com/quay/quay/commit/956cfc6500ba7a80b9dcc62c58bb64a6aaf58db5): updating cython ([#3949](https://github.com/quay/quay/issues/3949))
- [075674fd3](https://github.com/quay/quay/commit/075674fd3fe208181cfc33f2a07878c1d6f88af5): upgrading gevent (PROJQUAY-8938) ([#3929](https://github.com/quay/quay/issues/3929))
### [Redhat-3.14] Bug
- [bb62ab045](https://github.com/quay/quay/commit/bb62ab045498729eaca41c8380ba541877f65ab2): make changes to taghistory page to accept manually entered date (PROJQUAY-8633) ([#3939](https://github.com/quay/quay/issues/3939))
### [Redhat-3.14] Build
- [d542f8f0e](https://github.com/quay/quay/commit/d542f8f0e19d7f2b55ba5725d8769d2e332dea50): add artifacts lockfile (PROJQUAY-8931) ([#3938](https://github.com/quay/quay/issues/3938))
### [Redhat-3.14] Proxycache(Permissions)
- [48cbcfb02](https://github.com/quay/quay/commit/48cbcfb02e8ad68ec95f6b10bbe45df5f26ecfff): CVE-2025-4374 (PROJQUAY-8892) ([#3944](https://github.com/quay/quay/issues/3944))

<a name="v3.14.1"></a>
## [v3.14.1] - 2025-05-12
### Chore
- [8738965b7](https://github.com/quay/quay/commit/8738965b7d71f89052eb302050b0c9ba0281e311): update moment version in cdn (PROJQUAY-8781) ([#3766](https://github.com/quay/quay/issues/3766)) ([#3812](https://github.com/quay/quay/issues/3812))
### Cve
- [5e6944581](https://github.com/quay/quay/commit/5e6944581ad3dd73b5d6d069ca4ce3e5806e850f): bumping cross-spawn to 6.0.6 and 7.0.6 (PROJQUAY-8849) ([#3829](https://github.com/quay/quay/issues/3829))
### [Redhat-3.14] Bug
- [b544aeb8b](https://github.com/quay/quay/commit/b544aeb8bd8e777eb8e46fa49222d2f2a1a8ad4e): Adding allow hidden flag while looking up for manifests (PROJQUAY-8536) ([#3806](https://github.com/quay/quay/issues/3806))
### [Redhat-3.14] Chore
- [418053caf](https://github.com/quay/quay/commit/418053caf7f9a2b6e7794d05c0362e7e636b8d8c): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3807](https://github.com/quay/quay/issues/3807))
- [4207c4ea4](https://github.com/quay/quay/commit/4207c4ea43938cff3175b6f21867e90f5c1ef24e): move github runners to ubuntu-22.04 (PROJQUAY-8805) ([#3789](https://github.com/quay/quay/issues/3789))
### [Redhat-3.14] Deps
- [1f65cbc30](https://github.com/quay/quay/commit/1f65cbc303400f5db07860441e411689c6899d58): updating angular to 1.6.4 (PROJQUAY-8781) ([#3874](https://github.com/quay/quay/issues/3874))
### [Redhat-3.14] Dockerfile
- [4909d6861](https://github.com/quay/quay/commit/4909d6861fc84d9c64bf450051e4d7b71157856a): dockerfile changes for konflux (PROJQUAY-8804) ([#3842](https://github.com/quay/quay/issues/3842))
### [Redhat-3.14] Gc
- [4eb62af35](https://github.com/quay/quay/commit/4eb62af354c74f888b04bd82c8ff1548791961bc): garbage collect manifests not targetted by any tags when deleting repository (PROJQUAY-8136) ([#3804](https://github.com/quay/quay/issues/3804))
### [Redhat-3.14] Logging
- [bee411854](https://github.com/quay/quay/commit/bee4118541cc5efac89f667fbae925e2b83f8b43): fix unreferenced variable from logging (PROJQUAY-8136) ([#3820](https://github.com/quay/quay/issues/3820))
### [Redhat-3.14] Nit
- [37dd0daff](https://github.com/quay/quay/commit/37dd0daffb47338350317a269c83b461e6c66b0d): change ModelCard to Model Card (PROJQUAY-8716) ([#3869](https://github.com/quay/quay/issues/3869))
### [Redhat-3.14] Proxy
- [ce7df1817](https://github.com/quay/quay/commit/ce7df181736d518a648d3cc83449abd446146f70): moving manifest check to after upstream manifest fetch (PROJQUAY-8536) ([#3816](https://github.com/quay/quay/issues/3816))
### [Redhat-3.14] Storage
- [ac1bc8b42](https://github.com/quay/quay/commit/ac1bc8b42e9303277e8061e5e9d08940f310b2d4): Increase proxy JWT expiry to 10 minutes (PROJQUAY-8894) ([#3867](https://github.com/quay/quay/issues/3867))
### [Redhat-3.14] Ui
- [e5a84e85a](https://github.com/quay/quay/commit/e5a84e85aaa27eae3eb802a22e5f57423ed6c755): render modelcard markdown tables (PROJQUAY-8680) ([#3758](https://github.com/quay/quay/issues/3758))
### [Redhat-3.14] [Feature] Storage
- [1d5155103](https://github.com/quay/quay/commit/1d5155103cf4e96605deaab0324405ea6db61ceb): Modify the STS S3 implementation of the storage backend to use Web Identity Tokens when available (PROJQUAY-8576) ([#3716](https://github.com/quay/quay/issues/3716))

<a name="v3.14.0"></a>
## [v3.14.0] - 2025-03-18
### Api
- [d49db6ab1](https://github.com/quay/quay/commit/d49db6ab147d010c879117aab44644e104ae5401): override flask application function to catch error (PROJQUAY-8026) ([#3344](https://github.com/quay/quay/issues/3344))
- [92d1a31ac](https://github.com/quay/quay/commit/92d1a31aceab11fa08d94c738cfdd51c8e90d4c4): allowing superuser to read catalog endpoint (PROJQUAY-8023) ([#3310](https://github.com/quay/quay/issues/3310))
- [f7560486d](https://github.com/quay/quay/commit/f7560486d805335fefa35381d07d8117426d639b): put /superuser/users/<username> will now show up in swagger (PROJQUAY-7579) ([#3299](https://github.com/quay/quay/issues/3299))
### Auth
- [1fac4cb6b](https://github.com/quay/quay/commit/1fac4cb6b0ac153096b0bc2b1dda9529e7f0a776): Remove robot references from scopes list (PROJQUAY-8269) ([#3426](https://github.com/quay/quay/issues/3426))
- [1b27dd3c0](https://github.com/quay/quay/commit/1b27dd3c0124114cdbd388c9e73f3c00fb9a66ae): Implement is_restricted_user for federated auth systems (PROJQUAY-8208) ([#3400](https://github.com/quay/quay/issues/3400))
### Autoprune
- [409d464cc](https://github.com/quay/quay/commit/409d464ccab84d622c97be06847f78cddf1be256): order policies by method before execution (PROJQUAY-8104) ([#3334](https://github.com/quay/quay/issues/3334))
- [d39a6f06c](https://github.com/quay/quay/commit/d39a6f06c3c4b336ed922026f7919b83bbc26b66): fix tags returned by autoprune worker (PROJQUAY-8070) ([#3314](https://github.com/quay/quay/issues/3314))
### Build(Deps)
- [42f0078a9](https://github.com/quay/quay/commit/42f0078a911ae745cd274d37a30b98d2d5f0f8d1): bump netaddr from 0.7.19 to 1.3.0 in requirements.txt (PROJQUAY-8222) ([#3399](https://github.com/quay/quay/issues/3399))
- [ece794e69](https://github.com/quay/quay/commit/ece794e69dbfa89953e9553a5a57a27024c43eb8): bump jmespath from 0.9.4 to 1.0.1 in requirements.txt (PROJQUAY-7031) ([#3390](https://github.com/quay/quay/issues/3390))
- [1934f6b25](https://github.com/quay/quay/commit/1934f6b253af3756241e79334e2970aad0aa05a8): bump werkzeug from 3.0.3 to 3.0.6 ([#3364](https://github.com/quay/quay/issues/3364))
- [aace99c31](https://github.com/quay/quay/commit/aace99c317f07cf55fe90ad22081dcc40c2a73eb): bump cookie and socket.io in /config-tool/pkg/lib/editor ([#3317](https://github.com/quay/quay/issues/3317))
- [de2daadca](https://github.com/quay/quay/commit/de2daadcad0368cf4a39c8fe5b4e0f0cda72bba0): bump cookie and express in /web ([#3313](https://github.com/quay/quay/issues/3313))
- [236faf4d9](https://github.com/quay/quay/commit/236faf4d960afbefb134308f956e1f3f69aa1126): bump golang.org/x/crypto from 0.25.0 to 0.28.0 in /config-tool ([#3308](https://github.com/quay/quay/issues/3308))
- [212cb8074](https://github.com/quay/quay/commit/212cb807413324cb8d3ee096906c6b89a7fa26e7): bump stripe from 5.5.0 to 11.0.0 ([#3293](https://github.com/quay/quay/issues/3293))
- [2341309ee](https://github.com/quay/quay/commit/2341309ee16a6da189b61ed42cdffd592d5d73d0): bump google.golang.org/protobuf from 1.31.0 to 1.33.0 in /config-tool ([#2756](https://github.com/quay/quay/issues/2756))
- [52bae0cfc](https://github.com/quay/quay/commit/52bae0cfc5885c8cb80dd22f6159f49533d13f72): bump body-parser and express ([#3208](https://github.com/quay/quay/issues/3208))
- [84fc3161f](https://github.com/quay/quay/commit/84fc3161f89d46bf502f5a73cdfdca865d84a448): bump body-parser and express in /web ([#3260](https://github.com/quay/quay/issues/3260))
- [5eb9edfb0](https://github.com/quay/quay/commit/5eb9edfb0c01ce1f04600be26062c3d3192186ad): bump rollup from 2.70.2 to 2.79.2 in /web ([#3259](https://github.com/quay/quay/issues/3259))
### Build(Deps-Dev)
- [7426137de](https://github.com/quay/quay/commit/7426137de4760b77e400e3331de4b4b0f4e8d889): bump body-parser from 1.19.0 to 1.20.3 in /config-tool/pkg/lib/editor ([#3213](https://github.com/quay/quay/issues/3213))
- [a99778927](https://github.com/quay/quay/commit/a99778927f2eaeb668cfe945e60d33e63abd7ad1): bump webpack from 5.88.2 to 5.95.0 in /config-tool/pkg/lib/editor ([#3263](https://github.com/quay/quay/issues/3263))
- [c4387e6b4](https://github.com/quay/quay/commit/c4387e6b489eb549575466f369adb5d58736a360): bump webpack from 5.76.0 to 5.95.0 in /web ([#3264](https://github.com/quay/quay/issues/3264))
### Chore
- [2141e9644](https://github.com/quay/quay/commit/2141e96448e430f6e5162f81c90a94e6b6491af2): Change in the CIDR for Z ([#3693](https://github.com/quay/quay/issues/3693))
- [f88cacf38](https://github.com/quay/quay/commit/f88cacf388ac7c51a4185b7c068ecb8fcfd113d3): corrected error budget left calculations (PROJQUAY-8506) ([#3695](https://github.com/quay/quay/issues/3695))
- [3ee5d4dbc](https://github.com/quay/quay/commit/3ee5d4dbcab211860521fa80f895c5aed42980bd): corrected Invalid Json Formatting (PROJQUAY-8506) ([#3686](https://github.com/quay/quay/issues/3686))
- [3fc83c618](https://github.com/quay/quay/commit/3fc83c618c18aa42f38d48a564d5140080699b76): Updated push pull SLO panels (PROJQUAY-8506) ([#3685](https://github.com/quay/quay/issues/3685))
- [b450fa5a7](https://github.com/quay/quay/commit/b450fa5a7e0b19f1190509c6831e7f5ee5dce1c0): Added SLO dashboards based on ALB metrics (PROJQUAY-8506)  ([#3684](https://github.com/quay/quay/issues/3684))
- [2844bddbd](https://github.com/quay/quay/commit/2844bddbdaa5500e626f3e00e2409d2eb81bb0a5): updated target group names in stage dashboard (PROJQUAY-8506) ([#3672](https://github.com/quay/quay/issues/3672))
- [87481aa83](https://github.com/quay/quay/commit/87481aa836284c2e8279f834511c9e6158162981): Added pull-push SLI panel based on ALB datapoints (PROJQUAY-8506) ([#3647](https://github.com/quay/quay/issues/3647))
- [abcf94536](https://github.com/quay/quay/commit/abcf94536b1c8bc5cb778f441ad1c362af06f668): Filtering repeatPassword in debuglogs (PROJQUAY-8559) ([#3659](https://github.com/quay/quay/issues/3659))
- [65f08a5b6](https://github.com/quay/quay/commit/65f08a5b651799fbf1eea0532de4890917a0845f): fix for wide open ssh for vsi for Z ([#3591](https://github.com/quay/quay/issues/3591))
- [55d2bf8d4](https://github.com/quay/quay/commit/55d2bf8d4a6a1861dede5d7d1a865d9f27042faf): update thresholds for SLO error budgets (PROJQUAY-0000) ([#3632](https://github.com/quay/quay/issues/3632))
- [b48e1b47a](https://github.com/quay/quay/commit/b48e1b47adddece1268a8ea00a9aec5305ee90e2): added test for proxy cache (PROJQUAY-8440) ([#3610](https://github.com/quay/quay/issues/3610))
- [4cf52586b](https://github.com/quay/quay/commit/4cf52586b922c8e2db9068f3415b2f17e3d60245): update setup.py ([#3569](https://github.com/quay/quay/issues/3569))
- [367aee17f](https://github.com/quay/quay/commit/367aee17f0c528f3cc0352dab508e29609d16dfd): update setup.py ([#3565](https://github.com/quay/quay/issues/3565))
- [a4292cc2b](https://github.com/quay/quay/commit/a4292cc2b49a2cb5f6e4a8bf998462333eee2413): Fix for ci-nightly failure for s390x ([#3558](https://github.com/quay/quay/issues/3558))
- [7fa4bcf8f](https://github.com/quay/quay/commit/7fa4bcf8f98411b987b25d34c55bc571cc8941f7): Bump config-tool to go 1.21 ([#3265](https://github.com/quay/quay/issues/3265))
### Chore: Revert "Cve
- [de9f42c2c](https://github.com/quay/quay/commit/de9f42c2ccd1d504ca5594d1612afbbd10082417): upgrade elasticsearch and elasticsearch-dsl to 8.13.0 (PROJQUAY-6962)" (PROJQUAY-6962) ([#3449](https://github.com/quay/quay/issues/3449))
### Conf(Nginx)
- [005959657](https://github.com/quay/quay/commit/0059596572189b4cba2955149358102e3b192576): change forwarded header removing host (PROJQUAY-8024) ([#3327](https://github.com/quay/quay/issues/3327))
### Config
- [ce11c87a8](https://github.com/quay/quay/commit/ce11c87a8e865d0f61ce71f6c872dcfc3e6218a2): adding builder db host param (PROJQUAY-8184) ([#3371](https://github.com/quay/quay/issues/3371))
### Configtool
- [6e8855bc1](https://github.com/quay/quay/commit/6e8855bc16e456ed69072959f112a560f3f56faf): update go-jose package to 4.0.2 (PROJQUAY-6850) ([#3413](https://github.com/quay/quay/issues/3413))
### Cve
- [c32841ea9](https://github.com/quay/quay/commit/c32841ea9a48573d2abae8c329ba05f6a5a26f70): updated async version and dependencies to 3.5.6 (PROJQUAY-7469) ([#3446](https://github.com/quay/quay/issues/3446))
- [85fa6fc50](https://github.com/quay/quay/commit/85fa6fc501a056bd2043e8d2e5f476dae276fca4): upgrade elliptic version to 6.5.7 (PROJQUAY-7595) ([#3437](https://github.com/quay/quay/issues/3437))
- [fb95c9057](https://github.com/quay/quay/commit/fb95c90574cc5eb77ccebebe20b0cc670205373f): upgrade elasticsearch and elasticsearch-dsl to 8.13.0 (PROJQUAY-6962) ([#3418](https://github.com/quay/quay/issues/3418))
### Dashboard
- [a4649ff1f](https://github.com/quay/quay/commit/a4649ff1fcf7ac4a0dbda2262f88fb18d10553a6): add usage dashboard for grafana (PROJQUAY-8509) ([#3658](https://github.com/quay/quay/issues/3658))
- [395d7d6b1](https://github.com/quay/quay/commit/395d7d6b1e5d0a8e527ebac372d08bcd65e9e557): update quayio slo dashboard with new 5xx panels (PROJQUAY-8455) ([#3581](https://github.com/quay/quay/issues/3581))
- [f5ba272e8](https://github.com/quay/quay/commit/f5ba272e8c5d8996c588bb03e521e210e61612c0): update grafana dashboard (PROJQUAY-8455) ([#3578](https://github.com/quay/quay/issues/3578))
### Dep
- [f0907c806](https://github.com/quay/quay/commit/f0907c806d626c9859e77d848180318ca033207c): updating css-loader to 6.11.0 (PROJQUAY-8297) ([#3537](https://github.com/quay/quay/issues/3537))
- [9ad68b64a](https://github.com/quay/quay/commit/9ad68b64a4d825651ed182841d5758b244cfc467): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3536](https://github.com/quay/quay/issues/3536))
- [c171a4e7c](https://github.com/quay/quay/commit/c171a4e7cec13240a543468ddf72ce36287a78d8): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3529](https://github.com/quay/quay/issues/3529))
- [831319e3b](https://github.com/quay/quay/commit/831319e3b4147c2f69223ec3ee2057638e110e06): adding fallback for process/browser as dependency of axios update (PROJQUAY-7657) ([#3499](https://github.com/quay/quay/issues/3499))
- [aefc89ae5](https://github.com/quay/quay/commit/aefc89ae51cc22d07bd6072c40463fd3b0823705): updating axios (PROJQUAY-7657) ([#3462](https://github.com/quay/quay/issues/3462))
### Deps
- [37d65f77c](https://github.com/quay/quay/commit/37d65f77c8f5c22fe2f2d128d26e0cc46854f745): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3629](https://github.com/quay/quay/issues/3629))
- [5d65a7052](https://github.com/quay/quay/commit/5d65a705254b00fe678ffdb0041463be729fb4b8): downgrading cryptography ([#3492](https://github.com/quay/quay/issues/3492))
- [dc8fe198b](https://github.com/quay/quay/commit/dc8fe198b17130bcaba4d4c52491adaa61af5f51): adding maturin to build deps (PROJQUAY-8308) ([#3488](https://github.com/quay/quay/issues/3488))
- [2901c3067](https://github.com/quay/quay/commit/2901c3067f7fda7aaa6fce85e111f1acdb09ff48): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3420](https://github.com/quay/quay/issues/3420))
- [a2f02db8c](https://github.com/quay/quay/commit/a2f02db8ca38c05ead54ae0091f95b6c1f2e24e0): bump protobuf (PROJQUAY-7970) ([#3331](https://github.com/quay/quay/issues/3331))
- [54e59cf86](https://github.com/quay/quay/commit/54e59cf865b29f0fa3e7e2bd6f915471002a4c46): bump jsrsasign (PROJQUAY-6615) ([#3284](https://github.com/quay/quay/issues/3284))
### Endpoints(Repository)
- [5fdb881b0](https://github.com/quay/quay/commit/5fdb881b0ee15b80446c71f31f5b570c6694e023): fixing repository return with starred repos to paged response (PROJQUAY-8450) ([#3580](https://github.com/quay/quay/issues/3580))
### Gc
- [b674c7cfc](https://github.com/quay/quay/commit/b674c7cfc4f7ef3d53e2526c4f5ffc0e4dabef95): Allow setting a deleted repo name's suffix (PROJQUAY-8408) ([#3563](https://github.com/quay/quay/issues/3563))
- [6c10313ee](https://github.com/quay/quay/commit/6c10313eea7b1691580f848e83cfd89e34aefaba): allow setting the repositorygc queueitems' availability (PROJQUAY-8408) ([#3551](https://github.com/quay/quay/issues/3551))
- [d28d2b00f](https://github.com/quay/quay/commit/d28d2b00f89cdbfed5d141e0efc32fa5671ed21a): fix fk constraint violation tag delete (PROJQUAY-8006) ([#3271](https://github.com/quay/quay/issues/3271))
### Grafana
- [c51e171d1](https://github.com/quay/quay/commit/c51e171d1e77f6b8d41e050adc258f7ae2216b2d): update the slo dashboard (PROJQUAY-8455) ([#3592](https://github.com/quay/quay/issues/3592))
- [f869c27ff](https://github.com/quay/quay/commit/f869c27fff0b3ba8298c93ad3f8746f98cac57d8): updating dashboard sources (PROJQUAY-8410) ([#3552](https://github.com/quay/quay/issues/3552))
### Logs
- [77bc70a63](https://github.com/quay/quay/commit/77bc70a6371364f7d95267dfcca14e7f5a619f6a): Audit export logs requests (PROJQUAY-7679) ([#3146](https://github.com/quay/quay/issues/3146))
### Marketplace
- [52f3e3841](https://github.com/quay/quay/commit/52f3e384131f2d1e4dcd2e15601d2e1170cc27b0): handle exception thrown by stripe when customer has no subscription (PROJQUAY-8431) ([#3603](https://github.com/quay/quay/issues/3603))
- [f69716b86](https://github.com/quay/quay/commit/f69716b8677822e1ad053117c931473c71a14574): splittable sku for MW02702 (PROJQUAY-8151) ([#3389](https://github.com/quay/quay/issues/3389))
- [3b3b11269](https://github.com/quay/quay/commit/3b3b1126901c714d9ba82997dcb2b774d9d96f8a): remove database lookup when retrieving customer ids (PROJQUAY-8017) ([#3302](https://github.com/quay/quay/issues/3302))
### Minor
- [653191709](https://github.com/quay/quay/commit/653191709ec9ec26d1aa264b3e54343946acf977): removed unused properties from Pull SLO (PROJQUAY-8506) ([#3688](https://github.com/quay/quay/issues/3688))
- [2926372c6](https://github.com/quay/quay/commit/2926372c6ae79cf2725f2a03acde74f8dac79a6e): added missing sign for var ([#3687](https://github.com/quay/quay/issues/3687))
### Nginx
- [9fa48ea37](https://github.com/quay/quay/commit/9fa48ea376260a2562d5e33a187f5ea68268a86a): Increase the number and size of proxy buffers (PROJQUAY-6950) ([#3303](https://github.com/quay/quay/issues/3303))
### Notifications
- [296b5f35c](https://github.com/quay/quay/commit/296b5f35c30c16cd7d9066182ef3bfdae551d7c8): fetch autoprune tags with multiple policies for image expiry notification (PROJQUAY-8117) ([#3340](https://github.com/quay/quay/issues/3340))
### Oci
- [f7f4fbcbd](https://github.com/quay/quay/commit/f7f4fbcbdea48f3f041c2affc796bf92ad4bb4c2): fix nested index parsing (PROJQUAY-8272) ([#3427](https://github.com/quay/quay/issues/3427))
### Registry
- [f27c5750e](https://github.com/quay/quay/commit/f27c5750e9a72436043f0afc3c3280a953fa6e3c): add missing annotations property to OCIIndex datatype (PROJQUAY-8131) ([#3357](https://github.com/quay/quay/issues/3357))
### Revert "Build(Deps)
- [eb234d629](https://github.com/quay/quay/commit/eb234d629e349901557afb2915a7fbb0baaecd63): bump stripe from 5.5.0 to 11.0.0 ([#3293](https://github.com/quay/quay/issues/3293))" ([#3304](https://github.com/quay/quay/issues/3304))
### Revert "Util
- [3b739cf4d](https://github.com/quay/quay/commit/3b739cf4d2444761bb397d58ce3fc776843556fc): parse forwarded headers for ip (PROJQUAY-8444)" ([#3568](https://github.com/quay/quay/issues/3568))
### Storage
- [ad3423e22](https://github.com/quay/quay/commit/ad3423e2235053135ba5b827e41632b051f5c54a): fix format error (PROJQUAY-8610) ([#3697](https://github.com/quay/quay/issues/3697))
- [c85221771](https://github.com/quay/quay/commit/c85221771cd7e2a3d9874514bb1b6bd0ba22554e): Redirect in network request to return s3 signed URL (PROJQUAY-8489) ([#3590](https://github.com/quay/quay/issues/3590))
- [2cb83bc71](https://github.com/quay/quay/commit/2cb83bc71c5dae965f3b82c779ce965f0fcf7791): Add akamai storage provider (PROJQUAY-7238) ([#2898](https://github.com/quay/quay/issues/2898))
- [4bd036b6c](https://github.com/quay/quay/commit/4bd036b6c503cecf52a5c7e83f9a6c6185f6f548): add namespace filter to direct download responses (PROJQUAY-8147) ([#3363](https://github.com/quay/quay/issues/3363))
### Storage(Cloudfront)
- [e2dbce043](https://github.com/quay/quay/commit/e2dbce04394ba28654f66d9d1ec423d6ca60aa9e): fixed presign uri for multi-region (PROJQUAY-8532) ([#3666](https://github.com/quay/quay/issues/3666))
### Teamsync
- [70a0edef5](https://github.com/quay/quay/commit/70a0edef5bbec7099683e41c8e43fc2929f4a8dd): peewee integrity error check on teamsync (PROJQUAY-7747) ([#3550](https://github.com/quay/quay/issues/3550))
### Ui
- [5f8ca041e](https://github.com/quay/quay/commit/5f8ca041e75ab985c6c7c44b07f189251e33cdfe): implement change to render modelcard stored in layers (PROJQUAY-8642) ([#3692](https://github.com/quay/quay/issues/3692))
- [4c5b2d50c](https://github.com/quay/quay/commit/4c5b2d50c5b751966a7d55a4654c107130467ac2): Expand support for customized footer links (PROJQUAY-5648) ([#3556](https://github.com/quay/quay/issues/3556))
- [4663a9de4](https://github.com/quay/quay/commit/4663a9de4478db1caa8ea145284039211bc55875): adding under_maintenance state to status indicator (PROJQUAY-8507) ([#3609](https://github.com/quay/quay/issues/3609))
- [32b8702b9](https://github.com/quay/quay/commit/32b8702b9c471569ec9c4186c4fc6f03f10de3a1): fixing cypress flake (PROJQUAY-8352) ([#3509](https://github.com/quay/quay/issues/3509))
- [5f2afe53f](https://github.com/quay/quay/commit/5f2afe53fb0185c1b38e4e2448127717ab133667): updated the description on the role permission for admin role (PROJQUAY-8298) ([#3481](https://github.com/quay/quay/issues/3481))
- [813be12ea](https://github.com/quay/quay/commit/813be12ea79a139e12c249035e1649fb66fcb403): Add proxy cache config UI to org settings (PROJQUAY-7697) ([#3388](https://github.com/quay/quay/issues/3388))
- [961e7c40e](https://github.com/quay/quay/commit/961e7c40ec7a3770e094d296c6d297072390e455): removing bootbox ([#3415](https://github.com/quay/quay/issues/3415))
- [08d8922e5](https://github.com/quay/quay/commit/08d8922e544baa9b5aade972ac1d58b0260c0bf3): tag expiration settings support year values (PROJQUAY-8171) ([#3370](https://github.com/quay/quay/issues/3370))
- [2815424b7](https://github.com/quay/quay/commit/2815424b72a320bbeb8b6639281626abea2b625c): Render namespace values for <SelectOption> dropdown under Create Repository modal (PROJQUAY-8118) ([#3356](https://github.com/quay/quay/issues/3356))
- [96eb824ba](https://github.com/quay/quay/commit/96eb824ba4b82fe6359314eb7378edf22054e30c): show user autoprune policies under repo autoprune policies tab (PROJQUAY-8093) ([#3359](https://github.com/quay/quay/issues/3359))
- [9f72e2efd](https://github.com/quay/quay/commit/9f72e2efd9b0422b5025d05fc3ccd2db36593a15): Update regex pattern helper text for validating team name (PROJQUAY-8110) ([#3353](https://github.com/quay/quay/issues/3353))
- [8ec1badb4](https://github.com/quay/quay/commit/8ec1badb43f9bffdcfbcdb66cddc4dd1775e38b4): conditionally support custom tag expiration durations (PROJQUAY-6700) ([#3341](https://github.com/quay/quay/issues/3341))
- [e71b50b99](https://github.com/quay/quay/commit/e71b50b9923082af8672204e9cc9797df2431262): add entry for robot federation config (PROJQUAY-8050) ([#3316](https://github.com/quay/quay/issues/3316))
- [ec61139e9](https://github.com/quay/quay/commit/ec61139e98d8a67c463eccaa1d2e36f29d189ee9): clear state on delete autoprune policies (PROJQUAY-8003) ([#3277](https://github.com/quay/quay/issues/3277))
- [a032e009a](https://github.com/quay/quay/commit/a032e009a5fdbf39d31d5291d2d16ea839be16af): adding tag pattern to audit logs in namespace policy list (PROJQUAY-8002) ([#3273](https://github.com/quay/quay/issues/3273))
- [6ba997715](https://github.com/quay/quay/commit/6ba9977157c286475dfd65dbf8ad4c81e86fffe6): show all auto-pruning policies for namespace (PROJQUAY-7975) ([#3262](https://github.com/quay/quay/issues/3262))
### Util
- [40e2eaa4d](https://github.com/quay/quay/commit/40e2eaa4daf60caa6a6f9d194ed242453d3fb2ae): parse forwarded headers for ip (PROJQUAY-8444) ([#3566](https://github.com/quay/quay/issues/3566))
### Validator
- [09a99f41c](https://github.com/quay/quay/commit/09a99f41c238a7f64455817a7dbac909c1f378d9): Remove logging of database password (PROJQUAY-8059) ([#3332](https://github.com/quay/quay/issues/3332))
### Worker
- [8d835a9a9](https://github.com/quay/quay/commit/8d835a9a947dac958fd69bb6ba2a536bb27766ef): include orgs in reconciler runs (PROJQUAY-8431) ([#3560](https://github.com/quay/quay/issues/3560))
### [Redhat-3.14] Api
- [ff9b0bfb2](https://github.com/quay/quay/commit/ff9b0bfb26108458747afad2eec248e037ebd6c8): looking up layer by artifact type (PROJQUAY-8644) ([#3703](https://github.com/quay/quay/issues/3703))
### [Redhat-3.14] Bug
- [f17e1f942](https://github.com/quay/quay/commit/f17e1f94210170ed63fff7af024e38aa6e5564a2): Fix security url template variable (PROJQUAY-8650) ([#3719](https://github.com/quay/quay/issues/3719))

<a name="v3.13.11"></a>
## [v3.13.11] - 2026-03-09
### Build
- [cd9234cd4](https://github.com/quay/quay/commit/cd9234cd4c6be5f7e3e8351080dea77eba11392a): move quay to python 3.12 for redhat 3.13 (PROJQUAY-10269) ([#4849](https://github.com/quay/quay/issues/4849))
### Chore
- [4cb49dca0](https://github.com/quay/quay/commit/4cb49dca0e2c0cb377779a06fece9f0629fb0bfc): remove tekton files (PROJQUAY-0000) ([#4955](https://github.com/quay/quay/issues/4955))
### Deps
- [52a450117](https://github.com/quay/quay/commit/52a4501173067c4c3e0d63bc434c164ba5ef6232): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10360) ([#4963](https://github.com/quay/quay/issues/4963))
- [c7c005ad6](https://github.com/quay/quay/commit/c7c005ad68ecac6fd290e412bf898f3c8327c85f): upgrade of qs to 6.14.1 (PROJQUAY-10101) ([#4914](https://github.com/quay/quay/issues/4914))
- [7aa8d84d9](https://github.com/quay/quay/commit/7aa8d84d938cbba2e9cda5cc1ce309c161d0646c): updated node-forge version (PROJQUAY-9978) ([#4807](https://github.com/quay/quay/issues/4807))
- [051e54099](https://github.com/quay/quay/commit/051e540991f358ff3693c749a4b60632c0e935bb): updated jws package to 4.0.1 (PROJQUAY-10123) ([#4813](https://github.com/quay/quay/issues/4813))
### [Redhat-3.13] Chore
- [e51d4d731](https://github.com/quay/quay/commit/e51d4d73107a6d7db1c847852792ac03531b4107): work around tox-docker gateway IP detection failure ([#5070](https://github.com/quay/quay/issues/5070))
### [Redhat-3.13] Chore(Deps)
- [0504ebe01](https://github.com/quay/quay/commit/0504ebe01cf1bbae124666210755a2a01e8a9f19): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10008) ([#4827](https://github.com/quay/quay/issues/4827))
### [Redhat-3.13] Deps
- [ac9de108b](https://github.com/quay/quay/commit/ac9de108b98c746001f82436218371da7c8820d6): upgrade of cryptography from 42.0.5 to 46.0.5 (PROJQUAY-10530) ([#5101](https://github.com/quay/quay/issues/5101))
- [04856ca8b](https://github.com/quay/quay/commit/04856ca8b08025ee5b7d3802dc109fb0e80b9441): Update trove-classifiers to 2025.9.11.17 (PROJQUAY-10085) ([#4902](https://github.com/quay/quay/issues/4902))
- [9e6330046](https://github.com/quay/quay/commit/9e6330046a47fdbe36eb99e1060a81a7cce2a5b2): Update setuptools-scm to 9.2.0 (PROJQUAY-10085) ([#4892](https://github.com/quay/quay/issues/4892))
- [4dfe2768f](https://github.com/quay/quay/commit/4dfe2768f194486a1cd6191eb83f67c51112a430): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4883](https://github.com/quay/quay/issues/4883))
- [8b9f9541d](https://github.com/quay/quay/commit/8b9f9541df677f03f7abee7af7931c98af3621bc): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4876](https://github.com/quay/quay/issues/4876))
- [daa2f0e71](https://github.com/quay/quay/commit/daa2f0e716a3d0cd871e801bb46dcbd16775143c): updating setuptools-rust ([#4855](https://github.com/quay/quay/issues/4855))
### [Redhat-3.13] Fix(Ui)
- [f2bc0d817](https://github.com/quay/quay/commit/f2bc0d8172f48dfd729d87ee6b88bde6a5ae77ac): Remove local dev test configs (PROJQUAY-9774) ([#4784](https://github.com/quay/quay/issues/4784))
### [Redhat-3.13] Init
- [023a7f682](https://github.com/quay/quay/commit/023a7f68237dd441ab00d57e5c752ce4d9f4c4e8): dynamically looking up python user base (PROJQUAY-9011) ([#4928](https://github.com/quay/quay/issues/4928))
### [Redhat-3.13] NO-ISSUE
- [3fb4575d1](https://github.com/quay/quay/commit/3fb4575d180af7ebbe5c1c765f8d1393f5a4e2f9): Update setuptool to 78.1.1 and requirements-build.txt ([#5271](https://github.com/quay/quay/issues/5271))
### [Redhat-3.13] NO-ISSUE: Chore(Ci)
- [af142b75d](https://github.com/quay/quay/commit/af142b75d5a59e51759b9f88d9913acdaafbe201): allow branch prefix for cherrypicks ([#5152](https://github.com/quay/quay/issues/5152))
### [Redhat-3.13] NO-ISSUE: Ci(Lint)
- [e02c67f45](https://github.com/quay/quay/commit/e02c67f4574a221e30c6ac65741f6649c7ad9f0b): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5149](https://github.com/quay/quay/issues/5149))
### [Redhat-3.13] NO-ISSUE: Fix(Ci)
- [900e40cbd](https://github.com/quay/quay/commit/900e40cbddd5491e926ef16f05ea2c5050593d43): Update requirements-build.txt ([#5249](https://github.com/quay/quay/issues/5249))
### [Redhat-3.13] Nginx
- [f3f7c5f52](https://github.com/quay/quay/commit/f3f7c5f52cb068d6fcde564260e2aafb16ab7b6b): upgrading to 1.24 and removing server version (PROJQUAY-9060) ([#4896](https://github.com/quay/quay/issues/4896))
### [Redhat-3.13] PROJQUAY-10419: Deps
- [d50c50c9b](https://github.com/quay/quay/commit/d50c50c9b002867c987e980781d50a27d230d91e): Update lodash to version 4.17.23 ([#5168](https://github.com/quay/quay/issues/5168))
### [Redhat-3.13] PROJQUAY-10506: Deps
- [ba0a059ac](https://github.com/quay/quay/commit/ba0a059acb4401db85c8f5cb8b651f09c434cb21): upgrade of Authlib to 1.6.6  ([#5302](https://github.com/quay/quay/issues/5302))
### [Redhat-3.13] PROJQUAY-10541: Deps
- [a4ff85464](https://github.com/quay/quay/commit/a4ff85464c14de0011fdb3aacf9da2daf7b5f31e): updated axios version to 1.13.5 ([#5180](https://github.com/quay/quay/issues/5180))
### [Redhat-3.13] PROJQUAY-10548: Chore(Deps)
- [eeb7c4c2f](https://github.com/quay/quay/commit/eeb7c4c2fab386975fab5a1b7f3200d439ae21bf): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5184](https://github.com/quay/quay/issues/5184))
### [Redhat-3.13] PROJQUAY-10649: Deps
- [b284d025b](https://github.com/quay/quay/commit/b284d025beaaea73b29a52a5754c7c1eefc4800b): upgrade of minimatch to 3.1.5 ([#5224](https://github.com/quay/quay/issues/5224))
### [Redhat-3.13] PROJQUAY-10680: Chore(Deps)
- [f14b6eac3](https://github.com/quay/quay/commit/f14b6eac35af1b0883316b12ce774f3d1cecde61): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5280](https://github.com/quay/quay/issues/5280))
### [Redhat-3.13] PROJQUAY-10852: Deps
- [5c0c3307a](https://github.com/quay/quay/commit/5c0c3307a4f418c8ad6a2103c5323520f4731507): upgrade of Authlib to 1.6.7 ([#5335](https://github.com/quay/quay/issues/5335))

<a name="v3.13.10"></a>
## [v3.13.10] - 2025-11-20
### [Redhat-3.13] Deps
- [22f843c23](https://github.com/quay/quay/commit/22f843c232fd6ea6ad8282f9796e840fde05ddbc): update Authlib to version 1.6.5 (PROJQUAY-9442) ([#4350](https://github.com/quay/quay/issues/4350))

<a name="v3.13.9"></a>
## [v3.13.9] - 2025-09-17
### [Redhat 3.13] Deps
- [156e60b38](https://github.com/quay/quay/commit/156e60b38df2428c20d33a509088407fb0166943): update sha.js to 2.4.12 (PROJQUAY-9341) ([#4220](https://github.com/quay/quay/issues/4220))
### [Redhat-3.13] Deps
- [f8084d9c8](https://github.com/quay/quay/commit/f8084d9c826e4b5cdccce016c19c333ad075af43): update cipher-base to version 1.0.6 (PROJQUAY-9335) ([#4226](https://github.com/quay/quay/issues/4226))

<a name="v3.13.8"></a>
## [v3.13.8] - 2025-08-19

<a name="v3.13.7"></a>
## [v3.13.7] - 2025-07-08
### Build
- [81b18893f](https://github.com/quay/quay/commit/81b18893f133485d7192e3455c7a9cb440153591): Konflux 3.13 (PROJQUAY-8969) ([#4032](https://github.com/quay/quay/issues/4032))
### Cherrypick
- [fad2b7453](https://github.com/quay/quay/commit/fad2b74539a582d3d6439e114cb3f2255b909201): updating hack script for gathering python dependencies on konflux (PROJQUAY-0000) ([#3979](https://github.com/quay/quay/issues/3979))
### Chore(Deps)
- [8410a2423](https://github.com/quay/quay/commit/8410a2423006802e54855ad5ad84fe928d54f961): update konflux references ([#3915](https://github.com/quay/quay/issues/3915))
### [Redhat-3.13] Build
- [f0ace5436](https://github.com/quay/quay/commit/f0ace54367964f6ff811c89d6f3343fc8b50df09): add artifacts lockfile (PROJQUAY-8931) ([#3937](https://github.com/quay/quay/issues/3937))
- [81c585bb7](https://github.com/quay/quay/commit/81c585bb701ec699e01a641458f6babafdef2334): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3980](https://github.com/quay/quay/issues/3980))
- [211f6bac7](https://github.com/quay/quay/commit/211f6bac7315d8119620e7aa0cd65e522e376efc): rpm lock for konflux builds (PROJQUAY-8930) ([#3985](https://github.com/quay/quay/issues/3985))
### [Redhat-3.13] Ci
- [8b2d10a4c](https://github.com/quay/quay/commit/8b2d10a4c8f03812e7921a107cbd31da339fafe8): fixing app type import (PROJQUAY-8991) ([#4035](https://github.com/quay/quay/issues/4035))
- [35b3f7e0f](https://github.com/quay/quay/commit/35b3f7e0fec35ccb3f9699eda4721dea601c2282): Oci fix (PROJQUAY-0000) ([#4026](https://github.com/quay/quay/issues/4026))
### [Redhat-3.13] Deps
- [172c3e493](https://github.com/quay/quay/commit/172c3e493eebaf1aff176eb6f511c0b9fc73eb03): update pbkdf2 to version 3.1.3 (PROJQUAY-9090) ([#4112](https://github.com/quay/quay/issues/4112))
### [Redhat-3.13] Dockerfile
- [6b5564cb4](https://github.com/quay/quay/commit/6b5564cb4ec77d38bb287f0ae460541fba3ef084): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#4017](https://github.com/quay/quay/issues/4017))

<a name="v3.13.6"></a>
## [v3.13.6] - 2025-05-27
### Chore
- [aa8a9bd00](https://github.com/quay/quay/commit/aa8a9bd0035b0c266bef4cca705e2e991d9d0210): update moment version in cdn (PROJQUAY-8781) ([#3766](https://github.com/quay/quay/issues/3766)) ([#3813](https://github.com/quay/quay/issues/3813))
### Deps
- [250505060](https://github.com/quay/quay/commit/250505060aee82669d8ae58763b201b17f3fe1c6): updating cffi and cython ([#3956](https://github.com/quay/quay/issues/3956))
- [f1854f5b4](https://github.com/quay/quay/commit/f1854f5b407fe50a5ffe83de4ecb46c2f7c72252): upgrading gevent (PROJQUAY-8938) ([#3930](https://github.com/quay/quay/issues/3930))
- [eb31b4120](https://github.com/quay/quay/commit/eb31b412049f2c6dbddd412790e94842e5b70bf5): updating angular to 1.6.4 (PROJQUAY-8781) ([#3872](https://github.com/quay/quay/issues/3872)) ([#3876](https://github.com/quay/quay/issues/3876))
### [Redhat-3.13] Bug
- [b679d505d](https://github.com/quay/quay/commit/b679d505decbc763215998a00cbad3dc757f6e32): make changes to taghistory page to accept manually entered date (PROJQUAY-8633) ([#3940](https://github.com/quay/quay/issues/3940))
### [Redhat-3.13] Dockerfile
- [cb6db7b07](https://github.com/quay/quay/commit/cb6db7b0789a70cdb3f02c8fb660b8664e7ef65f): dockerfile changes for konflux (PROJQUAY-8804) ([#3827](https://github.com/quay/quay/issues/3827))
### [Redhat-3.13] Proxycache(Permissions)
- [77d1273d1](https://github.com/quay/quay/commit/77d1273d160d1edb105324679f7d2c54e0e9c40d): CVE-2025-4374 (PROJQUAY-8892) ([#3945](https://github.com/quay/quay/issues/3945))
### [Redhat-3.13] Storage
- [1017438c5](https://github.com/quay/quay/commit/1017438c537bdfbba20f3643e711ec0e8969327b): Increase proxy JWT expiry to 10 minutes (PROJQUAY-8894) ([#3866](https://github.com/quay/quay/issues/3866))

<a name="v3.13.5"></a>
## [v3.13.5] - 2025-04-29
### Storage
- [48691d648](https://github.com/quay/quay/commit/48691d648ffad9242e26cbcc5201209c95dcc040): Modify the STS S3 implementation of the storage backend to use Web Identity Tokens when available (PROJQUAY-8692) ([#3715](https://github.com/quay/quay/issues/3715))
### [Redhat-3.13] Api
- [0a4e248ec](https://github.com/quay/quay/commit/0a4e248ecb59cd5a083575f9097cb6355d5db3e3): put /superuser/users/<username> will now show up in swagger (PROJQUAY-7579) ([#3702](https://github.com/quay/quay/issues/3702))
### [Redhat-3.13] Bug
- [b85b5e3cc](https://github.com/quay/quay/commit/b85b5e3cc66c3505634561efc832c4cf84018058): Adding allow hidden flag while looking up for manifests (PROJQUAY-8536) ([#3726](https://github.com/quay/quay/issues/3726))
### [Redhat-3.13] Chore
- [361b95d80](https://github.com/quay/quay/commit/361b95d801e71a8d5a47d39abaade449825e9eba): move github runners to ubuntu-22.04 (PROJQUAY-8805) ([#3790](https://github.com/quay/quay/issues/3790))
- [bdd7f8942](https://github.com/quay/quay/commit/bdd7f89428f3301f2dc165a9cf691c479aa419fe): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3710](https://github.com/quay/quay/issues/3710))
- [460f4f845](https://github.com/quay/quay/commit/460f4f845199fa419bfaaafae0c3d98ea3d09420): Change in the CIDR for Z ([#3696](https://github.com/quay/quay/issues/3696))
### [Redhat-3.13] Cve
- [0d9221b4a](https://github.com/quay/quay/commit/0d9221b4afbc92a35e79ac068857832ba8442ef4): bumping cross-spawn to 6.0.6 and 7.0.6 (PROJQUAY-8210) ([#3832](https://github.com/quay/quay/issues/3832))
- [0efff5ff7](https://github.com/quay/quay/commit/0efff5ff7623080ebdc7414782f4ef98e568f475): upgrade elliptic version to 6.5.7 (PROJQUAY-7595) ([#3769](https://github.com/quay/quay/issues/3769))
### [Redhat-3.13] Deps
- [88a70d0cc](https://github.com/quay/quay/commit/88a70d0cccd99ab25b78dbd9e1527d3e38be6e19): bump gunicorn (PROJQUAY-8726) ([#3732](https://github.com/quay/quay/issues/3732))
### [Redhat-3.13] Gc
- [992225e04](https://github.com/quay/quay/commit/992225e0484786d696f62f18dfb4678fc702a604): garbage collect manifests not targetted by any tags when deleting repository (PROJQUAY-8136) ([#3805](https://github.com/quay/quay/issues/3805))
### [Redhat-3.13] Logging
- [74e56e143](https://github.com/quay/quay/commit/74e56e14382ac3005ae4e3d4b33c840a06f0acd8): fix unreferenced variable from logging (PROJQUAY-8136) ([#3821](https://github.com/quay/quay/issues/3821))
### [Redhat-3.13] Proxy
- [24ae19ddf](https://github.com/quay/quay/commit/24ae19ddfddf1e7510812f467c326268b5f7ab02): moving manifest check to after upstream manifest fetch (PROJQUAY-8536) ([#3815](https://github.com/quay/quay/issues/3815))

<a name="v3.13.4"></a>
## [v3.13.4] - 2025-02-07
### Deps
- [0915dcd10](https://github.com/quay/quay/commit/0915dcd10788875e8851094a05daf87583c91338): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3631](https://github.com/quay/quay/issues/3631))
### [Redhat-3.13] Chore
- [fceab15a5](https://github.com/quay/quay/commit/fceab15a5b6a2c566efd364e10836ce1ed2800ec): fix for wide open ssh for vsi for Z ([#3644](https://github.com/quay/quay/issues/3644))
### [Redhat-3.13] Endpoints(Repository)
- [4eb740503](https://github.com/quay/quay/commit/4eb740503f62d7cfb5b2c24eaa69842f93780e89): fixing repository return with starred repos to paged response (PROJQUAY-8450) ([#3600](https://github.com/quay/quay/issues/3600))
### [Redhat-3.13] Ui
- [96ff97e7d](https://github.com/quay/quay/commit/96ff97e7dfaa5d06f9d17631b5cb180096363f6d): adding under_maintenance state to status indicator (PROJQUAY-8507) ([#3625](https://github.com/quay/quay/issues/3625))

<a name="v3.13.3"></a>
## [v3.13.3] - 2025-01-10
### [Redhat-3.13] Dep
- [b1870400c](https://github.com/quay/quay/commit/b1870400c160034404a20ff3c969adc8baa25637): updating css-loader to 6.11.0 (PROJQUAY-8297) ([#3545](https://github.com/quay/quay/issues/3545))
- [b433afeed](https://github.com/quay/quay/commit/b433afeedfea3a299b115c66a1b1ec64a57965e4): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3544](https://github.com/quay/quay/issues/3544))
- [03e7a1d9c](https://github.com/quay/quay/commit/03e7a1d9c7c291f56fed959b4dcfb888d26f9794): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3531](https://github.com/quay/quay/issues/3531))
### [Redhat-3.13] Teamsync
- [68fa008d5](https://github.com/quay/quay/commit/68fa008d51d7b7fd46e905e9a6190315d17adff1): peewee integrity error check on teamsync (PROJQUAY-7747) ([#3557](https://github.com/quay/quay/issues/3557))
### [Redhat-3.13] Ui
- [cfd93edaf](https://github.com/quay/quay/commit/cfd93edafecef03a244c877ee52c5b275a307d1f): fixing cypress flake (PROJQUAY-8352) ([#3510](https://github.com/quay/quay/issues/3510))

<a name="v3.13.2"></a>
## [v3.13.2] - 2024-12-10
### [Redhat-3.13] Auth
- [2c38a0854](https://github.com/quay/quay/commit/2c38a0854f198807b15ee1382d77499c1f9d6df3): Implement is_restricted_user for federated auth systems (PROJQUAY-8208) ([#3459](https://github.com/quay/quay/issues/3459))
- [96e3f3b06](https://github.com/quay/quay/commit/96e3f3b06be6098bd84bced5bcc03e70ed02ff5a): Remove robot references from scopes list (PROJQUAY-8269) ([#3458](https://github.com/quay/quay/issues/3458))
### [Redhat-3.13] Dep
- [5702a0f1b](https://github.com/quay/quay/commit/5702a0f1bd3601a222a91d11489b4ee49fbb90b1): updating axios (PROJQUAY-7657) ([#3465](https://github.com/quay/quay/issues/3465))
### [Redhat-3.13] Deps
- [620171295](https://github.com/quay/quay/commit/620171295069e362c5f8df737e0639bf7b9c3c6a): downgrading cryptography ([#3493](https://github.com/quay/quay/issues/3493))
- [4c02c1105](https://github.com/quay/quay/commit/4c02c1105cd8a04a69afe4375e7b0dd7394cf1e2): adding maturin to build deps (PROJQUAY-8308) ([#3489](https://github.com/quay/quay/issues/3489))
- [9b83bd6b9](https://github.com/quay/quay/commit/9b83bd6b9f99cdb9472272f8b69d2d2a74bc46ce): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3442](https://github.com/quay/quay/issues/3442))
- [046b16eac](https://github.com/quay/quay/commit/046b16eacbf9fe6995c684c4322249c2ea4840fb): bump protobuf (PROJQUAY-7970) ([#3422](https://github.com/quay/quay/issues/3422))
### [Redhat-3.13] Ui
- [e97bbca8a](https://github.com/quay/quay/commit/e97bbca8a080259f320b6c97654be68f2165c937): Add proxy cache config UI to org settings (PROJQUAY-7697) ([#3428](https://github.com/quay/quay/issues/3428))
- [331779469](https://github.com/quay/quay/commit/33177946911a1d6157c5ba7c27551c80f66b5685): removing bootbox ([#3416](https://github.com/quay/quay/issues/3416))

<a name="v3.13.1"></a>
## [v3.13.1] - 2024-11-14
### [Redhat-3.13] Api
- [56d5b76b9](https://github.com/quay/quay/commit/56d5b76b9c0f3e2ff4233dce553002e4e918879c): allowing superuser to read catalog endpoint (PROJQUAY-8023) ([#3402](https://github.com/quay/quay/issues/3402))
### [Redhat-3.13] Build(Deps)
- [bdcd27965](https://github.com/quay/quay/commit/bdcd27965f0c7d616cda321ba8e3162d2c731c50): bump jmespath from 0.9.4 to 1.0.1 in requirements.txt (PROJQUAY-7031) ([#3392](https://github.com/quay/quay/issues/3392))
- [9de00c4ad](https://github.com/quay/quay/commit/9de00c4adf93b290266f1931ca7148350ec73ffb): bump werkzeug from 3.0.3 to 3.0.6 ([#3373](https://github.com/quay/quay/issues/3373))
### [Redhat-3.13] Conf(Nginx)
- [f3d3c86b6](https://github.com/quay/quay/commit/f3d3c86b6977a4c22006de592c9eb305ca8d71d5): change forwarded header removing host (PROJQUAY-8024) ([#3386](https://github.com/quay/quay/issues/3386))
### [Redhat-3.13] Ui
- [1e5a519a6](https://github.com/quay/quay/commit/1e5a519a602739c706f161fbfdcda3132eba980e): Update regex pattern helper text for validating team name (PROJQUAY-8110) ([#3354](https://github.com/quay/quay/issues/3354))
- [8418b7aa7](https://github.com/quay/quay/commit/8418b7aa79d8c6c3f0d84b53af0b43ddbd25dabe): Render namespace values for <SelectOption> dropdown under Create Repository modal (PROJQUAY-8118) ([#3361](https://github.com/quay/quay/issues/3361))

<a name="v3.13.0"></a>
## [v3.13.0] - 2024-10-24
### Api
- [6da65c500](https://github.com/quay/quay/commit/6da65c500349722f826d5145359204d623cdb397): adding tag_pattern to autoprune API (PROJQUAY-7668) ([#3188](https://github.com/quay/quay/issues/3188))
- [475cba8c5](https://github.com/quay/quay/commit/475cba8c5bdf7cc4436575c8813ee9f65f2f74d1): Add tag deletion endpoint for v2 api (PROJQUAY-7599) ([#3128](https://github.com/quay/quay/issues/3128))
- [4899ebd6c](https://github.com/quay/quay/commit/4899ebd6c7ab7d56d4b0e4830ab829380ae85668): allow refining search with an organization (PROJQUAY-7244) ([#2901](https://github.com/quay/quay/issues/2901))
- [9523fc1fe](https://github.com/quay/quay/commit/9523fc1fe7cbacf0a59ab0ef89e3362734ab790b): feature flagging global readonly superuser check (PROJQUAY-7550) ([#3088](https://github.com/quay/quay/issues/3088))
- [ec64325ed](https://github.com/quay/quay/commit/ec64325edd0356471c7c3bbb4ddbc1e2f6959904): adding global readonly user to list repo endpoint (PROJQUAY-7446) ([#3072](https://github.com/quay/quay/issues/3072))
- [b78a74642](https://github.com/quay/quay/commit/b78a746426603cbd253d1b6e533e691f3145b9a1): adding token to global readonly user list robots (PROJQUAY-7177) ([#3073](https://github.com/quay/quay/issues/3073))
- [9dc83f26c](https://github.com/quay/quay/commit/9dc83f26cc993ae6ce10d6e3d4c2b7f04da5d6f4): adding global readonly superuser to superuser endpoints (PROJQUAY-7449) ([#3070](https://github.com/quay/quay/issues/3070))
- [cad8326d4](https://github.com/quay/quay/commit/cad8326d4a1e72a59b4f1bbea70d9e95d4105d24): adding permissions for global readonly superuser (PROJQUAY-7177) ([#2993](https://github.com/quay/quay/issues/2993))
### Audit
- [6318be721](https://github.com/quay/quay/commit/6318be721d645e3053ccb926c58a8351d392c02b): fix auto-prune audit logging (PROJQUAY-7423) ([#3056](https://github.com/quay/quay/issues/3056))
### Autoprune
- [f327551cc](https://github.com/quay/quay/commit/f327551cccea0d2a9f26fff7e6246ce8bffd182e): support multiple organization and repository policies (PROJQUAY-7695) ([#3209](https://github.com/quay/quay/issues/3209))
### Bug
- [28d18428b](https://github.com/quay/quay/commit/28d18428bd04aa8ddce40773a0f893c631d34db9): fixing NaN value error for quota displayed on member org page (PROJQUAY-6465) ([#3224](https://github.com/quay/quay/issues/3224))
- [43e649641](https://github.com/quay/quay/commit/43e6496419a1df3e14d696c977063fd238859e1a): too strict validateTeamName regex (PROJQUAY-7606) ([#3126](https://github.com/quay/quay/issues/3126))
- [3c8ed17b1](https://github.com/quay/quay/commit/3c8ed17b171b9923f35e9b9b8ff30dd00baa1f95): Fix UI x-axis display (PROJQUAY-7467) ([#3066](https://github.com/quay/quay/issues/3066))
- [b0a3856c5](https://github.com/quay/quay/commit/b0a3856c5a2a07bfce7c1f6a04163f1d539876b0): Fix UI x-axis display (PROJQUAY-7467) ([#3053](https://github.com/quay/quay/issues/3053))
### Build(Deps)
- [e2ca92c4e](https://github.com/quay/quay/commit/e2ca92c4e81d934c9086f71d6d7e74e229384627): bump socket.io-parser and karma ([#3257](https://github.com/quay/quay/issues/3257))
- [3181dfc93](https://github.com/quay/quay/commit/3181dfc93ef3ca9133635d67fdabe2d1e8456935): reverting back the support for s390x which has been removed temporarily(PROJECTQUAY-7960) ([#3180](https://github.com/quay/quay/issues/3180))
- [8eda97704](https://github.com/quay/quay/commit/8eda97704e378b1fb4dd2949f41b112726e414a7): bump webob from 1.8.6 to 1.8.8 ([#3141](https://github.com/quay/quay/issues/3141))
- [5d1d03c6b](https://github.com/quay/quay/commit/5d1d03c6b5b6762dab25ca7bfeaa49a4a6483a37): bump setuptools from 68.2.2 to 71.1.0 ([#3062](https://github.com/quay/quay/issues/3062))
- [e8384163a](https://github.com/quay/quay/commit/e8384163aa6465a99e1cc1a3522a1fb75e310802): bump golang.org/x/crypto from 0.24.0 to 0.25.0 in /config-tool ([#3002](https://github.com/quay/quay/issues/3002))
- [81bb272a8](https://github.com/quay/quay/commit/81bb272a874441087792ed78938ffcfb3a20bbca): bump zipp from 3.17.0 to 3.19.2 ([#3025](https://github.com/quay/quay/issues/3025))
### Build(Deps-Dev)
- [3e5ee77ff](https://github.com/quay/quay/commit/3e5ee77ff001880a2896edc9e5552b8d8fba8248): bump bencode-py from 2.1.0 to 4.0.0 ([#2382](https://github.com/quay/quay/issues/2382))
### Chore
- [850512ebe](https://github.com/quay/quay/commit/850512ebefdd039ec749969b58f857db6f1a5bcf): Update README.md ([#3155](https://github.com/quay/quay/issues/3155))
- [3e1f17189](https://github.com/quay/quay/commit/3e1f1718958f1bfc99601bbc46fae06c19e0a4a0): Fix prepare-release.yaml to properly modify changelog URL ([#3127](https://github.com/quay/quay/issues/3127))
- [f66574bc7](https://github.com/quay/quay/commit/f66574bc7f45c5e6f80fe8609be70a9e4a963332): change docker-compose to 'docker compose' ([#3109](https://github.com/quay/quay/issues/3109))
### Config
- [edf159007](https://github.com/quay/quay/commit/edf159007ebbb17d1c34091b7835a258acaf50bc): enable the referrers api by default (PROJQUAY-7499) ([#3048](https://github.com/quay/quay/issues/3048))
### Configtool
- [b8b75a932](https://github.com/quay/quay/commit/b8b75a932f9ffe72e3ed551086298ae266b0069b): default namespace autoprune policy validation (PROJQUAY-7407) ([#3026](https://github.com/quay/quay/issues/3026))
### Cypress
- [b1de06938](https://github.com/quay/quay/commit/b1de06938b173f0fe702b315fbad9810e7ded22f): fix flake test (PROJQUAY-7624) ([#3137](https://github.com/quay/quay/issues/3137))
### Db
- [27d7c149b](https://github.com/quay/quay/commit/27d7c149b94be33ab44bf082d084d541eece20c3): adding immutable column to tag table (PROJQUAY-7777) ([#3195](https://github.com/quay/quay/issues/3195))
- [4c15712a8](https://github.com/quay/quay/commit/4c15712a82e96e3ab94ee9cf685d137d0ec8b4fa): fixing alembic migration (PROJQUAY-7493) ([#3044](https://github.com/quay/quay/issues/3044))
### Deps
- [b2ba1e560](https://github.com/quay/quay/commit/b2ba1e560514d559958fbd3b3a78a904e6753c31): bump certifi (PROJQUAY-7620) ([#3241](https://github.com/quay/quay/issues/3241))
- [0a1d97463](https://github.com/quay/quay/commit/0a1d97463f58be6968adcc8371e7fc32c4d84df6): Bump werkzeug to 3.0.3 (PROJQUAY-7142) ([#3179](https://github.com/quay/quay/issues/3179))
- [e04fddaf1](https://github.com/quay/quay/commit/e04fddaf16eb311ce65e35071a9f64b2bbe6dfbe): bump PyMySQL version (PROJQUAY-7251) ([#3113](https://github.com/quay/quay/issues/3113))
### Events
- [6dbfdf05c](https://github.com/quay/quay/commit/6dbfdf05c53d08a388176ba56a48785ce25ccec6): fix notification methods for image expiry events (PROJQUAY-7487) ([#3054](https://github.com/quay/quay/issues/3054))
- [6b9a96863](https://github.com/quay/quay/commit/6b9a96863f2f1b6ea17da8bac316847990e4d11f): Expose notification rerun time interval in a variable (PROJQUAY-7441) ([#3009](https://github.com/quay/quay/issues/3009))
### Featureflag
- [13f6cd590](https://github.com/quay/quay/commit/13f6cd590c85a98e4019947c460f8423827916c9): add feature flag for image expiry trigger (PROJQUAY-7460) ([#3007](https://github.com/quay/quay/issues/3007))
### Health
- [84249a153](https://github.com/quay/quay/commit/84249a153b7dc51a249d3a9f9363df26e23b9b1e): Add statement timeout to health check (PROJQUAY-7950) ([#3228](https://github.com/quay/quay/issues/3228))
### Init
- [b6d51e7a0](https://github.com/quay/quay/commit/b6d51e7a080b811f7bd6e4d5a2c5bfc16d7e9341): adding Postgres cert install to entrypoint (PROJQUAY-7694) ([#3229](https://github.com/quay/quay/issues/3229))
### Logging
- [647083158](https://github.com/quay/quay/commit/6470831587c11049bbe6924e5483f4aeec551239): hide entries when debuglog is set to false and add missing worker names (PROJQUAY-6562) ([#3193](https://github.com/quay/quay/issues/3193))
- [5d91a7dae](https://github.com/quay/quay/commit/5d91a7dae3866855d8b166a50e0d72ed6acecd2d): hide entries when debuglog is set to false and add missing worker names (PROJQUAY-6562) ([#3160](https://github.com/quay/quay/issues/3160))
- [f6c781dc3](https://github.com/quay/quay/commit/f6c781dc30d606d59845b9327850ccd21a7f5722): reduce noise in quay logs and add missing worker names (PROJQUAY-6562) ([#2697](https://github.com/quay/quay/issues/2697))
### Mirror
- [bf03190f4](https://github.com/quay/quay/commit/bf03190f463e02053f074ce7345f43a574a67baf): increase char length in repo mirror config for externalregistrypassword (PROJQUAY-7430) ([#3028](https://github.com/quay/quay/issues/3028))
### Nginx
- [78e9a3b6b](https://github.com/quay/quay/commit/78e9a3b6b861ce279caec5cc91cd603e6e36f034): revert [#3098](https://github.com/quay/quay/issues/3098) (PROJQUAY-7573) ([#3129](https://github.com/quay/quay/issues/3129))
- [c597c2b9e](https://github.com/quay/quay/commit/c597c2b9e32ed9f417b5eaeb5ff3db7a39517df1): set proxy_read_timeout on manifests endpoint (PROJQUAY-7573) ([#3112](https://github.com/quay/quay/issues/3112))
- [aa4968c9c](https://github.com/quay/quay/commit/aa4968c9c61a43a2b2bbec7ff1af6119aeb3dfde): dropping x-forwarded-host (PROJQUAY-7563) ([#3089](https://github.com/quay/quay/issues/3089))
- [912ce8c81](https://github.com/quay/quay/commit/912ce8c81422957c2078e7fa006dd0f91dc6449e): increasing keepalive timeout for manifests endpoint (PROJQUAY-7573) ([#3098](https://github.com/quay/quay/issues/3098))
- [f4711b3ce](https://github.com/quay/quay/commit/f4711b3cececde72e39cd3ee329623c34e8623e3): add email confirm route to new web ui (PROJQUAY-7444) ([#3038](https://github.com/quay/quay/issues/3038))
### Oauth
- [69f140f7b](https://github.com/quay/quay/commit/69f140f7b7310db047f668c77d5d6d21320c56c9): clarifying message on creating oauth token (PROJQUAY-7434) ([#3036](https://github.com/quay/quay/issues/3036))
- [916aff690](https://github.com/quay/quay/commit/916aff690c57637675325536768d0cdaeb46e074): logging assign oauth action to audit logs (PROJQUAY-7431) ([#3033](https://github.com/quay/quay/issues/3033))
- [49e45c47a](https://github.com/quay/quay/commit/49e45c47a36fb95b38c9f394e3738cd59e354582): adding check for assignment uuid when creating token (PROJQUAY-7457) ([#3004](https://github.com/quay/quay/issues/3004))
### Oldui
- [3c19150d9](https://github.com/quay/quay/commit/3c19150d9b3adc126fa2800d8bb397655a3d323e): Fix horizontal scrolling on vulnerability reports (PROJQUAY-7686) ([#3153](https://github.com/quay/quay/issues/3153))
### Registry
- [dde4dde03](https://github.com/quay/quay/commit/dde4dde03dd47b57d17b93b95ca84c7b8519f724): fix missing exception import (PROJQUAY-7598) ([#3122](https://github.com/quay/quay/issues/3122))
- [35a04fdac](https://github.com/quay/quay/commit/35a04fdace5083fb76035228a519798e65e288ed): return 400 instead of 404 for manifest errors on referrers api (PROJQUAY-7523) ([#3071](https://github.com/quay/quay/issues/3071))
- [1452d1aed](https://github.com/quay/quay/commit/1452d1aed0e30ca9471a95b9ccddd2eee3c33b5c): hidden tag should be included when checking a manifest's referrers (PROJQUAY-7519) ([#3051](https://github.com/quay/quay/issues/3051))
- [fdb36d243](https://github.com/quay/quay/commit/fdb36d2435b36b60c905e780ad86c132571c7a90): add artifact types and annotations to referrers index response (PROJQUAY-7481) ([#3047](https://github.com/quay/quay/issues/3047))
- [32890207d](https://github.com/quay/quay/commit/32890207da59a64365e6024a2a43ccf9d3f2de53): index manifest artifact type for filtering (PROJQUAY-7471) ([#3035](https://github.com/quay/quay/issues/3035))
### Revert "Audit
- [9d37de42f](https://github.com/quay/quay/commit/9d37de42fea788206ced86d1f85cc1771b699c80): fix auto-prune audit logging (PROJQUAY-7423)" ([#3065](https://github.com/quay/quay/issues/3065))
### Robots
- [e9161cb3a](https://github.com/quay/quay/commit/e9161cb3ae10a7332833470a3b397ac40e9023de): Add robot federation for keyless auth (PROJQUAY-7803) ([#3207](https://github.com/quay/quay/issues/3207))
### Secscan
- [0ad0da6f0](https://github.com/quay/quay/commit/0ad0da6f0490fe6aeb48ca3e9c09bd81f7b69e59): Move secscan worker queries to read-only replica (PROJQUAY-7682) ([#3151](https://github.com/quay/quay/issues/3151))
- [3cfe2b9bb](https://github.com/quay/quay/commit/3cfe2b9bb814ff0e7a9658fa51421437a8f00693): add option to have securityworkers require lock (PROJQUAY-7661) ([#3142](https://github.com/quay/quay/issues/3142))
### Security
- [c49ba1725](https://github.com/quay/quay/commit/c49ba1725ae060f2282f7b97cb2b1423e5a5a127): change timeout for vulnerability requests (PROJQUAY-7751) ([#3194](https://github.com/quay/quay/issues/3194))
### Storage
- [bb054bfef](https://github.com/quay/quay/commit/bb054bfefa40ed87d62aa993dcfbbce0553678c9): prevent registry worker crash for large layers (PROJQUAY-7603) ([#3123](https://github.com/quay/quay/issues/3123))
- [62e42f8f5](https://github.com/quay/quay/commit/62e42f8f54350196ee5e0fee5edc80b18a2a4cb1): Disable pushes on registry (PROJQUAY-6870) ([#2755](https://github.com/quay/quay/issues/2755))
### Storage(RadosGWStorage)
- [27ebc40c9](https://github.com/quay/quay/commit/27ebc40c91dae09b5025fc09dc648a637c576b01): add Region to RadosGWStorage for multi-zone setups (PROJQUAY-7300) ([#2928](https://github.com/quay/quay/issues/2928))
### Storage(StorageClasses)
- [6a7beacb9](https://github.com/quay/quay/commit/6a7beacb92558f8df9acbac32285e23da6f8f259): Presign v2/v4 stsfix (PROJQUAY-7689) ([#3154](https://github.com/quay/quay/issues/3154))
- [0b894199c](https://github.com/quay/quay/commit/0b894199cdccfca9831b11d56c5f73874b68a55a): support changing signature version for pre-signed URL (PROJQUAY-7491) ([#3041](https://github.com/quay/quay/issues/3041))
### Task
- [40499d861](https://github.com/quay/quay/commit/40499d861bcde9e618be56e5a35181b81d551096): Temporary remove s390x support (PROJQUAY-7673) ([#3140](https://github.com/quay/quay/issues/3140))
### Ui
- [c87d852f9](https://github.com/quay/quay/commit/c87d852f9356fc9e156bc855860eeec94b197f82): fix confirm username modal loop (PROJQUAY-7982) ([#3254](https://github.com/quay/quay/issues/3254))
- [a2919e4db](https://github.com/quay/quay/commit/a2919e4db54e76a749ece9bb37a5c0da91d1477b): add enable/disable team sync for log kinds (PROJQUAY-7388) ([#2982](https://github.com/quay/quay/issues/2982))
- [06a816dd4](https://github.com/quay/quay/commit/06a816dd448819e7191b1420d4d7ddae206bfa7f): removing image expiry trigger option for old ui (PROJQUAY-7735) ([#3173](https://github.com/quay/quay/issues/3173))
- [17e368c10](https://github.com/quay/quay/commit/17e368c109a433b91fd4e1ed0e9cd49c3f52a7ce): assign OAuth token to user form checks (PROJQUAY-7433) ([#3043](https://github.com/quay/quay/issues/3043))
- [854046d90](https://github.com/quay/quay/commit/854046d904e74dc9a99131ac00bfb7608ec8c1e1): adding message that registry wide autoprune has been enabled (PROJQUAY-7452) ([#3042](https://github.com/quay/quay/issues/3042))
- [638b0a019](https://github.com/quay/quay/commit/638b0a0195be3dbc2e4af64e1326622e22615374): add search bar for usage logs (PROJQUAY-7109) ([#2955](https://github.com/quay/quay/issues/2955))
- [02c72115a](https://github.com/quay/quay/commit/02c72115a29ec27d29aef91ce652ce2c838a3104): show image expiry trigger in usage logs (PROJQUAY-7466) ([#3018](https://github.com/quay/quay/issues/3018))
- [1bff53e6a](https://github.com/quay/quay/commit/1bff53e6a39248b63443e4637bbb9c2b4acdae3c): add helper text for input (PROJQUAY-7442) ([#3015](https://github.com/quay/quay/issues/3015))
- [0cdd254ce](https://github.com/quay/quay/commit/0cdd254ce104cf7c1b7b1056a151b51c7ee7b0cf): fix for negative integers in image expiry days (PROJQUAY-7442) ([#3013](https://github.com/quay/quay/issues/3013))
### Webhook
- [176e1c934](https://github.com/quay/quay/commit/176e1c934dd1a48940cee006544902aa008cb48d): Fix failure in sending webhook POST requests (PROJQUAY-7468) ([#3020](https://github.com/quay/quay/issues/3020))
### [Redhat-3.13] Autoprune
- [3a9984f39](https://github.com/quay/quay/commit/3a9984f3992b7e21a847e1cc4dc66a3ff55bb9af): order policies by method before execution (PROJQUAY-8104) ([#3336](https://github.com/quay/quay/issues/3336))
- [4b710091a](https://github.com/quay/quay/commit/4b710091af7c09b71e4ef248f83c01e3b2729a22): fix tags returned by autoprune worker (PROJQUAY-8070) ([#3321](https://github.com/quay/quay/issues/3321))
### [Redhat-3.13] Build(Deps)
- [b19ec20fb](https://github.com/quay/quay/commit/b19ec20fb6c7f4887bdfcedd25d6ae524a1b3a1c): bump cookie and socket.io in /config-tool/pkg/lib/editor ([#3351](https://github.com/quay/quay/issues/3351))
- [eb6f9583e](https://github.com/quay/quay/commit/eb6f9583e2dbd5fd901602616f2c115414bd4f73): bump cookie and express in /web ([#3319](https://github.com/quay/quay/issues/3319))
- [39f12c891](https://github.com/quay/quay/commit/39f12c891a9a9c06a48e1d19f0b060f4822af05f): bump golang.org/x/crypto from 0.25.0 to 0.28.0 in /config-tool ([#3312](https://github.com/quay/quay/issues/3312))
- [b4adf2073](https://github.com/quay/quay/commit/b4adf2073a135ad30a2b4c3205ab82b53e385a3b): bump google.golang.org/protobuf from 1.31.0 to 1.33.0 in /config-tool ([#3292](https://github.com/quay/quay/issues/3292))
- [6406709ba](https://github.com/quay/quay/commit/6406709baf3e25f5763373b07a19baeada6ca2c5): bump body-parser and express ([#3288](https://github.com/quay/quay/issues/3288))
- [0a4cf2cb5](https://github.com/quay/quay/commit/0a4cf2cb5a24e7eded39ad780b89c83022656553): bump stripe from 5.5.0 to 11.0.0 ([#3296](https://github.com/quay/quay/issues/3296))
- [56e9c9932](https://github.com/quay/quay/commit/56e9c9932bfa5e246c5f3a35046a1c6e8ed09a5f): bump body-parser and express in /web ([#3275](https://github.com/quay/quay/issues/3275))
- [cd0f34ae0](https://github.com/quay/quay/commit/cd0f34ae035771273db4ad68abb7a974809a74ed): bump rollup from 2.70.2 to 2.79.2 in /web ([#3276](https://github.com/quay/quay/issues/3276))
### [Redhat-3.13] Build(Deps-Dev)
- [2f60bf82e](https://github.com/quay/quay/commit/2f60bf82e4083ca7280d33f48952109a20deec6c): bump webpack from 5.88.2 to 5.95.0 in /config-tool/pkg/lib/editor ([#3300](https://github.com/quay/quay/issues/3300))
- [131fa686d](https://github.com/quay/quay/commit/131fa686d2ec45706d91f6b66b5114bc65df18f0): bump webpack from 5.76.0 to 5.95.0 in /web ([#3285](https://github.com/quay/quay/issues/3285))
### [Redhat-3.13] Chore
- [960d3a84e](https://github.com/quay/quay/commit/960d3a84e7ec501fb742ae4b1501230f6861e248): Bump config-tool to go 1.21 ([#3282](https://github.com/quay/quay/issues/3282))
### [Redhat-3.13] Deps
- [c21990309](https://github.com/quay/quay/commit/c21990309ab2c5f612c9e8b02a068fabc0122e68): bump jsrsasign (PROJQUAY-6615) ([#3290](https://github.com/quay/quay/issues/3290))
### [Redhat-3.13] Gc
- [0c72adb23](https://github.com/quay/quay/commit/0c72adb2357e9898178712362f47381cdc8f5b3d): fix fk constraint violation tag delete (PROJQUAY-8006) ([#3280](https://github.com/quay/quay/issues/3280))
### [Redhat-3.13] Logs
- [ab421ac38](https://github.com/quay/quay/commit/ab421ac38f10f37bb470d98f474ea7f683b30225): Audit export logs requests (PROJQUAY-7679) ([#3298](https://github.com/quay/quay/issues/3298))
### [Redhat-3.13] Nginx
- [431554e32](https://github.com/quay/quay/commit/431554e3231f84c03a00268c1207493540528824): Increase the number and size of proxy buffers (PROJQUAY-6950) ([#3306](https://github.com/quay/quay/issues/3306))
### [Redhat-3.13] Notifications
- [1ba004e4c](https://github.com/quay/quay/commit/1ba004e4c059eb87629aecce07741188c6708be3): fetch autoprune tags with multiple policies for image expiry notification (PROJQUAY-8117) ([#3345](https://github.com/quay/quay/issues/3345))
### [Redhat-3.13] Revert "Build(Deps)
- [1494b0bfc](https://github.com/quay/quay/commit/1494b0bfc381ba092ab6a6311b7abe523980ce92): bump stripe from 5.5.0 to 11.0.0 ([#3293](https://github.com/quay/quay/issues/3293))" ([#3305](https://github.com/quay/quay/issues/3305))
### [Redhat-3.13] Ui
- [199f041d6](https://github.com/quay/quay/commit/199f041d68045976a63d00234708fd2395a464f3): show user autoprune policies under repo autoprune policies tab (PROJQUAY-8093) ([#3360](https://github.com/quay/quay/issues/3360))
- [31edc9351](https://github.com/quay/quay/commit/31edc9351460c671083a5cedfbb732e639353b04): conditionally support custom tag expiration durations (PROJQUAY-6700) ([#3352](https://github.com/quay/quay/issues/3352))
- [63dbac679](https://github.com/quay/quay/commit/63dbac679dbe5392e50a5b348b743082050f14f1): add entry for robot federation config (PROJQUAY-8050) ([#3330](https://github.com/quay/quay/issues/3330))
- [106f8124f](https://github.com/quay/quay/commit/106f8124f17f89dc1163b9d12dc67506ce10dbb7): adding tag pattern to audit logs in namespace policy list (PROJQUAY-8002) ([#3281](https://github.com/quay/quay/issues/3281))
- [88846844a](https://github.com/quay/quay/commit/88846844a119761dd420526137cb49d92dd01e26): show all auto-pruning policies for namespace (PROJQUAY-7975) ([#3274](https://github.com/quay/quay/issues/3274))
- [fc9a895b5](https://github.com/quay/quay/commit/fc9a895b5c33f4d792940cc964758bce8db92015): clear state on delete autoprune policies (PROJQUAY-8003) ([#3279](https://github.com/quay/quay/issues/3279))
### [Redhat-3.13] Validator
- [785a8bd6c](https://github.com/quay/quay/commit/785a8bd6c05067c20a65304b20155753d9ecc309): Remove logging of database password (PROJQUAY-8059) ([#3335](https://github.com/quay/quay/issues/3335))

<a name="v3.12.24"></a>
## [v3.12.24] - 2026-11-06
### Align Containerfile.Art With Redhat-3.14
- [5cd7a13ba](https://github.com/quay/quay/commit/5cd7a13baff89005f1af422e070b2fea3cf9ad8a): remove RHEL 9-specific packages ([#7689](https://github.com/quay/quay/issues/7689))
### Chore
- [add71bcb8](https://github.com/quay/quay/commit/add71bcb891654ba521cb4d917da3dde2028fd79): Add pushgateway submodule for ART builds ([#7678](https://github.com/quay/quay/issues/7678))
### Fix
- [2c52f76ba](https://github.com/quay/quay/commit/2c52f76ba61c1b3f2ab78c1941389fe95031dbf8): specify site packages path for extra CA certificates
### NO-ISSUE: Fix(Keyserver)
- [ef67c0907](https://github.com/quay/quay/commit/ef67c0907f5dbcbcf214db7f136bb908733396d7): add validation to service key lifecycle operations
### [Redhat-3.12] PROJQUAY-13347: Fix(Cve)
- [3baa96673](https://github.com/quay/quay/commit/3baa96673375ea6e5ba6c8010a9ba1fcaa7acb99): bump source-map-js for CVE-2026-93749 ([#7829](https://github.com/quay/quay/issues/7829))
### [Redhat-3.12] PROJQUAY-13433: Fix(Deps)
- [f78643eeb](https://github.com/quay/quay/commit/f78643eeb1089690dba60907f83f7d6c834ef186): bump pypdf, urllib3 and other CVE pins ([#7617](https://github.com/quay/quay/issues/7617))
### [Redhat-3.12] PROJQUAY-13450: Fix(Cve)
- [68c23025e](https://github.com/quay/quay/commit/68c23025e48e65b3877ef5232f9382698a75f3b1): CVE-2026-101918 - PyJWT ([#7601](https://github.com/quay/quay/issues/7601))
### [Redhat-3.12] PROJQUAY-13523: Fix(Cve)
- [f88ebc500](https://github.com/quay/quay/commit/f88ebc5005e5969c6776f35748cc15d635b8ec6b): bump proxy-addr to 2.0.8 ([#7920](https://github.com/quay/quay/issues/7920))
### [Redhat-3.12] PROJQUAY-13539: Fix(Deps)
- [189d506ad](https://github.com/quay/quay/commit/189d506ad8993ea9fefed0b19fb2ee77d8ad14cb): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7631](https://github.com/quay/quay/issues/7631))
### [Redhat-3.12] PROJQUAY-13571: Fix(Deps)
- [89d1f5edb](https://github.com/quay/quay/commit/89d1f5edb94f5f0de0e02660ec75af733f116bb0): bump click to 8.3.3 ([#7657](https://github.com/quay/quay/issues/7657))
### [Redhat-3.12] PROJQUAY-13747
- [c414968a1](https://github.com/quay/quay/commit/c414968a167587eb5cb1c1ba7a0d15ebea6ea23c): Fix for quay onboarding issue ([#7693](https://github.com/quay/quay/issues/7693))
### [Redhat-3.12] PROJQUAY-13826: Fix(Cve)
- [119eae3a4](https://github.com/quay/quay/commit/119eae3a4d3f0725c0dba0a5c74cb7770374ef4a): CVE-2026-112390 - bump pillow ([#7891](https://github.com/quay/quay/issues/7891))
### [Redhat-3.12] PROJQUAY-14099: Fix(Deps)
- [7320945d6](https://github.com/quay/quay/commit/7320945d6c0c4bdf84833d1e8eae316700b7ccdb): bump oauthlib to v4.0.0 ([#7925](https://github.com/quay/quay/issues/7925))
### Pull Requests
- Merge pull request [#49](https://github.com/quay/quay/issues/49) from Marcusk19/rosella-redhat-3.12
- Merge pull request [#36](https://github.com/quay/quay/issues/36) from Marcusk19/redhat-3.12-site-packages
- Merge pull request [#31](https://github.com/quay/quay/issues/31) from bcaton85/redhat-3.12-CVE-2026-110697


<a name="v3.12.23"></a>
## [v3.12.23] - 2026-10-06
### PROJQUAY-12876: Fix(Cve)
- [238487116](https://github.com/quay/quay/commit/2384871164885a301a4c6274f8e24f70b4658df1): bump lxml to 6.1.3 for CVE-2026-49825 ([#7284](https://github.com/quay/quay/issues/7284))
### [Redhat-3.12] NO-ISSUE: Fix(Ci)
- [26b764584](https://github.com/quay/quay/commit/26b7645842614f2235d0ba5625eddf33bf3ff770): pin Buildx to v0.37.1 ([#7242](https://github.com/quay/quay/issues/7242))
### [Redhat-3.12] PROJQUAY-12853: Fix(Cve)
- [e02f3c524](https://github.com/quay/quay/commit/e02f3c524e0aeac7e98f314bc41e41b91b38c602): CVE-2026-54770 - bump WebOb ([#7094](https://github.com/quay/quay/issues/7094))
### [Redhat-3.12] PROJQUAY-12893: Fix(Cve): CVE-2026-59879
- [77faeda4d](https://github.com/quay/quay/commit/77faeda4da04dd65d6c0a0a8e9aa309dfe73f0a2): Bump immutable to 5.1.9 ([#7118](https://github.com/quay/quay/issues/7118))
### [Redhat-3.12] PROJQUAY-12992: Fix(Cve): CVE-2026-82417
- [812d08747](https://github.com/quay/quay/commit/812d087472d3836a6abccf0682b67042af97741e): Bump qs to 6.16.0 ([#7182](https://github.com/quay/quay/issues/7182))
### [Redhat-3.12] PROJQUAY-13196: Fix(Cve)
- [07b4ca8a7](https://github.com/quay/quay/commit/07b4ca8a77e3d58c2139fcf3457830400f21e451): bump compression to 1.8.2 ([#7315](https://github.com/quay/quay/issues/7315))

<a name="v3.12.22"></a>
## [v3.12.22] - 2026-09-04
### [Redhat-3.12] NO-ISSUE: Fix(Ci)
- [7676d121e](https://github.com/quay/quay/commit/7676d121e8a95ce71e4401e98ff90aeff91a3f2c): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6786](https://github.com/quay/quay/issues/6786))
### [Redhat-3.12] PROJQUAY-12429: Fix(Api)
- [1354b197c](https://github.com/quay/quay/commit/1354b197c556445493e3942d91aa3376bb3a0858): hide robot account tokens from global readonly superusers ([#6862](https://github.com/quay/quay/issues/6862))
### [Redhat-3.12] PROJQUAY-12465: Fix(Cve)
- [33a51bc66](https://github.com/quay/quay/commit/33a51bc666c2e1fa6466876c212280905e2f8225): CVE-2026-69153 - postcss ([#6941](https://github.com/quay/quay/issues/6941))
### [Redhat-3.12] PROJQUAY-12471: Fix(Cve)
- [018e6a797](https://github.com/quay/quay/commit/018e6a7978bed3a1469610a46cebc81b6623c142): CVE-2026-69152 - brace-expansion ([#6840](https://github.com/quay/quay/issues/6840))
### [Redhat-3.12] PROJQUAY-12475: Fix(Cve)
- [384e15d92](https://github.com/quay/quay/commit/384e15d92b76a03684ee80fb4a8452a6dac56e83): CVE-2026-44705 - tmp ([#6868](https://github.com/quay/quay/issues/6868))
### [Redhat-3.12] PROJQUAY-12518: Deps
- [51917a2a7](https://github.com/quay/quay/commit/51917a2a77cce25a6cbd548684bdabd2d3ad7c49): Bump soupsieve to 2.8.4 ([#6882](https://github.com/quay/quay/issues/6882))
### [Redhat-3.12] PROJQUAY-12583: Fix(Cve)
- [fd49d6981](https://github.com/quay/quay/commit/fd49d6981a8784ba12b9e1fe2c568ff51d42fd72): CVE-2026-73089 - bump browserslist ([#6968](https://github.com/quay/quay/issues/6968))
### [Redhat-3.12] PROJQUAY-12587: Fix(Cve)
- [870b2ec83](https://github.com/quay/quay/commit/870b2ec83ca0e4561234680caa6e16aa9b9166eb): CVE-2026-56852 - x/text bump ([#6851](https://github.com/quay/quay/issues/6851))
### [Redhat-3.12] PROJQUAY-12735: Fix(Cve)
- [95008f4cf](https://github.com/quay/quay/commit/95008f4cf5559962ff848e2e5f1bc7dd4b4c7b5a): CVE-2026-67320 - bump axios to 1.19.0 ([#6925](https://github.com/quay/quay/issues/6925))
### [Redhat-3.12] PROJQUAY-12918: Fix(Cve)
- [01ca4f8ae](https://github.com/quay/quay/commit/01ca4f8ae08904ffd7404e6ebe7cf31f606c1d9e): CVE-2026-84375 - Bump js-yaml to 3.15.2/4.3.2 ([#7068](https://github.com/quay/quay/issues/7068))

<a name="v3.12.21"></a>
## [v3.12.21] - 2026-08-05
### PROJQUAY-12121: Chore(Deps)
- [b3094b3df](https://github.com/quay/quay/commit/b3094b3df6c5edf107256d76c29626a73d45edfe): override brace-expansion to address CVE-2026-13149 ([#6655](https://github.com/quay/quay/issues/6655))
### PROJQUAY-12219: Chore(Deps): Chore(Deps)
- [db99f0cb6](https://github.com/quay/quay/commit/db99f0cb68b3501005b4fcda8c9915b3901e5ddd): override js-yaml to address CVE-2026-59869 ([#6678](https://github.com/quay/quay/issues/6678))
### PROJQUAY-12358: Fix(Mirroring)
- [a1626d9a0](https://github.com/quay/quay/commit/a1626d9a098245daa9b3890e18211c470cb71fae): prevent SSRF in repository sources ([#6719](https://github.com/quay/quay/issues/6719))
### [Redhat-3.12] PROJQUAY-12115: Fix(Cve)
- [830be3607](https://github.com/quay/quay/commit/830be36073e22b0ae0e04fb1b3b57c920abda548): CVE-2026-45822 - decode-uri-component ([#6515](https://github.com/quay/quay/issues/6515))
### [Redhat-3.12] PROJQUAY-12271: Chore(Deps)
- [026ed3b14](https://github.com/quay/quay/commit/026ed3b144c37dcd22cde9be5e0869bad9797824): upgrade pyasn1 from 0.6.3 to 0.6.4 to address CVE-2026-59885 ([#6602](https://github.com/quay/quay/issues/6602))
### [Redhat-3.12] PROJQUAY-12328: Chore(Deps)
- [86b608cc9](https://github.com/quay/quay/commit/86b608cc97f99c3d67360edbf44001e16ea5f1b1): Bump pillow to 12.3.0 ([#6625](https://github.com/quay/quay/issues/6625))

<a name="v3.12.20"></a>
## [v3.12.20] - 2026-07-07
### PROJQUAY-11707: Deps
- [e3e54dcd2](https://github.com/quay/quay/commit/e3e54dcd240cce1def2d2a9629edc494ebc6a215): Bump golang.org/x/net to version 0.55.0 ([#6341](https://github.com/quay/quay/issues/6341))
### [Redhat-3.12] NO-ISSUE: Chore(Config-Tool)
- [9984999b8](https://github.com/quay/quay/commit/9984999b8b5222062ed59b6c37ccfc4b19cf3aaf): update Go base image to 1… ([#6253](https://github.com/quay/quay/issues/6253))
### [Redhat-3.12] NO-ISSUE: Ci
- [558a747fe](https://github.com/quay/quay/commit/558a747feb642654f445a6bc03862f32793faddd): move vpc sg rule cleanup to dedicated workflow job ([#6211](https://github.com/quay/quay/issues/6211))
### [Redhat-3.12] PROJQUAY-10889: Fix(Proxy)
- [9daf112bc](https://github.com/quay/quay/commit/9daf112bcb50712679b0c5e24bfff77648d34b5d): prevent SSRF in proxy cache upstream registry configuration ([#6419](https://github.com/quay/quay/issues/6419))
### [Redhat-3.12] PROJQUAY-11712: Chore(Deps)
- [2219c380a](https://github.com/quay/quay/commit/2219c380a422fb2ae66cbb55508bb163cf62a349): update go version to 1.25.0 ([#6311](https://github.com/quay/quay/issues/6311))
### [Redhat-3.12] PROJQUAY-11878: Fix(Cve)
- [bf7e3b499](https://github.com/quay/quay/commit/bf7e3b499852e92d987de6c270d1cdd608d52827): CVE-2026-12143 - form-data ([#6316](https://github.com/quay/quay/issues/6316))
### [Redhat-3.12] PROJQUAY-11962: Deps
- [e779c15a5](https://github.com/quay/quay/commit/e779c15a5ef9b7df89ce95050c961ec683f3e6b7): bump sanitize-html to 2.17.5 ([#6368](https://github.com/quay/quay/issues/6368))

<a name="v3.12.19"></a>
## [v3.12.19] - 2026-06-18
### PROJQUAY-11614: Fix(Cve)
- [af23f116a](https://github.com/quay/quay/commit/af23f116aedda9a8fa71422752c382f24a83901a): CVE-2026-9277 - shell-quote ([#6188](https://github.com/quay/quay/issues/6188))
### [Redhat-3.12] PROJQUAY-11593: Fix(Cve)
- [f19953cdf](https://github.com/quay/quay/commit/f19953cdf3424c78d160391f73c17da7518b1a7b): CVE-2026-44432 - urllib3 ([#6135](https://github.com/quay/quay/issues/6135))
### [Redhat-3.12] PROJQUAY-11673: Fix(Cve)
- [e124765e7](https://github.com/quay/quay/commit/e124765e7922b53c2bf2a938a105c3e68c53b430): CVE-2026-48526 - PyJWT ([#6144](https://github.com/quay/quay/issues/6144))
### [Redhat-3.12] PROJQUAY-11716: Fix(Cve)
- [c6914a0d2](https://github.com/quay/quay/commit/c6914a0d2e5cbd1982d0d89e83dc3e93adad9ef6): CVE-2026-10143 - kafka-python bump ([#6197](https://github.com/quay/quay/issues/6197))
### [Redhat-3.12] PROJQUAY-11762: Chore(Web)
- [8105a378e](https://github.com/quay/quay/commit/8105a378eb9f4bdffdea551ab61654aec6306aff): bump axios to 1.16.1 ([#6177](https://github.com/quay/quay/issues/6177))

<a name="v3.12.18"></a>
## [v3.12.18] - 2026-05-19
### PROJQUAY-11340: Chore(Deps)
- [eddf0f02e](https://github.com/quay/quay/commit/eddf0f02e1af56b6127d5b9ddf36ce152d1a2e52): bump pillow and follow-redirects [redhat-3.12] ([#5974](https://github.com/quay/quay/issues/5974))
### PROJQUAY-11417
- [05247e6e2](https://github.com/quay/quay/commit/05247e6e2e6478078d5c18bda1960b5de08022ca): bump node-forge version to 1.4.0 ([#5922](https://github.com/quay/quay/issues/5922))
### PROJQUAY-11470: Deps
- [6ed90b9a9](https://github.com/quay/quay/commit/6ed90b9a964f0bd74b9dd1d3d8edeb93c17404bb): Bump go-jose to v4.1.4 [redhat-3.12] ([#5888](https://github.com/quay/quay/issues/5888))
### [Redhat-3.12] PROJQUAY-11190: Fix(Data)
- [43c333cd7](https://github.com/quay/quay/commit/43c333cd7034711c13409ad53551cf113e737d88): prevent RCE via unsafe pickle deserialization ([#6003](https://github.com/quay/quay/issues/6003))
### [Redhat-3.12] PROJQUAY-11281: Chore(Web)
- [eb0f8ee23](https://github.com/quay/quay/commit/eb0f8ee230a7b7528cdc4e80f595e957c6c5f6ee): bump axios to 1.15.0 ([#5952](https://github.com/quay/quay/issues/5952))
### [Redhat-3.12] PROJQUAY-11473: Chore(Web)
- [e30e2848c](https://github.com/quay/quay/commit/e30e2848c874a8fca8e77ab235ec4678186fb804): remove es5-ext transitive dependency ([#5902](https://github.com/quay/quay/issues/5902))
### [Redhat-3.12] PROJQUAY-11488: Chore(Web)
- [0fdc7bbf2](https://github.com/quay/quay/commit/0fdc7bbf227d920973bb519c45da7b1711fdd4e9): bump axios to 1.15.2 ([#6025](https://github.com/quay/quay/issues/6025))
### [Redhat-3.12] PROJQUAY-11508: Chore(Deps)
- [87e475848](https://github.com/quay/quay/commit/87e4758486fe62bdcc28a2591d2819306bd81c72): Bump cryptography to version 46.0.7 ([#5988](https://github.com/quay/quay/issues/5988))

<a name="v3.12.17"></a>
## [v3.12.17] - 2026-04-20
### NO-ISSUE: Chore(Deps)
- [33de94ece](https://github.com/quay/quay/commit/33de94ece5afdb5b2746139ca89625113a913770): Regenerate requirements-build.txt for redhat-3.12 ([#5781](https://github.com/quay/quay/issues/5781))
### PROJQUAY-11007: Deps
- [c007b344c](https://github.com/quay/quay/commit/c007b344c3f8dcaf98eb7af862075491d01b7f17): Bump pgx to v5 [quay-3.12] ([#5713](https://github.com/quay/quay/issues/5713))
### [Redhat-3.12] PROJQUAY-11210
- [7ebe2a73e](https://github.com/quay/quay/commit/7ebe2a73e2389c908c487be7ab283ed065ee7509): fix CVE-2026-29074 ([#5759](https://github.com/quay/quay/issues/5759))
### [Redhat-3.12] PROJQUAY-11317: Deps
- [458355e08](https://github.com/quay/quay/commit/458355e0874744a83c15a0bfe72ee1e6f31f51f9): updated pyOpenSSL to 26.0.0 ([#5720](https://github.com/quay/quay/issues/5720))
### [Redhat-3.12] PROJQUAY-11338: Fix(Config-Tool)
- [f109ae4a6](https://github.com/quay/quay/commit/f109ae4a62f2042835f2f797bdcdba920d7f7337): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5776](https://github.com/quay/quay/issues/5776))

<a name="v3.12.16"></a>
## [v3.12.16] - 2026-04-03
### PROJQUAY-10805
- [245f4b293](https://github.com/quay/quay/commit/245f4b293881e89ef379f75dac521d2d4efa352d): add callback URL validation to export action logs ([#5672](https://github.com/quay/quay/issues/5672))
### PROJQUAY-10995: Chore
- [dd3065230](https://github.com/quay/quay/commit/dd30652308b3387f312c6090b14720a3b3b62bab): fix CVE-2026-30922 in pyasn1 ([#5577](https://github.com/quay/quay/issues/5577))
### [Redhat-3.12] Deps
- [2e6a4f605](https://github.com/quay/quay/commit/2e6a4f605ceab66dfa6b0f9095e95b586d45cd47): regenerate requirements-build.txt (PROJQUAY-10911) ([#5621](https://github.com/quay/quay/issues/5621))
- [f574ca5ab](https://github.com/quay/quay/commit/f574ca5abe54d97717d6ecca5647db502f8803ca): upgrade of PyJWT to 2.12.0 (PROJQUAY-10911) ([#5569](https://github.com/quay/quay/issues/5569))
- [a1c99231e](https://github.com/quay/quay/commit/a1c99231ecce31a847d61ae0bf129080929c604c): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11046) ([#5559](https://github.com/quay/quay/issues/5559))
### [Redhat-3.12] PROJQUAY-10946: Chore(Deps)
- [ffab4b461](https://github.com/quay/quay/commit/ffab4b461deaad8614ef03283db003d9b9994579): bump authlib from 1.6.7 to 1.6.9 ([#5432](https://github.com/quay/quay/issues/5432))
### [Redhat-3.12] PROJQUAY-11082: Deps
- [64bc27600](https://github.com/quay/quay/commit/64bc27600a5622ab8a505b9fb1d110d934361adf): updated immutable version to 5.1.5 ([#5642](https://github.com/quay/quay/issues/5642))

<a name="v3.12.15"></a>
## [v3.12.15] - 2026-03-11
### [Redhat-3.12] Chore
- [ed0a9952d](https://github.com/quay/quay/commit/ed0a9952d1ff2e4bdbcf9808c8223cbae9063b6a): work around tox-docker gateway IP detection failure ([#5071](https://github.com/quay/quay/issues/5071))
### [Redhat-3.12] Deps
- [987bcab60](https://github.com/quay/quay/commit/987bcab608340eb143ac6202bf062585ae5786e9): upgrade of cryptography from 42.0.5 to 46.0.5 (PROJQUAY-10530) ([#5102](https://github.com/quay/quay/issues/5102))
### [Redhat-3.12] Fix
- [9a0b15291](https://github.com/quay/quay/commit/9a0b15291b0c7d93b9456125c0f9697252a9f41c): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5038](https://github.com/quay/quay/issues/5038))
### [Redhat-3.12] Fix(Ci)
- [80d225e06](https://github.com/quay/quay/commit/80d225e06fd4a37d99aafb1a73eaa6f01fc03bba): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5049](https://github.com/quay/quay/issues/5049))
### [Redhat-3.12] NO-ISSUE
- [bc888fad1](https://github.com/quay/quay/commit/bc888fad16f717e62c60f382e3408f590d1f322c): Update setuptool to 78.1.1 and requirements-build.txt ([#5272](https://github.com/quay/quay/issues/5272))
### [Redhat-3.12] NO-ISSUE: Chore(Ci)
- [cde6328c9](https://github.com/quay/quay/commit/cde6328c97b2c0418707e802df192d43d62f8a83): allow branch prefix for cherrypicks ([#5153](https://github.com/quay/quay/issues/5153))
### [Redhat-3.12] NO-ISSUE: Ci(Lint)
- [664cae62f](https://github.com/quay/quay/commit/664cae62f3a9cfae34e87b2d3f91bddd626adfb6): require PROJQUAY/NO-ISSUE prefix in PR titles ([#5151](https://github.com/quay/quay/issues/5151))
### [Redhat-3.12] NO-ISSUE: Fix(Ci)
- [355aac113](https://github.com/quay/quay/commit/355aac113d121b17b3f892e8df26df436381956a): Update requirements-build.txt ([#5250](https://github.com/quay/quay/issues/5250))
### [Redhat-3.12] PROJQUAY-10419: Deps
- [4a72f34b4](https://github.com/quay/quay/commit/4a72f34b44025d629a96aa9a7dac0705bc254c2a): Update lodash to version 4.17.23 ([#5169](https://github.com/quay/quay/issues/5169))
### [Redhat-3.12] PROJQUAY-10506: Deps
- [699590d50](https://github.com/quay/quay/commit/699590d50eb44f083d6fed847a0e201a287d86af): upgrade of Authlib to 1.6.6  ([#5304](https://github.com/quay/quay/issues/5304))
### [Redhat-3.12] PROJQUAY-10629: Deps
- [d6bc45527](https://github.com/quay/quay/commit/d6bc45527a4dda81d137ce12d499b7302156942b): updated axios version to 1.13.5 ([#5181](https://github.com/quay/quay/issues/5181))
### [Redhat-3.12] PROJQUAY-10666: Chore(Deps)
- [901de1ee0](https://github.com/quay/quay/commit/901de1ee0596ec36f79d08d7d9d0dcdd0fa264ad): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5185](https://github.com/quay/quay/issues/5185))
### [Redhat-3.12] PROJQUAY-10677: Deps
- [4a79150f1](https://github.com/quay/quay/commit/4a79150f110edcd1249d28cc798427ae8403651b): Bump rollup to 2.80 ([#5359](https://github.com/quay/quay/issues/5359))
### [Redhat-3.12] PROJQUAY-10715: Deps
- [c7f452d06](https://github.com/quay/quay/commit/c7f452d0624eef2efbe44723260d86e445a4f240): upgrade of minimatch to 3.1.5 ([#5225](https://github.com/quay/quay/issues/5225))
### [Redhat-3.12] PROJQUAY-10799: Chore(Deps)
- [52557966b](https://github.com/quay/quay/commit/52557966bcc7b63578aa7200a1b49f974e48ba55): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5282](https://github.com/quay/quay/issues/5282))
### [Redhat-3.12] PROJQUAY-10869: Deps
- [14f193a22](https://github.com/quay/quay/commit/14f193a22bdf53785664b1c96262903acdb3206c): upgrade of Authlib to 1.6.7 ([#5336](https://github.com/quay/quay/issues/5336))

<a name="v3.12.14"></a>
## [v3.12.14] - 2026-02-05
### Build
- [23fe38fbb](https://github.com/quay/quay/commit/23fe38fbb08e35c0ca395898235adec06db8f24c): move quay to python 3.12 for redhat 3.12 (PROJQUAY-10270) ([#4850](https://github.com/quay/quay/issues/4850))
### Chore
- [4d3c053ca](https://github.com/quay/quay/commit/4d3c053ca00dccd6e2d2a7b988862f52f7b38555): remove tekton files (PROJQUAY-0000) ([#4954](https://github.com/quay/quay/issues/4954))
### Deps
- [2a470f24a](https://github.com/quay/quay/commit/2a470f24a0ddc6d00c3e4d53ee105e12da590a78): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10354) ([#4964](https://github.com/quay/quay/issues/4964))
- [cf41b242e](https://github.com/quay/quay/commit/cf41b242efac496c6906b8bd126609843709e957): upgrade of qs to 6.14.1 (PROJQUAY-10100)  ([#4916](https://github.com/quay/quay/issues/4916))
- [4d8975af8](https://github.com/quay/quay/commit/4d8975af8b5c16f67cc63aa4fa2ba1c51adbe38d): updated node-forge version (PROJQUAY-9977) ([#4808](https://github.com/quay/quay/issues/4808))
- [2ff51090f](https://github.com/quay/quay/commit/2ff51090f99ae8eb0982b5c814b7097c4dc83b85): updated jws package to 4.0.1 (PROJQUAY-10122)  ([#4814](https://github.com/quay/quay/issues/4814))
### [Redhat-3.12] Chore(Deps)
- [6b5d17c2c](https://github.com/quay/quay/commit/6b5d17c2c0a999d13a0d05904f0b02c00013ed0c): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10007) ([#4828](https://github.com/quay/quay/issues/4828))
### [Redhat-3.12] Deps
- [d3f680f2a](https://github.com/quay/quay/commit/d3f680f2ac79a59e404bf492dfccc91c306e4dac): Update trove-classifiers to 2025.9.11.17 (PROJQUAY-10085) ([#4903](https://github.com/quay/quay/issues/4903))
- [be40ca447](https://github.com/quay/quay/commit/be40ca44745e5fea8034e25cdac905ee1350f280): Update setuptools-scm to 9.2.0 (PROJQUAY-10085) ([#4893](https://github.com/quay/quay/issues/4893))
- [2c4832ab9](https://github.com/quay/quay/commit/2c4832ab9ab1db7f1e6a6ab3dcc0062218aa9591): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4884](https://github.com/quay/quay/issues/4884))
- [7302bdfa7](https://github.com/quay/quay/commit/7302bdfa72eb7f55637aeac6dcd4f128383f84e5): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4877](https://github.com/quay/quay/issues/4877))
- [65b6d10ef](https://github.com/quay/quay/commit/65b6d10ef14a04955a57fbefaecb89222e3cfaae): updating setuptools-rust ([#4861](https://github.com/quay/quay/issues/4861))
### [Redhat-3.12] Fix(Data)
- [67e85d94f](https://github.com/quay/quay/commit/67e85d94f3ada5a7f69f0ec2114561c46cf64206): use peewee pragmas param for SQLite config (PROJQUAY-9799) ([#4907](https://github.com/quay/quay/issues/4907))
### [Redhat-3.12] Fix(Ui)
- [37910adfc](https://github.com/quay/quay/commit/37910adfc6de3cddc4de5a3dd160b46b61838765): Remove local dev test configs (PROJQUAY-9774) ([#4740](https://github.com/quay/quay/issues/4740))
### [Redhat-3.12] Init
- [0ec678ff2](https://github.com/quay/quay/commit/0ec678ff2882ece491194fc99f7c0ec17a604339): dynamically looking up python user base (PROJQUAY-9011) ([#4929](https://github.com/quay/quay/issues/4929))

<a name="v3.12.13"></a>
## [v3.12.13] - 2025-11-20
### [Redhat-3.12] Deps
- [0c484c270](https://github.com/quay/quay/commit/0c484c270cfb02db2eb8f4ab25ed14bb29a4f9f9): update Authlib to version 1.6.5 (PROJQUAY-9442) ([#4351](https://github.com/quay/quay/issues/4351))

<a name="v3.12.12"></a>
## [v3.12.12] - 2025-09-08
### [Redhat 3.12] Deps
- [583c916c5](https://github.com/quay/quay/commit/583c916c5f82d3f090529a0e99aa562464d47b1c): update sha.js to 2.4.12 (PROJQUAY-9341) ([#4221](https://github.com/quay/quay/issues/4221))
### [Redhat-3.12] Db
- [e79efdc84](https://github.com/quay/quay/commit/e79efdc845bb42d8496decbc38165e73d17354cd): enable WAL mode and other PRAGMA stmts for SQLite to avoid db locking during concurrent writes (PROJQUAY-8758) ([#4231](https://github.com/quay/quay/issues/4231))
### [Redhat-3.12] Deps
- [92550bb48](https://github.com/quay/quay/commit/92550bb48d222b81175863c4bf195fca51027e23): update cipher-base to version 1.0.6 (PROJQUAY-9336) ([#4227](https://github.com/quay/quay/issues/4227))
### [Redhat-3.12] Sqlite
- [5142dd439](https://github.com/quay/quay/commit/5142dd4398a3308f4862cb179cec7f482b621804): Add retry with exponential backoff for sqlite (PROJQUAY-8758) ([#4244](https://github.com/quay/quay/issues/4244))

<a name="v3.12.11"></a>
## [v3.12.11] - 2025-07-16
### Build
- [8120e00f1](https://github.com/quay/quay/commit/8120e00f1533eb1d511aa7804da9074254ca1f17): Konflux-3.12 (PROJQUAY-8968) ([#4015](https://github.com/quay/quay/issues/4015))
### [Redhat-3.12] Deps
- [56cc7fa16](https://github.com/quay/quay/commit/56cc7fa16a8a093d8106b2aaba8e2d6193aae905): update pbkdf2 to version 3.1.3 (PROJQUAY-9091) ([#4114](https://github.com/quay/quay/issues/4114))

<a name="v3.12.10"></a>
## [v3.12.10] - 2025-06-11
### Chore(Deps)
- [531e30428](https://github.com/quay/quay/commit/531e304280aa1cb01411ecf31442213eadaf5880): update konflux references ([#4013](https://github.com/quay/quay/issues/4013))
- [1d94ad198](https://github.com/quay/quay/commit/1d94ad198bb94a7cabf878ee92e45758a60dd778): update konflux references ([#3908](https://github.com/quay/quay/issues/3908))
### Ci
- [dda35f6c5](https://github.com/quay/quay/commit/dda35f6c53b9bf39729d2e4dab37069d887f4277): Oci fix (PROJQUAY-0000) ([#4024](https://github.com/quay/quay/issues/4024))
### Deps
- [944aa3ef8](https://github.com/quay/quay/commit/944aa3ef864d41a288ae7041ac7160151f43b0e2): upgrading gevent (PROJQUAY-8938) ([#4029](https://github.com/quay/quay/issues/4029))
- [d4bd74d98](https://github.com/quay/quay/commit/d4bd74d98f147a93c4c66b8db143bc79d366c822): fixing out of sync package lock ([#3853](https://github.com/quay/quay/issues/3853))
### [Redhat-3.12] Build
- [9afecad4b](https://github.com/quay/quay/commit/9afecad4b85b779c759f585202c31bd8cbf4a95b): rpm lock for konflux builds (PROJQUAY-8930) ([#3993](https://github.com/quay/quay/issues/3993))
- [1d9cec1c1](https://github.com/quay/quay/commit/1d9cec1c1721251a73640a8374ebbd090f65a7f8): updating hack script for gathering python dependencies on konflux (PROJQUAY-8804) ([#3986](https://github.com/quay/quay/issues/3986))
- [e6ffd3da9](https://github.com/quay/quay/commit/e6ffd3da9c777e7ffb08d532a7bafdceccfd7f8e): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3981](https://github.com/quay/quay/issues/3981))
- [54482a5e5](https://github.com/quay/quay/commit/54482a5e51d345e0c4f861cd60ff70254a8e7669): add artifacts lockfile (PROJQUAY-8931) ([#3936](https://github.com/quay/quay/issues/3936))
### [Redhat-3.12] Chore
- [79abe9503](https://github.com/quay/quay/commit/79abe95038de251fb66769d34f68f71f67fb40ae): move github runners to ubuntu-22.04 (PROJQUAY-8805) ([#3791](https://github.com/quay/quay/issues/3791))
### [Redhat-3.12] Ci
- [1463ec2e3](https://github.com/quay/quay/commit/1463ec2e35484ecfda7590d3a1334a40d3733571): fixing app type import (PROJQUAY-8991) ([#4036](https://github.com/quay/quay/issues/4036))
### [Redhat-3.12] Cve
- [8f4f410ab](https://github.com/quay/quay/commit/8f4f410aba3fa2a316a6e777aaa85286320d37aa): upgrade elliptic version to 6.5.7 (PROJQUAY-7595) ([#3770](https://github.com/quay/quay/issues/3770))
### [Redhat-3.12] Dockerfile
- [6caf94338](https://github.com/quay/quay/commit/6caf94338b047b9a6e7c8bc3fe530cd64d442816): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#4016](https://github.com/quay/quay/issues/4016))
- [88c5fd6d0](https://github.com/quay/quay/commit/88c5fd6d0c40c6c87f07399253c87d85836e5acb): dockerfile changes for konflux (PROJQUAY-8804) ([#3826](https://github.com/quay/quay/issues/3826))
### [Redhat-3.12] Proxycache(Permissions)
- [3aac42c82](https://github.com/quay/quay/commit/3aac42c82021bea27a04e6ba1a123c4c77f68261): CVE-2025-4374 (PROJQUAY-8892) ([#3961](https://github.com/quay/quay/issues/3961))

<a name="v3.12.9"></a>
## [v3.12.9] - 2025-03-25
### Chore
- [6535020e8](https://github.com/quay/quay/commit/6535020e81c53d046c1962a73f43158b2c8d81c2): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3706](https://github.com/quay/quay/issues/3706)) ([#3711](https://github.com/quay/quay/issues/3711))
### [Redhat-3.12] Chore
- [139402e24](https://github.com/quay/quay/commit/139402e24e4c4404a0d3477f2eef72cdb872c8e2): Change in the CIDR for Z ([#3699](https://github.com/quay/quay/issues/3699))
### [Redhat-3.12] Deps
- [c5f1e718b](https://github.com/quay/quay/commit/c5f1e718b8a2c17a9d0230c8b5d14d3b87b9a3db): bump gunicorn (PROJQUAY-8726) ([#3733](https://github.com/quay/quay/issues/3733))

<a name="v3.12.8"></a>
## [v3.12.8] - 2025-02-11
### Deps
- [6420527c9](https://github.com/quay/quay/commit/6420527c935b7cc2a3f30d67165a6c9ee706928b): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3629](https://github.com/quay/quay/issues/3629)) ([#3639](https://github.com/quay/quay/issues/3639))
### [Redhat-3.12] Chore
- [c5a4f658d](https://github.com/quay/quay/commit/c5a4f658d3dab7167d15bfebc061ff82ce25fe88): fix for wide open ssh for vsi for Z ([#3645](https://github.com/quay/quay/issues/3645))

<a name="v3.12.7"></a>
## [v3.12.7] - 2025-01-08
### Dep
- [b60ea7380](https://github.com/quay/quay/commit/b60ea7380168ba69fcdfde908361913f556d45cd): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3546](https://github.com/quay/quay/issues/3546))
### Ui
- [c2331fb82](https://github.com/quay/quay/commit/c2331fb82815654d67809cc5f29b15929cd5de41): fixing cypress flake (PROJQUAY-8352) ([#3512](https://github.com/quay/quay/issues/3512))
### [Redhat-3.12] Dep
- [baad65357](https://github.com/quay/quay/commit/baad653577f21b42c327921033ff97803cfc1996): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3532](https://github.com/quay/quay/issues/3532))

<a name="v3.12.6"></a>
## [v3.12.6] - 2024-12-10
### Chore: Revert "[Redhat-3.12] Cve
- [a2d287a66](https://github.com/quay/quay/commit/a2d287a663b3d435cce2cdba1ddf3a7f5a1c092f): upgrade elasticsearch and elasticsearch-dsl to 8.13.0 (PROJQUAY-6962)" (PROJQUAY-6962) ([#3450](https://github.com/quay/quay/issues/3450))
### [Redhat-3.12] Build(Deps-Dev)
- [492c23e8a](https://github.com/quay/quay/commit/492c23e8a7cd6e691e12c95cef72bcc3a8c79b5a): bump body-parser from 1.19.0 to 1.20.3 in /config-tool/pkg/lib/editor ([#3412](https://github.com/quay/quay/issues/3412))
### [Redhat-3.12] Cve
- [f0dd86f2f](https://github.com/quay/quay/commit/f0dd86f2f17dd8fb1a9d2f5b59ccec1b56ce7fc4): upgrade elasticsearch and elasticsearch-dsl to 8.13.0 (PROJQUAY-6962) ([#3436](https://github.com/quay/quay/issues/3436))
### [Redhat-3.12] Dep
- [81a778dd9](https://github.com/quay/quay/commit/81a778dd9e2086b37680b5ddb5879706f61ecbf5): updating axios (PROJQUAY-7657) ([#3466](https://github.com/quay/quay/issues/3466))
### [Redhat-3.12] Deps
- [d029e72a5](https://github.com/quay/quay/commit/d029e72a520297b95b4cad36d50b7f10fd6f995d): downgrading cryptography ([#3494](https://github.com/quay/quay/issues/3494))
- [c0f4f8ebd](https://github.com/quay/quay/commit/c0f4f8ebd3d4f9a52520425ac4a70ec83b9a7dde): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3438](https://github.com/quay/quay/issues/3438))
- [409bed666](https://github.com/quay/quay/commit/409bed666d697a4f285327279e2fc6528e6ec63a): bump protobuf (PROJQUAY-7970) ([#3421](https://github.com/quay/quay/issues/3421))
### [Redhat-3.12] Ui
- [71dd05f1e](https://github.com/quay/quay/commit/71dd05f1e271a8a24c3a61b178b7102f531820f2): removing bootbox ([#3417](https://github.com/quay/quay/issues/3417))
- [58624700f](https://github.com/quay/quay/commit/58624700f160c4faddf88b887b8ffbb18b989c58): Update regex pattern helper text for validating team name (PROJQUAY-8110) ([#3355](https://github.com/quay/quay/issues/3355))

<a name="v3.12.5"></a>
## [v3.12.5] - 2024-11-19
### [Redhat-3.12] Bug
- [89b643dda](https://github.com/quay/quay/commit/89b643ddac2af8646e103db8b8234b131604377f): too strict validateTeamName regex (PROJQUAY-7606) ([#3379](https://github.com/quay/quay/issues/3379))
### [Redhat-3.12] Conf(Nginx)
- [5d61cdddf](https://github.com/quay/quay/commit/5d61cdddf2d0f2fd4025ae711f1a4325fd659669): change forwarded header removing host (PROJQUAY-8024) ([#3387](https://github.com/quay/quay/issues/3387))

<a name="v3.12.4"></a>
## [v3.12.4] - 2024-10-21
### [Redhat-3.12] Api
- [4c7b5f13d](https://github.com/quay/quay/commit/4c7b5f13d1f7540630f178e2bac7cac9afdd8e37): allowing superuser to read catalog endpoint (PROJQUAY-8023) ([#3333](https://github.com/quay/quay/issues/3333))
### [Redhat-3.12] Bug
- [5377be160](https://github.com/quay/quay/commit/5377be160db7ea0d210af5d048d1a8cb4fd7ea44): fixing NaN value error for quota displayed on member org page (PROJQUAY-6465) ([#3329](https://github.com/quay/quay/issues/3329))
### [Redhat-3.12] Build(Deps)
- [3412c5b90](https://github.com/quay/quay/commit/3412c5b90cad82454b62e7473d76423ae32d5108): bump cookie and socket.io in /config-tool/pkg/lib/editor ([#3350](https://github.com/quay/quay/issues/3350))
- [a7d7f0e98](https://github.com/quay/quay/commit/a7d7f0e9896ef18eb0e2dc27291c29fc18e94b3f): bump cookie and express in /web ([#3320](https://github.com/quay/quay/issues/3320))
- [a02401bc8](https://github.com/quay/quay/commit/a02401bc871159b747eeca8cad47e520173d9b5c): reverting back the support for s390x which has been removed temporarily(PROJECTQUAY-7960) ([#3294](https://github.com/quay/quay/issues/3294))
- [1667706d8](https://github.com/quay/quay/commit/1667706d84ba9e0df308cdcadb13404e1d3abd1c): bump google.golang.org/protobuf from 1.31.0 to 1.33.0 in /config-tool ([#3291](https://github.com/quay/quay/issues/3291))
- [a6f296940](https://github.com/quay/quay/commit/a6f2969405c2e50cc0a1b404cd62698e6432927e): bump body-parser and express ([#3287](https://github.com/quay/quay/issues/3287))
- [00bb6e9bf](https://github.com/quay/quay/commit/00bb6e9bfad1139b3cb24054e6dd1cb3187fdec7): bump body-parser and express in /web ([#3272](https://github.com/quay/quay/issues/3272))
- [46ab6b9f3](https://github.com/quay/quay/commit/46ab6b9f3ba14cda521379e7dac9b054cb7d9462): bump socket.io-parser and karma ([#3258](https://github.com/quay/quay/issues/3258))
### [Redhat-3.12] Build(Deps-Dev)
- [93eecc746](https://github.com/quay/quay/commit/93eecc7465d2eb5e20cb77fbe415f43c8a854ad1): bump webpack from 5.88.2 to 5.95.0 in /config-tool/pkg/lib/editor ([#3301](https://github.com/quay/quay/issues/3301))
- [64dca5c61](https://github.com/quay/quay/commit/64dca5c6188b112fcff01cce2899496833ad21aa): bump webpack from 5.76.0 to 5.95.0 in /web ([#3286](https://github.com/quay/quay/issues/3286))
### [Redhat-3.12] Chore
- [6191138dc](https://github.com/quay/quay/commit/6191138dc6976c7e37c74d848062f7615c6839c9): Bump config-tool to go 1.21 ([#3283](https://github.com/quay/quay/issues/3283))
### [Redhat-3.12] Deps
- [2e9f48e51](https://github.com/quay/quay/commit/2e9f48e519ac6b3c50aa6cda551e8f461ba251b0): bump jsrsasign (PROJQUAY-6615) ([#3289](https://github.com/quay/quay/issues/3289))
- [e96d56754](https://github.com/quay/quay/commit/e96d56754be894490545f19ec3ca2946b67b05fd): bump certifi (PROJQUAY-7620) ([#3244](https://github.com/quay/quay/issues/3244))
### [Redhat-3.12] Gc
- [edba8f7a5](https://github.com/quay/quay/commit/edba8f7a5ad4121cf280c26992afdbc705fa99cc): fix fk constraint violation tag delete (PROJQUAY-8006) ([#3328](https://github.com/quay/quay/issues/3328))
### [Redhat-3.12] Validator
- [902e074c6](https://github.com/quay/quay/commit/902e074c6944b24bfff3f54362b72e5c91cb6761): Remove logging of database password (PROJQUAY-8059) ([#3337](https://github.com/quay/quay/issues/3337))

<a name="v3.12.3"></a>
## [v3.12.3] - 2024-09-18
### [Redhat-3.12] Build(Deps)
- [fadc08905](https://github.com/quay/quay/commit/fadc08905639263c769ce337f45b663a95521fa0): bump webob from 1.8.6 to 1.8.8 ([#3222](https://github.com/quay/quay/issues/3222))
### [Redhat-3.12] Deps
- [89ec94141](https://github.com/quay/quay/commit/89ec94141db531324a61edf04f42f6ff9533ef4c): Bump werkzeug to 3.0.3 (PROJQUAY-7142) ([#3212](https://github.com/quay/quay/issues/3212))
### [Redhat-3.12] Logging
- [3ddee70e7](https://github.com/quay/quay/commit/3ddee70e7337a3981d7cb75c38e65a3ef9a21972): hide entries when debuglog is set to false and add missing worker names (PROJQUAY-6562) ([#3206](https://github.com/quay/quay/issues/3206))
### [Redhat-3.12] Nginx
- [29281539d](https://github.com/quay/quay/commit/29281539dc1e29502d88da275c0af396187cbd48): dropping x-forwarded-host (PROJQUAY-7561) ([#3205](https://github.com/quay/quay/issues/3205))
### [Redhat-3.12] Ui
- [0a462de9b](https://github.com/quay/quay/commit/0a462de9b1fe648662e126646cb1a9eeca3eec07): removing image expiry trigger option for old ui (PROJQUAY-7735) ([#3174](https://github.com/quay/quay/issues/3174))

<a name="v3.12.2"></a>
## [v3.12.2] - 2024-08-27
### [Redhat-3.12] Storage(StorageClasses)
- [31f2e408b](https://github.com/quay/quay/commit/31f2e408bcb842a5bcba871d2f71387ce95d7180): Presign v2/v4 stsfix (PROJQUAY-7689) ([#3167](https://github.com/quay/quay/issues/3167))
### [Redhat-3.12] Task
- [0c32cc024](https://github.com/quay/quay/commit/0c32cc024792c385ae5d55869a8c06481255f017): Temporary remove s390x support (PROJQUAY-7673) ([#3157](https://github.com/quay/quay/issues/3157))

<a name="v3.12.1"></a>
## [v3.12.1] - 2024-08-12
### Docs
- [c332f6e2e](https://github.com/quay/quay/commit/c332f6e2e3c9ca481ab2e2f2e78e036301d4b21f): Point CHANGELOG.md to proper release notes (PROJQUAY-7578) ([#3124](https://github.com/quay/quay/issues/3124))
### Ui
- [c6114771f](https://github.com/quay/quay/commit/c6114771fdea3e82e9290b85f3c765026332ad68): Fix UI x-axis display (PROJQUAY-7467) ([#3097](https://github.com/quay/quay/issues/3097))
### [Redhat-3.12] Api
- [c09555c9e](https://github.com/quay/quay/commit/c09555c9e73ecace4e447ec32f48f94ba1dbe965): adding global readonly user to list repo endpoint (PROJQUAY-7446) ([#3085](https://github.com/quay/quay/issues/3085))
- [cd29306bf](https://github.com/quay/quay/commit/cd29306bf400aec3831f90abd3f1324203869b59): adding token to global readonly user list robots (PROJQUAY-7177) ([#3083](https://github.com/quay/quay/issues/3083))
- [4df87fbe0](https://github.com/quay/quay/commit/4df87fbe09b442d113d68260695435a82b0fc91a): adding global readonly superuser to superuser endpoints (PROJQUAY-7449) ([#3076](https://github.com/quay/quay/issues/3076))
### [Redhat-3.12] Build(Deps)
- [a66b8d9b3](https://github.com/quay/quay/commit/a66b8d9b3ec99b60f56b23f1fe5ee742c278c2c6): bump setuptools from 68.2.2 to 71.1.0 ([#3074](https://github.com/quay/quay/issues/3074))
### [Redhat-3.12] Chore
- [1afe69945](https://github.com/quay/quay/commit/1afe699459527b6466479aefd3cd801e0c692ace): change docker-compose to 'docker compose' ([#3110](https://github.com/quay/quay/issues/3110))
### [Redhat-3.12] Deps
- [535a65b35](https://github.com/quay/quay/commit/535a65b3591b431ded6c28f5bf06570062e2c28c): bump PyMySQL version (PROJQUAY-7251) ([#3114](https://github.com/quay/quay/issues/3114))
### [Redhat-3.12] Events
- [5b22b19a9](https://github.com/quay/quay/commit/5b22b19a9b0765cf5f7ca23395390adc954a666d): fix notification methods for image expiry events (PROJQUAY-7487) ([#3055](https://github.com/quay/quay/issues/3055))
### [Redhat-3.12] Logging
- [2cb7d2c30](https://github.com/quay/quay/commit/2cb7d2c303fc940c1005b1c3a779b67a234495f4): reduce noise in quay logs and add missing worker names (PROJQUAY-6562) ([#3108](https://github.com/quay/quay/issues/3108))
### [Redhat-3.12] Registry
- [654d7bb58](https://github.com/quay/quay/commit/654d7bb5897d3dd6fb333373ea37842d894fcbee): fix missing exception import (PROJQUAY-7598) ([#3136](https://github.com/quay/quay/issues/3136))
- [a87f935fe](https://github.com/quay/quay/commit/a87f935fe577b52b399e0e792e780832ffe4052a): return 400 instead of 404 for manifest errors on referrers api (PROJQUAY-7523) ([#3081](https://github.com/quay/quay/issues/3081))
### [Redhat-3.12] Storage(StorageClasses)
- [bafff30d4](https://github.com/quay/quay/commit/bafff30d44743937da49d39f9c74c9cee66010db): support changing signature version for pre-signed URL (PROJQUAY-7491) ([#3090](https://github.com/quay/quay/issues/3090))
### [Redhat-3.12] Ui
- [d3be959bb](https://github.com/quay/quay/commit/d3be959bb7e103108b367af016b5655224e660f1): add search bar for usage logs (PROJQUAY-7109) ([#3096](https://github.com/quay/quay/issues/3096))

<a name="v3.12.0"></a>
## [v3.12.0] - 2024-07-18
### Api
- [e0573f923](https://github.com/quay/quay/commit/e0573f9230aadbc4a266ceb7a5544e25c0cc00c8): OCI-compliant tag listing behavior with limit = 0 (PROJQUAY-7327) ([#2954](https://github.com/quay/quay/issues/2954))
- [e73d096b2](https://github.com/quay/quay/commit/e73d096b28b06c2f657746a0f8afadb7927c359d): OCI compliant tag listing and pagination (PROJQUAY-6931) ([#2884](https://github.com/quay/quay/issues/2884))
- [d1124350b](https://github.com/quay/quay/commit/d1124350bab5416961b491db82ad2deb008ee81f): adding endpoints to FEATURE_SUPERUSERS_FULL_ACCESS (PROJQUAY-7045) ([#2924](https://github.com/quay/quay/issues/2924))
- [470141eb8](https://github.com/quay/quay/commit/470141eb879b085f3a93e3a435aca9dbee79854d): human-readable limit requests for quotas (PROJQUAY-7122) ([#2847](https://github.com/quay/quay/issues/2847))
- [f24176700](https://github.com/quay/quay/commit/f24176700532370281d65486ac7ffe1043e4c8b6): reducing db calls in repo list endpoints with quota enabled (PROJQUAY-6895) ([#2770](https://github.com/quay/quay/issues/2770))
### Autoprune
- [261f62a59](https://github.com/quay/quay/commit/261f62a598c3b19a6d9598ecdf2f0b5dc6ab0c33): autoprune model changes for image expiry events (PROJQUAY-7076) ([#2985](https://github.com/quay/quay/issues/2985))
- [7ef664a64](https://github.com/quay/quay/commit/7ef664a64637b25d9dc636165d240a05f86ebd76): Registry level autopruning (PROJQUAY-7392) ([#2950](https://github.com/quay/quay/issues/2950))
- [3e55c5940](https://github.com/quay/quay/commit/3e55c5940b6e470b169b4e4aec32530d9db036b0): add alembic script to remove unique constraint on index (PROJQUAY-6782) ([#2725](https://github.com/quay/quay/issues/2725))
### Backend
- [6688bcca0](https://github.com/quay/quay/commit/6688bcca0971dd99cc007c48e5f95d6096297e7b): implement basic functionality (PROJQUAY-7076) ([#2984](https://github.com/quay/quay/issues/2984))
### Build(Deps)
- [377e858f9](https://github.com/quay/quay/commit/377e858f9a7bff946888695616ea7f70b52654c0): bump sanitize-html from 2.10.0 to 2.13.0 in /web ([#2976](https://github.com/quay/quay/issues/2976))
- [c9415826c](https://github.com/quay/quay/commit/c9415826c39b8b349738aebda3339c4d1fbbc077): bump ejs from 3.1.6 to 3.1.10 in /web ([#2857](https://github.com/quay/quay/issues/2857))
- [0c6d28b67](https://github.com/quay/quay/commit/0c6d28b6784e3da6c5bc8525ffd77dc32f951b3f): bump maxminddb from 1.5.2 to 2.6.2 ([#2951](https://github.com/quay/quay/issues/2951))
- [9d5e5e1f5](https://github.com/quay/quay/commit/9d5e5e1f5a6171f4c90d860b0da9150976751fb8): bump github.com/jackc/pgx/v4 from 4.18.1 to 4.18.3 in /config-tool ([#2768](https://github.com/quay/quay/issues/2768))
- [19e8dfe5c](https://github.com/quay/quay/commit/19e8dfe5c7c0a19cc01a50d57747e8fda01b9eb4): bump golang.org/x/crypto from 0.23.0 to 0.24.0 in /config-tool ([#2930](https://github.com/quay/quay/issues/2930))
- [95a48ce33](https://github.com/quay/quay/commit/95a48ce33ede69069d71879f408452219cacf3ff): bump braces and webpack in /web ([#2944](https://github.com/quay/quay/issues/2944))
- [01999c70b](https://github.com/quay/quay/commit/01999c70bde71b8819a7f3c0d5f3797dd4a560bd): bump urllib3 from 1.26.18 to 1.26.19 ([#2957](https://github.com/quay/quay/issues/2957))
- [ac5d3cb7b](https://github.com/quay/quay/commit/ac5d3cb7b4ebf10e647e514ff21d7cb6b48c59cb): bump authlib from 1.2.1 to 1.3.1 ([#2937](https://github.com/quay/quay/issues/2937))
- [18f6ca537](https://github.com/quay/quay/commit/18f6ca5378e5c9f1385679229f754ef311281baf): bump chardet from 3.0.4 to 5.2.0 ([#2915](https://github.com/quay/quay/issues/2915))
- [579dc474c](https://github.com/quay/quay/commit/579dc474caa17efe99c154c5993fd379c78e80ad): bump cachetools from 4.0.0 to 5.3.3 ([#2912](https://github.com/quay/quay/issues/2912))
- [f04fd0538](https://github.com/quay/quay/commit/f04fd05385270389d3f7f0dd76434cfbb782eb9e): bump requests from 2.31.0 to 2.32.2 ([#2908](https://github.com/quay/quay/issues/2908))
- [527286304](https://github.com/quay/quay/commit/527286304f162fdc7256fad0fcc05f105d3209c7): bump oslo-serialization from 2.29.2 to 5.4.0 ([#2699](https://github.com/quay/quay/issues/2699))
- [3166c5fed](https://github.com/quay/quay/commit/3166c5fed9869bea82b7f99607f09836aae960fc): bump pillow from 10.0.1 to 10.3.0 ([#2804](https://github.com/quay/quay/issues/2804))
- [d6664d54b](https://github.com/quay/quay/commit/d6664d54b8aa2cde52497e925c4461d16065b901): bump [@babel](https://github.com/babel)/traverse from 7.17.10 to 7.23.2 in /web ([#2415](https://github.com/quay/quay/issues/2415))
- [73060011e](https://github.com/quay/quay/commit/73060011e39e443c369c2434c8f119b37de1cc38): bump follow-redirects from 1.15.4 to 1.15.6 in /web ([#2764](https://github.com/quay/quay/issues/2764))
- [003fa3547](https://github.com/quay/quay/commit/003fa3547e7e22fc5f71e6473619d0a7f689ae09): bump golang.org/x/crypto from 0.21.0 to 0.23.0 in /config-tool ([#2870](https://github.com/quay/quay/issues/2870))
- [357e88ef0](https://github.com/quay/quay/commit/357e88ef080325a29b03acff00539f9c7c3af511): bump tqdm from 4.66.1 to 4.66.4 ([#2861](https://github.com/quay/quay/issues/2861))
- [fd6a35f1e](https://github.com/quay/quay/commit/fd6a35f1ea7de5b8b2bc71a096b4468b81646279): bump tqdm from 4.66.1 to 4.66.3 ([#2859](https://github.com/quay/quay/issues/2859))
- [507574e99](https://github.com/quay/quay/commit/507574e993eac718a19a62e37148f13ab618eb81): bump gunicorn from 21.2.0 to 22.0.0 ([#2825](https://github.com/quay/quay/issues/2825))
- [527a72914](https://github.com/quay/quay/commit/527a72914c29adac4facbe9107ccf0a13e3c3b0e): bump express from 4.17.3 to 4.19.2 in /web ([#2799](https://github.com/quay/quay/issues/2799))
- [763a4b02e](https://github.com/quay/quay/commit/763a4b02eee69bfcff6e5255b9358bf92bebfb6b): bump jinja2 from 3.1.3 to 3.1.4 ([#2866](https://github.com/quay/quay/issues/2866))
- [0c87ee10f](https://github.com/quay/quay/commit/0c87ee10ff1f4f5fdb68bd961e1d169b30fc19a2): bump idna from 3.4 to 3.7 ([#2815](https://github.com/quay/quay/issues/2815))
- [4304670e5](https://github.com/quay/quay/commit/4304670e5a0f6fb02e7b03e2fd2b38b5b1babe70): bump golang.org/x/net from 0.19.0 to 0.23.0 in /config-tool ([#2828](https://github.com/quay/quay/issues/2828))
- [c54611502](https://github.com/quay/quay/commit/c54611502175b2d2a8697b15cfe520d7846cf5bc): bump webpack-dev-middleware from 5.3.1 to 5.3.4 in /web ([#2790](https://github.com/quay/quay/issues/2790))
### Build(Deps-Dev)
- [ee3ea3846](https://github.com/quay/quay/commit/ee3ea3846dee73dba84227a1fb075bc45ae67e47): bump braces from 3.0.2 to 3.0.3 in /config-tool/pkg/lib/editor ([#2943](https://github.com/quay/quay/issues/2943))
- [d2b93e241](https://github.com/quay/quay/commit/d2b93e24145145013c48cd7228afbb5c298307cc): bump types-tzlocal from 5.1.0.0 to 5.1.0.1 ([#2885](https://github.com/quay/quay/issues/2885))
- [a4082d4ea](https://github.com/quay/quay/commit/a4082d4ea02beb660bf58985ed91f5ff5ac08d9b): bump types-six from 1.16.21.9 to 1.16.21.20240513 ([#2888](https://github.com/quay/quay/issues/2888))
- [76459cc16](https://github.com/quay/quay/commit/76459cc16f4a4b374ddccf3713629b6ada1d3a81): bump [@typescript](https://github.com/typescript)-eslint/eslint-plugin from 5.19.0 to 5.62.0 in /web ([#2688](https://github.com/quay/quay/issues/2688))
- [077fbae74](https://github.com/quay/quay/commit/077fbae7413bdb8636c867c3ad95b996d5f3316b): bump types-enum34 from 1.1.1 to 1.1.8 ([#2383](https://github.com/quay/quay/issues/2383))
- [13cd79aa6](https://github.com/quay/quay/commit/13cd79aa6f94e25fd17f3aa30933a5c146928c7e): bump black from 22.3.0 to 24.4.2 ([#2849](https://github.com/quay/quay/issues/2849))
- [a78423c58](https://github.com/quay/quay/commit/a78423c5822d859e87016d3daeb1037770e13aa0): bump types-toposort from 1.10.0.0 to 1.10.0.1 ([#2373](https://github.com/quay/quay/issues/2373))
- [71b9ab58d](https://github.com/quay/quay/commit/71b9ab58dbdbd268c9d7c5f81a1a6ba111345b23): bump express from 4.18.2 to 4.19.2 ([#2800](https://github.com/quay/quay/issues/2800))
- [2332a0516](https://github.com/quay/quay/commit/2332a0516207dc5037ca8ff2ebe44998ce24dab7): bump black from 22.3.0 to 24.3.0 ([#2779](https://github.com/quay/quay/issues/2779))
- [4bfad98e9](https://github.com/quay/quay/commit/4bfad98e9cd4fbda16e4d1589df7fc2616a2cbdc): bump follow-redirects from 1.12.1 to 1.15.6 in /config-tool/pkg/lib/editor ([#2759](https://github.com/quay/quay/issues/2759))
### Cache
- [a5ab17077](https://github.com/quay/quay/commit/a5ab170773d8f0f6e725cbf8b346423f10821b0a): handle cache value size limit in memcached (PROJQUAY-7239) ([#2914](https://github.com/quay/quay/issues/2914))
### Chore
- [074f35ee9](https://github.com/quay/quay/commit/074f35ee993e0e77cf2d89e50749f478dc84ab73): Update alembic migration script to support sqlite db (PROJQUAY-7097) ([#2839](https://github.com/quay/quay/issues/2839))
- [98c44a185](https://github.com/quay/quay/commit/98c44a18582d070099931b5395013541c59a2704): remove unused jwt image ([#2946](https://github.com/quay/quay/issues/2946))
- [42d0889e3](https://github.com/quay/quay/commit/42d0889e31270d89a7e78ca5de76a4fed32bc631): Bump codecov/codecov-action to v4 ([#2881](https://github.com/quay/quay/issues/2881))
- [09df48b5e](https://github.com/quay/quay/commit/09df48b5eedb8f37d453de04d7c5f3ad80fcb667): fix typo (PROJQUAY-6397) ([#2786](https://github.com/quay/quay/issues/2786))
- [943d95b98](https://github.com/quay/quay/commit/943d95b98aa432643acaa21b147344dbe0c96fe2): fix type check in read replica (PROJQUAY-6397) ([#2777](https://github.com/quay/quay/issues/2777))
### Database
- [bc06a3ef3](https://github.com/quay/quay/commit/bc06a3ef36e0b0446b2d6ae4a19ef1ee1ccaa622): adding subject_backfilled index to manifest table (PROJQUAY-7360) ([#2963](https://github.com/quay/quay/issues/2963))
### Db
- [70b03cadc](https://github.com/quay/quay/commit/70b03cadc39d1166ce12b79f7ea47920e94e526d): add postgresql_concurrently to subject backfill (PROJQUAY-7393) ([#2979](https://github.com/quay/quay/issues/2979))
- [6c371c540](https://github.com/quay/quay/commit/6c371c5406a9529339bf109521fc683998290ef4): updates for image expiry notification (PROJQUAY-7075) ([#2894](https://github.com/quay/quay/issues/2894))
- [587863193](https://github.com/quay/quay/commit/5878631934ef959c9459771031a3806293a6842f): add config variable for DB pooling (PROJQUAY-6397) ([#2783](https://github.com/quay/quay/issues/2783))
- [97b3e025d](https://github.com/quay/quay/commit/97b3e025de7b0bed34efb4615aa5b617ea760bdc): use read replica for selected queries (PROJQUAY-6397) ([#2758](https://github.com/quay/quay/issues/2758))
### Feat(Oidc)
- [e1a1feb29](https://github.com/quay/quay/commit/e1a1feb293e4863706974b9e1975c7a948121697): add OIDC_DISABLE_USER_ENDPOINT parameter (PROJQUAY-6908) ([#2773](https://github.com/quay/quay/issues/2773))
### Fix
- [5cef62db9](https://github.com/quay/quay/commit/5cef62db9d4d06bab9b6da3a449c8c24eca85510): remove TooManyTagsRequested check (PROJQUAY-6931) ([#2964](https://github.com/quay/quay/issues/2964))
### Ldap
- [65e727086](https://github.com/quay/quay/commit/65e727086ab9454c696820446dacd5f5549b7337): allow global readonly superuser to be filtered (PROJQUAY-7044) ([#2917](https://github.com/quay/quay/issues/2917))
### Logs
- [99d571a4a](https://github.com/quay/quay/commit/99d571a4a6ad368b3b49fd63ff46ed39ebca4447): allow without strict logging (PROJQUAY-7116) ([#2846](https://github.com/quay/quay/issues/2846))
- [3248a72da](https://github.com/quay/quay/commit/3248a72da68ee70f4bd2b00dd03adaf76719269c): adding support for Splunk HTTP Event collectors as producers (PROJQUAY-7124) ([#2855](https://github.com/quay/quay/issues/2855))
- [12aece5e8](https://github.com/quay/quay/commit/12aece5e871bc1599812f09f3bc766259c62cca5): increase usage logs worker timeout (PROJQUAY-7008) ([#2817](https://github.com/quay/quay/issues/2817))
- [4ae759323](https://github.com/quay/quay/commit/4ae7593238b9f433e312cf305fa0b0fddc14dd55): adjust graph padding dynamically (PROJQUAY-6857) ([#2754](https://github.com/quay/quay/issues/2754))
- [d0ed29b2f](https://github.com/quay/quay/commit/d0ed29b2f86441bf7b246ce422af98deaec90970): add button to hide/show logs (PROJQUAY-6826) ([#2757](https://github.com/quay/quay/issues/2757))
- [6f2905b10](https://github.com/quay/quay/commit/6f2905b10e0cd074a148044436c48c779f4cdf8a): add action log for team sync enable/disable (PROJQUAY-6763) ([#2750](https://github.com/quay/quay/issues/2750))
- [285ead905](https://github.com/quay/quay/commit/285ead90504e7402cb07ffcccc75e88ba9c3e52a): enable logs for user namespace (PROJQUAY-6855) ([#2751](https://github.com/quay/quay/issues/2751))
### Marketplace
- [1cc6d5292](https://github.com/quay/quay/commit/1cc6d5292dc09cf4040b6e9a572f5ecc4d46cfcd): check for terminated subscriptions when fetching details (PROJQUAY-7035) ([#2834](https://github.com/quay/quay/issues/2834))
- [dbfb47d6f](https://github.com/quay/quay/commit/dbfb47d6fbbe16ef85a291b521de9ace6001bc95): change redhatsubscriptions model to return a list of customer ids (PROJQUAY-7129) ([#2868](https://github.com/quay/quay/issues/2868))
- [a69a45073](https://github.com/quay/quay/commit/a69a4507362e75ebe74a7968dc22a2764bba84a2): change api call to return array of customer ids (PROJQUAY-7129) ([#2867](https://github.com/quay/quay/issues/2867))
- [5f2c6ea08](https://github.com/quay/quay/commit/5f2c6ea0875fcbcd74aa6b3ade5de107decb661d): consider new skus in exclusion (PROJQUAY-6905) ([#2794](https://github.com/quay/quay/issues/2794))
- [131d66d13](https://github.com/quay/quay/commit/131d66d13fc90d57a010ecfeb1e40e44ee205815): add a check for masterEndSystemName when fetching subscriptions (PROJQUAY-6905) ([#2775](https://github.com/quay/quay/issues/2775))
- [5db425111](https://github.com/quay/quay/commit/5db42511148a7e9ffc7d260ab94ac0b200d5b718): add expiration check to org subscription operations (PROJQUAY-6716) ([#2696](https://github.com/quay/quay/issues/2696))
### Nginx
- [7eb752ba0](https://github.com/quay/quay/commit/7eb752ba0a6f49e3dca421ec5b45c832993171f0): add rule to route /updateuser to old ui (PROJQUAY-6722) ([#2706](https://github.com/quay/quay/issues/2706))
### Oauth
- [a6918da54](https://github.com/quay/quay/commit/a6918da548f6c9f1ab9c8bcd82bd341bbe488c1c): logging assign oauth action to audit logs (PROJQUAY-7431) ([#3033](https://github.com/quay/quay/issues/3033)) ([#3034](https://github.com/quay/quay/issues/3034))
- [e4f05583c](https://github.com/quay/quay/commit/e4f05583c12d38339dcd6e7e99a946fcaad7c211): allowing to assign token to user (PROJQUAY-7074) ([#2869](https://github.com/quay/quay/issues/2869))
### Observability
- [3ee51a640](https://github.com/quay/quay/commit/3ee51a6404b75f0b18d094db078cf63cc7f3975d): move catchpoint_datasource to new cluster (PROJQUAY-7007) ([#2816](https://github.com/quay/quay/issues/2816))
### Oidc
- [81682c96d](https://github.com/quay/quay/commit/81682c96d0671036555328a03a32196030a1e8fa): ask for group object id for azure oauth login (PROJQUAY-6917) ([#2805](https://github.com/quay/quay/issues/2805))
- [298373a3d](https://github.com/quay/quay/commit/298373a3db7a2d3da30816e136fc35749961c5f8): allows users to login via cli (PROJQUAY-6873) ([#2748](https://github.com/quay/quay/issues/2748))
- [3983b7309](https://github.com/quay/quay/commit/3983b730972a03956bdaa6e6f516cc3c7e78ea48): use federated login service to sync quay teams (PROJQUAY-6741) ([#2724](https://github.com/quay/quay/issues/2724))
### Quota
- [0de7f6f5d](https://github.com/quay/quay/commit/0de7f6f5deb39e3b8dfec22d8ddbb709b15d5440): adding VERIFY_QUOTA config option (PROJQUAY-6945) ([#2798](https://github.com/quay/quay/issues/2798))
- [d2a1fedab](https://github.com/quay/quay/commit/d2a1fedab495ff639bfb93a20c83855fcb862ba1): refactor, tests, and optimizations (PROJQUAY-6735) ([#2712](https://github.com/quay/quay/issues/2712))
- [4f0db4b90](https://github.com/quay/quay/commit/4f0db4b90f2d2dd940f921b79ea3b0dbc254b374): feature flagging quota edit/view/enforce (PROJQUAY-6734) ([#2709](https://github.com/quay/quay/issues/2709))
### Readme
- [16897e987](https://github.com/quay/quay/commit/16897e9870c9738ab6d8f6493ccc1a5c4985e001): adding community meeting link (PROJQUAY-6925) ([#2785](https://github.com/quay/quay/issues/2785))
### Registry
- [4546163e8](https://github.com/quay/quay/commit/4546163e8339c53054f3097c413a94dc7f5da842): implements the OCI 1.1 referrers API (PROJQUAY-7280) ([#2597](https://github.com/quay/quay/issues/2597))
### Secscan
- [6392ca972](https://github.com/quay/quay/commit/6392ca972a6e3deb31fa74929f781200d771e511): Fix Slack notification creation on initial index (PROJQUAY-7037) ([#2923](https://github.com/quay/quay/issues/2923))
- [66fbe49ee](https://github.com/quay/quay/commit/66fbe49ee24ad8b21e79a0af5a48740b74d0a5b0): implement basescore/cveid (PROJQUAY-6697) ([#2684](https://github.com/quay/quay/issues/2684))
### Security
- [ac12b5243](https://github.com/quay/quay/commit/ac12b5243ece9b450e0facbc5118ef6ef0c707d2): Add Vary header to 404 responses (PROJQUAY-7304) ([#2938](https://github.com/quay/quay/issues/2938))
### Storage
- [c7352f441](https://github.com/quay/quay/commit/c7352f4413ee0ea8685d81115515349d02838c3b): add debug log for time taken to upload blob (PROJQUAY-7328) ([#2962](https://github.com/quay/quay/issues/2962))
- [c348df705](https://github.com/quay/quay/commit/c348df705ff9cf41c7133465b80b03bcb0b524eb): use managed copy for single chunk uploads (PROJQUAY-7328) ([#2959](https://github.com/quay/quay/issues/2959))
- [a8e6a6406](https://github.com/quay/quay/commit/a8e6a6406dae5da7345917ad8be317034e30e246): Add min chunk size for S3 storage for multipart upload (PROJQUAY-7328) ([#2949](https://github.com/quay/quay/issues/2949))
- [ec2ee2f98](https://github.com/quay/quay/commit/ec2ee2f98ef3405f5fa5c955a8d57478e288dd49): Add S3 optimization for CloudFlare provider (PROJQUAY-7267) ([#2913](https://github.com/quay/quay/issues/2913))
- [e28d0837d](https://github.com/quay/quay/commit/e28d0837df1c15a581172462b9350a2d7ed40362): add repo_name to direct download url parameter (PROJQUAY-7020) ([#2826](https://github.com/quay/quay/issues/2826))
- [0da709019](https://github.com/quay/quay/commit/0da709019b80be7067f6af50ad21c9d1c09496a9): Increase GCP timeout (PROJQUAY-6819) ([#2729](https://github.com/quay/quay/issues/2729))
### Teamsync
- [6bf6c2b18](https://github.com/quay/quay/commit/6bf6c2b1810c89a2b9c2b56dab19610cd97732f8): run team sync worker for teams synced via ldap or keystone (PROJQUAY-6762) ([#2788](https://github.com/quay/quay/issues/2788))
### Ui
- [9281363e8](https://github.com/quay/quay/commit/9281363e878901a31973595154da811f085f41b4): adding message that registry wide autoprune has been enabled (PROJQUAY-7452) ([#3045](https://github.com/quay/quay/issues/3045))
- [8812ebc16](https://github.com/quay/quay/commit/8812ebc16d262ea22cc4ecd8d8e38a15bf253121): Frontend changes for repo image expiry notification (PROJQUAY-7078) ([#2986](https://github.com/quay/quay/issues/2986))
- [1d4865a0f](https://github.com/quay/quay/commit/1d4865a0f963259996f5c3461535402204186f0a): adjust large legends for usage logs (PROJQUAY-7384) ([#2978](https://github.com/quay/quay/issues/2978))
- [85ecb7cbf](https://github.com/quay/quay/commit/85ecb7cbfd595a9199a63f950b4e20e3b9823a18): show 'unlimited' if private repo count is over max number (PROJQUAY-7016) ([#2824](https://github.com/quay/quay/issues/2824))
- [a35009a9c](https://github.com/quay/quay/commit/a35009a9cfaec6c4ce1b506e852915cae85edeeb): show repo count in marketplace UI (PROJQUAY-7185) ([#2875](https://github.com/quay/quay/issues/2875))
- [d10c868ed](https://github.com/quay/quay/commit/d10c868edc5f8aaa618c7a68d8ebcf2e6a423082): send recovery email option in superusers panel (PROJQUAY-7195) ([#2879](https://github.com/quay/quay/issues/2879))
- [165dc6cd9](https://github.com/quay/quay/commit/165dc6cd977a0680ad7e88d1e5905b6cf74e5a9a): fix locale and layout issues with the time picker in tag expiration modal (PROJQUAY-7069) ([#2840](https://github.com/quay/quay/issues/2840))
- [f0bce432c](https://github.com/quay/quay/commit/f0bce432c21aa1a56657df5b6ec8b2767241914c): disable invited tab when team is synced (PROJQUAY-6831) ([#2838](https://github.com/quay/quay/issues/2838))
- [17c41ff45](https://github.com/quay/quay/commit/17c41ff45e9f751464fc67062921f12e30b94ee3): overview page fixes (PROJQUAY-7107) ([#2843](https://github.com/quay/quay/issues/2843))
- [05388866d](https://github.com/quay/quay/commit/05388866db556807b26b8335259fd6672b7539d9): fixing failing cypress test (PROJQUAY-7106) ([#2841](https://github.com/quay/quay/issues/2841))
- [a3ece324c](https://github.com/quay/quay/commit/a3ece324c3305580d14b3eea29e4ac60b459d0d9): batching requests in repository list page (PROJQUAY-6972) ([#2827](https://github.com/quay/quay/issues/2827))
- [5798dd500](https://github.com/quay/quay/commit/5798dd5006ab98a12316b1786c309826aa1a286c): Allow to configure the Kubernetes pull secret scope for Robot Tokens (PROJQUAY-7012) ([#2823](https://github.com/quay/quay/issues/2823))
- [c02551b5f](https://github.com/quay/quay/commit/c02551b5fce40a012c754dcb50a22f0f156ef479): non org admins cannot remove team sync (PROJQUAY-6924) ([#2787](https://github.com/quay/quay/issues/2787))
- [aacbf97d1](https://github.com/quay/quay/commit/aacbf97d1be58323794fd9f725a0bff3495600d2): Add human readable autoprune policy method type (PROJQUAY-6918) ([#2781](https://github.com/quay/quay/issues/2781))
- [bf766a828](https://github.com/quay/quay/commit/bf766a828852cf3462aa2de6a02ce6e65b810fbf): dont show username password signin when auth_type is oidc (PROJQUAY-6740) ([#2778](https://github.com/quay/quay/issues/2778))
- [49eddb992](https://github.com/quay/quay/commit/49eddb992bd764dd655e9ee272073c69b12d47f7): changed wording from 'Vulnerabilities' to 'Advisories' on Security tab (PROJQUAY-6638) ([#2772](https://github.com/quay/quay/issues/2772))
- [ed7ea5759](https://github.com/quay/quay/commit/ed7ea5759d4afd461fee36f2c23270305aa50def): rename directory sync to team sync (PROJQUAY-6880) ([#2752](https://github.com/quay/quay/issues/2752))
- [2c11f0da1](https://github.com/quay/quay/commit/2c11f0da1953df976be25fa4b2995abf98244b71): updating nginx routing rule for userfiles (PROJQUAY-6841) ([#2735](https://github.com/quay/quay/issues/2735))
- [061412abe](https://github.com/quay/quay/commit/061412abe9309b1054cd5c41b648b0791eea9b85): show delete option for robot accounts when team is synced with external group (PROJQUAY-6828) ([#2737](https://github.com/quay/quay/issues/2737))
- [234243ddc](https://github.com/quay/quay/commit/234243ddc4ea66b0040d74c6499a78d68c8c59d6): add description for log kind autoprune policy (PROJQUAY-6781) ([#2727](https://github.com/quay/quay/issues/2727))
- [a509ea1d3](https://github.com/quay/quay/commit/a509ea1d3bc7117040203a3bc1b5950e8cb0b1e5): show repository autoprune tab only for repo write permission (PROJQUAY-6780) ([#2723](https://github.com/quay/quay/issues/2723))
- [2cf6b6019](https://github.com/quay/quay/commit/2cf6b60190fb98598c313a0012cd5673f98430f4): not displaying build tab when repo is mirror or readonly (PROJQUAY-6827) ([#2730](https://github.com/quay/quay/issues/2730))
### [Redhat-3.12] Api
- [9acc9142d](https://github.com/quay/quay/commit/9acc9142d0db0186a8d373cf8450f4267d3ca457): adding permissions for global readonly superuser (PROJQUAY-7177) ([#3010](https://github.com/quay/quay/issues/3010))
### [Redhat-3.12] Config
- [da8f93c22](https://github.com/quay/quay/commit/da8f93c2211f9ab4265252b12c5f2d0d096aefbd): enable the referrers api by default (PROJQUAY-7499) ([#3049](https://github.com/quay/quay/issues/3049))
### [Redhat-3.12] Configtool
- [8b3524d7a](https://github.com/quay/quay/commit/8b3524d7a9f9dd0d978d3c14821940039ccd5fc1): default namespace autoprune policy validation (PROJQUAY-7407) ([#3030](https://github.com/quay/quay/issues/3030))
### [Redhat-3.12] Events
- [414ea00b6](https://github.com/quay/quay/commit/414ea00b6d7d4fbc7cbb96e45d414f3c19a8c595): Expose notification rerun time interval in a variable (PROJQUAY-7441) ([#3012](https://github.com/quay/quay/issues/3012))
### [Redhat-3.12] Nginx
- [2ecbdf632](https://github.com/quay/quay/commit/2ecbdf6323a600f614dd76f8ed83a410cfa4e15a): add email confirm route to new web ui (PROJQUAY-7444) ([#3039](https://github.com/quay/quay/issues/3039))
### [Redhat-3.12] Oauth
- [27f4e121e](https://github.com/quay/quay/commit/27f4e121ef5057972e66b51f17cd32dc638c3abf): clarifying message on creating oauth token (PROJQUAY-7434) ([#3037](https://github.com/quay/quay/issues/3037))
- [7cffda5e7](https://github.com/quay/quay/commit/7cffda5e7496b8e19e6d1a9d629b7446e71d8cc5): adding check for assignment uuid when creating token (PROJQUAY-7457) ([#3005](https://github.com/quay/quay/issues/3005))
### [Redhat-3.12] Registry
- [ae99470d5](https://github.com/quay/quay/commit/ae99470d5c67cafc831706b5b5d35670a6220524): hidden tag should be included when checking a manifest's referrers (PROJQUAY-7519) ([#3052](https://github.com/quay/quay/issues/3052))
- [0c63e3b26](https://github.com/quay/quay/commit/0c63e3b26772dcbc93759f3ad345126f8f12a9bf): add artifact types and annotations to referrers index response (PROJQUAY-7481) ([#3050](https://github.com/quay/quay/issues/3050))
- [7785b4def](https://github.com/quay/quay/commit/7785b4defb5cbcb965a44ce47ca547b2f9218cea): index manifest artifact type for filtering (PROJQUAY-7471) ([#3040](https://github.com/quay/quay/issues/3040))
### [Redhat-3.12] Storage(RadosGWStorage)
- [d248f173f](https://github.com/quay/quay/commit/d248f173f9f82fc800e4ca583002dfd47c356d01): add Region to RadosGWStorage for multi-zone setups (PROJQUAY-7300) ([#2994](https://github.com/quay/quay/issues/2994))
### [Redhat-3.12] Ui
- [401382f51](https://github.com/quay/quay/commit/401382f516b19d00c5c588954ddddadb4ad39bf5): assign OAuth token to user form checks (PROJQUAY-7433) ([#3046](https://github.com/quay/quay/issues/3046))
- [a06b6e929](https://github.com/quay/quay/commit/a06b6e929c7a38b78ba885fa2dfc425f6b995dc1): show image expiry trigger in usage logs (PROJQUAY-7466) ([#3019](https://github.com/quay/quay/issues/3019))
- [a0dabcb54](https://github.com/quay/quay/commit/a0dabcb542e6a2e9c20381bf8c78cb21886a9fe5): add helper text for input (PROJQUAY-7442) ([#3017](https://github.com/quay/quay/issues/3017))
- [3e43a5f50](https://github.com/quay/quay/commit/3e43a5f50e025af0b1188388cb91eaec0060ba5a): fix for negative integers in image expiry days (PROJQUAY-7442) ([#3014](https://github.com/quay/quay/issues/3014))
### [Redhat-3.12] Webhook
- [c048af73b](https://github.com/quay/quay/commit/c048af73b4601e93b268fc30d156108c77e85b21): Fix failure in sending webhook POST requests (PROJQUAY-7468) ([#3027](https://github.com/quay/quay/issues/3027))

<a name="v3.11.13"></a>
## [v3.11.13] - 2025-08-27
### [Redhat 3.11] Deps
- [cba878d9c](https://github.com/quay/quay/commit/cba878d9c5b6f7cb7c2096cc519abf5e716ee560): update sha.js to 2.4.12 (PROJQUAY-9343) ([#4222](https://github.com/quay/quay/issues/4222))

<a name="v3.11.12"></a>
## [v3.11.12] - 2025-07-09
### [Redhat-3.11] Deps
- [7732a98b8](https://github.com/quay/quay/commit/7732a98b8a499322e1341a436b0b315f60a85a8d): update pbkdf2 to version 3.1.3 (PROJQUAY-9092) ([#4115](https://github.com/quay/quay/issues/4115))

<a name="v3.11.11"></a>
## [v3.11.11] - 2025-06-11
### Build
- [019dccf22](https://github.com/quay/quay/commit/019dccf22855c08fbc15ee65219a4b98b86b5d9f): Konflux 3.11 (PROJQUAY-8967) ([#3992](https://github.com/quay/quay/issues/3992))
### Chore
- [85ecb390f](https://github.com/quay/quay/commit/85ecb390fc7c4c422dc040489179497861a356c6): move github runners to ubuntu-22.04 ([#3783](https://github.com/quay/quay/issues/3783)) ([#3792](https://github.com/quay/quay/issues/3792))
### Chore(Deps)
- [34c372945](https://github.com/quay/quay/commit/34c372945b5f33302f8fb93c136df692722645f8): update konflux references ([#3906](https://github.com/quay/quay/issues/3906))
### Ci
- [1561d881d](https://github.com/quay/quay/commit/1561d881da07cdb82ea51cfe20ed88c70ad8dd83): fixing app type import (PROJQUAY-8991) ([#4037](https://github.com/quay/quay/issues/4037))
### Deps
- [c1613b191](https://github.com/quay/quay/commit/c1613b19185d501d7fb3e0f6dc3d109aaaec30c8): upgrading gevent (PROJQUAY-8938) ([#4030](https://github.com/quay/quay/issues/4030))
- [26c1ecb70](https://github.com/quay/quay/commit/26c1ecb704ee5774bea6b557235a8432fe260abf): fixing out of sync package lock ([#3854](https://github.com/quay/quay/issues/3854))
### [Redhat-3.11] Build
- [3bf6c06a2](https://github.com/quay/quay/commit/3bf6c06a20b02939823cea1678de5020ced41011): rpm lock for konflux builds (PROJQUAY-8930) ([#3994](https://github.com/quay/quay/issues/3994))
- [9f950d411](https://github.com/quay/quay/commit/9f950d411b27a5139c0d504c49120a59bc70b56a): updating hack script for gathering python dependencies on konflux (PROJQUAY-8804) ([#3987](https://github.com/quay/quay/issues/3987))
- [fa4d86f50](https://github.com/quay/quay/commit/fa4d86f5085a6d2a1f4a5e8bd03cd20e82e7937c): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3982](https://github.com/quay/quay/issues/3982))
- [8d92df214](https://github.com/quay/quay/commit/8d92df2146f5215e9a9e2ac796c7f55af4c335f4): add artifacts lockfile (PROJQUAY-8931) ([#3935](https://github.com/quay/quay/issues/3935))
### [Redhat-3.11] Cve
- [ec3246713](https://github.com/quay/quay/commit/ec3246713ea83cb5560050fea0992f93409fdcb1): upgrade elliptic version to 6.5.7 (PROJQUAY-7595) ([#3771](https://github.com/quay/quay/issues/3771))
### [Redhat-3.11] Dockerfile
- [d3f0d4ca1](https://github.com/quay/quay/commit/d3f0d4ca1c1fc6fc822fd17f1aba3552a8396021): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#4012](https://github.com/quay/quay/issues/4012))
- [f0661f2f6](https://github.com/quay/quay/commit/f0661f2f6cf96a3baa80fbeed56f0c77df432850): dockerfile changes for konflux (PROJQUAY-8804) ([#3825](https://github.com/quay/quay/issues/3825))
### [Redhat-3.11] Proxycache(Permissions)
- [a40d72ddc](https://github.com/quay/quay/commit/a40d72ddc8cd3aef86209c1346032b453e1d633c): CVE-2025-4374 (PROJQUAY-8892) ([#3962](https://github.com/quay/quay/issues/3962))

<a name="v3.11.10"></a>
## [v3.11.10] - 2025-03-25
### Chore
- [41fe18a69](https://github.com/quay/quay/commit/41fe18a69a72875d887c761a5602a74a53b54ac7): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3706](https://github.com/quay/quay/issues/3706)) ([#3712](https://github.com/quay/quay/issues/3712))
### [Redhat-3.11] Chore
- [7f1b01c0d](https://github.com/quay/quay/commit/7f1b01c0d0ac940f706ec60672612e53d1fc0a55): Change in the CIDR for Z ([#3704](https://github.com/quay/quay/issues/3704))
### [Redhat-3.11] Deps
- [1a5e5d37f](https://github.com/quay/quay/commit/1a5e5d37fd71de19303f31830a2636f308a8fc34): bump gunicorn (PROJQUAY-8726) ([#3734](https://github.com/quay/quay/issues/3734))

<a name="v3.11.9"></a>
## [v3.11.9] - 2025-02-12
### Deps
- [a4a607a27](https://github.com/quay/quay/commit/a4a607a276fa5accc71b9f06b626d97bb6b0f4fc): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3629](https://github.com/quay/quay/issues/3629)) ([#3638](https://github.com/quay/quay/issues/3638))
### [Redhat-3.11] Chore
- [84bf7f890](https://github.com/quay/quay/commit/84bf7f890da9df89708e959120b7dfd04efeb5b9): fix for wide open ssh for vsi for Z ([#3646](https://github.com/quay/quay/issues/3646))

<a name="v3.11.8"></a>
## [v3.11.8] - 2025-01-27
### Dep
- [bf6570225](https://github.com/quay/quay/commit/bf6570225c0d13b17b4d5cc1d5d9767c9d38d013): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3547](https://github.com/quay/quay/issues/3547))
### Ui
- [964ddbd59](https://github.com/quay/quay/commit/964ddbd5928ae656fabd74dbae66df51dcfe2cee): fixing cypress flake (PROJQUAY-8352) ([#3519](https://github.com/quay/quay/issues/3519))
### [Redhat-3.11] Dep
- [8e328ef15](https://github.com/quay/quay/commit/8e328ef15b718f22aef04bd62969aa61e152489c): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3533](https://github.com/quay/quay/issues/3533))

<a name="v3.11.7"></a>
## [v3.11.7] - 2024-12-11
### Deps
- [86d64defa](https://github.com/quay/quay/commit/86d64defa691abc8939d1e7949a6c9c94b58cb95): Upgrade express and dependencies (PROJQUAY-7799) ([#3432](https://github.com/quay/quay/issues/3432))
- [71a765d08](https://github.com/quay/quay/commit/71a765d0848b10afcc92231a5eb465042a1c010e): bump certifi (PROJQUAY-7620) ([#3247](https://github.com/quay/quay/issues/3247))
### [Redhat-3.11] Build(Deps)
- [e3bf03ad2](https://github.com/quay/quay/commit/e3bf03ad20338c552f914ac7b067ac7e48473b55): reverting back the support for s390x which has been removed temporarily(PROJECTQUAY-7960) ([#3295](https://github.com/quay/quay/issues/3295))
- [74657406b](https://github.com/quay/quay/commit/74657406b3c1b0591737d1fc8c74a0daadc54169): bump urllib3 from 1.26.18 to 1.26.19 ([#3243](https://github.com/quay/quay/issues/3243))
- [455ebf6ee](https://github.com/quay/quay/commit/455ebf6ee2c9091ef8b22291f4089903fa72505d): bump pillow from 10.0.1 to 10.3.0 ([#3239](https://github.com/quay/quay/issues/3239))
- [dc9e7d015](https://github.com/quay/quay/commit/dc9e7d015e063f168363002833c86516e53dccb5): bump idna from 3.4 to 3.7 ([#3242](https://github.com/quay/quay/issues/3242))
### [Redhat-3.11] Dep
- [e64123630](https://github.com/quay/quay/commit/e64123630560858de3f8c62c665ccdc6d79c3831): updating axios (PROJQUAY-7657) ([#3498](https://github.com/quay/quay/issues/3498))
### [Redhat-3.11] Deps
- [80aa9a8f1](https://github.com/quay/quay/commit/80aa9a8f1cd0c6a2a58da5ae3524d61253b367c8): downgrading cryptography ([#3496](https://github.com/quay/quay/issues/3496))
- [885cfd0f3](https://github.com/quay/quay/commit/885cfd0f369f1589cb39c9675412945b4bafb61b): bump protobuf (PROJQUAY-7970) ([#3486](https://github.com/quay/quay/issues/3486))
- [824e3794f](https://github.com/quay/quay/commit/824e3794fca09159c6564b0855ce7085248392a0): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3484](https://github.com/quay/quay/issues/3484))
### [Redhat-3.11] Ui
- [6734c4b78](https://github.com/quay/quay/commit/6734c4b78dbbc73a179b6f3cdc4c9f956fccea58): removing bootbox ([#3497](https://github.com/quay/quay/issues/3497))

<a name="v3.11.6"></a>
## [v3.11.6] - 2024-09-18
### Deps
- [735bea8a9](https://github.com/quay/quay/commit/735bea8a96ebf47881d093999be0293b34b1b0ca): Bump jinja2 (PROJQUAY-7288) ([#3220](https://github.com/quay/quay/issues/3220))
- [3418f528a](https://github.com/quay/quay/commit/3418f528a1a2934c9b80af94928bd6fad5321715): Bump gunicorn to 22.0.0 (PROJQUAY-7018) ([#3176](https://github.com/quay/quay/issues/3176))
- [3128737a6](https://github.com/quay/quay/commit/3128737a61507b4f69df6438e8553a84b88ad12b): bump requests library to 2.32.2 (PROJQUAY-7259) ([#3177](https://github.com/quay/quay/issues/3177))
### [Redhat-3.11] Build(Deps)
- [d59bf7967](https://github.com/quay/quay/commit/d59bf79677e3916ce2825cf7dc84ede3e5dad885): bump authlib from 1.2.1 to 1.3.1 ([#3238](https://github.com/quay/quay/issues/3238))
- [1e725c3a1](https://github.com/quay/quay/commit/1e725c3a1648ec0ad32812c7949777e69cf03abd): bump webob from 1.8.6 to 1.8.8 ([#3221](https://github.com/quay/quay/issues/3221))
### [Redhat-3.11] Deps
- [e33e505de](https://github.com/quay/quay/commit/e33e505de627225aa14351398b1f39ece9752139): Bump werkzeug to 3.0.3 (PROJQUAY-7142) ([#3211](https://github.com/quay/quay/issues/3211))
### [Redhat-3.11] Nginx
- [c94045450](https://github.com/quay/quay/commit/c94045450e227a056bcf7627255acc056ba61c74): dropping x-forwarded-host (PROJQUAY-7561) ([#3204](https://github.com/quay/quay/issues/3204))
### [Redhat-3.11] Task
- [98a633ee7](https://github.com/quay/quay/commit/98a633ee7bb3b033f6c53b39d8516207bf636692): Temporary remove s390x support (PROJQUAY-7673) ([#3210](https://github.com/quay/quay/issues/3210))

<a name="v3.11.5"></a>
## [v3.11.5] - 2024-08-26

<a name="v3.11.4"></a>
## [v3.11.4] - 2024-08-08
### Docs
- [4ab61f7b9](https://github.com/quay/quay/commit/4ab61f7b9b87472f82afca292f41a86724c600f1): Point CHANGELOG.md to proper release notes (PROJQUAY-7604) ([#3125](https://github.com/quay/quay/issues/3125))
### [Redhat-3.11] Api
- [1012cb59d](https://github.com/quay/quay/commit/1012cb59dae0356944c2269e18e90944a53e19ba): adding global readonly user to list repo endpoint (PROJQUAY-7548) ([#3086](https://github.com/quay/quay/issues/3086))
- [681e6beb1](https://github.com/quay/quay/commit/681e6beb1ab4be36e165e1a6f29001c7fce3cf7d): adding token to global readonly user list robots (PROJQUAY-7544) ([#3082](https://github.com/quay/quay/issues/3082))
- [883f73d32](https://github.com/quay/quay/commit/883f73d32d662cb0c23e2bed712dbec1a5f1e6e9): adding global readonly superuser to superuser endpoints (PROJQUAY-7541) ([#3077](https://github.com/quay/quay/issues/3077))
- [b122de284](https://github.com/quay/quay/commit/b122de2843571f8e4b35679d51d34acc153dbef9): adding permissions for global readonly superuser (PROJQUAY-7544) ([#3079](https://github.com/quay/quay/issues/3079))
### [Redhat-3.11] Build(Deps)
- [5805b65e7](https://github.com/quay/quay/commit/5805b65e701ecefa2c10cb189d927a9ce0a83f2c): bump setuptools from 68.2.2 to 71.1.0 ([#3075](https://github.com/quay/quay/issues/3075))
### [Redhat-3.11] Chore
- [bd04b8bcc](https://github.com/quay/quay/commit/bd04b8bcc2c4965d33fb0f81d94bf58d040828e0): change docker-compose to 'docker compose' ([#3116](https://github.com/quay/quay/issues/3116))
### [Redhat-3.11] Deps
- [c0714be11](https://github.com/quay/quay/commit/c0714be111804dceb2f53e3d34e791de05571ee5): bump PyMySQL version (PROJQUAY-7251) ([#3115](https://github.com/quay/quay/issues/3115))

<a name="v3.11.3"></a>
## [v3.11.3] - 2024-07-19

<a name="v3.11.2"></a>
## [v3.11.2] - 2024-07-02
### Api
- [439784d60](https://github.com/quay/quay/commit/439784d60d4644b6072c053abf12df4266408a7a): adding endpoints to FEATURE_SUPERUSERS_FULL_ACCESS (PROJQUAY-7307) ([#2941](https://github.com/quay/quay/issues/2941))
### [Redhat-3.11] Chore
- [7d94ff015](https://github.com/quay/quay/commit/7d94ff015eed8dc03cbd935a6668d1e985ec893c): Update alembic migration script to support sqlite db (PROJQUAY-7314) ([#2947](https://github.com/quay/quay/issues/2947))
- [ae76d6f33](https://github.com/quay/quay/commit/ae76d6f33596195598351356258ca18c70768968): remove unused jwt image ([#2948](https://github.com/quay/quay/issues/2948))

<a name="v3.11.1"></a>
## [v3.11.1] - 2024-05-16
### Cherrypick
- [01e3bcce7](https://github.com/quay/quay/commit/01e3bcce7b93d0352701028c4b19c4a56945d1ac): merging f24176 from master (PROJQUAY-7033) ([#2801](https://github.com/quay/quay/issues/2801))
### [Redhat-3.11] Nginx
- [c56638f2f](https://github.com/quay/quay/commit/c56638f2fa5701367da698e014f9e4f873298775): add rule to route /updateuser to old ui (PROJQUAY-6722) ([#2747](https://github.com/quay/quay/issues/2747))
### [Redhat-3.11] Oidc
- [025945c04](https://github.com/quay/quay/commit/025945c0439e120130be62ff6042d5713e6ae1eb): ask for group object id for azure oauth login (PROJQUAY-6917) ([#2837](https://github.com/quay/quay/issues/2837))
### [Redhat-3.11] Teamsync
- [e035b73b1](https://github.com/quay/quay/commit/e035b73b194802455e50a6ba9f3f5823ffb0c620): run team sync worker for teams synced via ldap or keystone (PROJQUAY-6762) ([#2852](https://github.com/quay/quay/issues/2852))
### [Redhat-3.11] Ui
- [409c68dbb](https://github.com/quay/quay/commit/409c68dbba0ceba9be6a55d3c7de229d59ce1028): send recovery email option in superusers panel (PROJQUAY-7195) ([#2880](https://github.com/quay/quay/issues/2880))
- [234bab2bc](https://github.com/quay/quay/commit/234bab2bc8e5551dd136ef9df829eea9986602b7): disable invited tab when team is synced (PROJQUAY-6831) ([#2845](https://github.com/quay/quay/issues/2845))
- [6672861ca](https://github.com/quay/quay/commit/6672861ca49ee7b6103116daa497f52a29596405): fixing failing cypress test (PROJQUAY-7106) ([#2844](https://github.com/quay/quay/issues/2844))
- [9f2eacc97](https://github.com/quay/quay/commit/9f2eacc97f440681c0071bbba944113a31e40b99): Add human readable autoprune policy method type (PROJQUAY-6918) ([#2784](https://github.com/quay/quay/issues/2784))
- [b70ab7fc7](https://github.com/quay/quay/commit/b70ab7fc7698f67eb6a10173497878d149b761a1): non org admins cannot remove team sync (PROJQUAY-6924) ([#2795](https://github.com/quay/quay/issues/2795))
- [e4889c00b](https://github.com/quay/quay/commit/e4889c00b61a66fd30ac6ad6dd9a560d81b80e46): dont show username password signin when auth_type is oidc (PROJQUAY-6740) ([#2780](https://github.com/quay/quay/issues/2780))

<a name="v3.11.0"></a>
## [v3.11.0] - 2024-03-19
### Api
- [46d1322ca](https://github.com/quay/quay/commit/46d1322ca7579f5080ed2af3b0b25a43ed123676): Return layer compressed size with manifest request (PROJQUAY-6616) ([#2627](https://github.com/quay/quay/issues/2627))
- [aaba7539b](https://github.com/quay/quay/commit/aaba7539b9bd180d9c80e9d71c4d7e4b1780b8f7): adding nickname decorator to autoprune policy endpoints (PROJQUAY-6483) ([#2524](https://github.com/quay/quay/issues/2524))
- [9c89e843f](https://github.com/quay/quay/commit/9c89e843f3b8801b7da1a6eb2d3523a7731a9eac): add caching for get_repository method (PROJQUAY-6472) ([#2515](https://github.com/quay/quay/issues/2515))
- [21e502f86](https://github.com/quay/quay/commit/21e502f86e55ee068d57e825679464790b077017): graceful error handling for robot acct already exists (PROJQUAY-6261) ([#2436](https://github.com/quay/quay/issues/2436))
### Autoprune
- [236e2fe4f](https://github.com/quay/quay/commit/236e2fe4fd50ef9b3c71c7221b8cc236192d87cf): adding audit logs to namespace autoprune policy API (PROJQUAY-6229) ([#2431](https://github.com/quay/quay/issues/2431))
- [7e7dfc919](https://github.com/quay/quay/commit/7e7dfc919ea9817127b71583f4c36a3f4abeadfe): validating input to autoprune policy (PROJQUAY-6230) ([#2430](https://github.com/quay/quay/issues/2430))
### Backend
- [74fd23d7d](https://github.com/quay/quay/commit/74fd23d7d30e3eb64eb752eac3d1581031433060): Syncing teams with OIDC group (PROJQUAY-6290) ([#2693](https://github.com/quay/quay/issues/2693))
### Billing
- [2a4ac0930](https://github.com/quay/quay/commit/2a4ac0930608f6d64bbf55b595736da2518a4bea): marketplace UI (PROJQUAY-6551) ([#2595](https://github.com/quay/quay/issues/2595))
- [0b6b1598d](https://github.com/quay/quay/commit/0b6b1598de5590ed6eb9c8e24a9aef3045e50a54): apply free trial to stripe checkout sessions (PROJQUAY-6405) ([#2491](https://github.com/quay/quay/issues/2491))
### Build(Deps)
- [e82564773](https://github.com/quay/quay/commit/e825647733fe8d9e47c78be554d2a5cdb3115673): bump github.com/aws/aws-sdk-go from 1.45.24 to 1.50.20 in /config-tool ([#2690](https://github.com/quay/quay/issues/2690))
- [116f19b17](https://github.com/quay/quay/commit/116f19b17726866f8bccfd60efdcb0c9bd510185): bump cryptography from 41.0.4 to 41.0.6 ([#2514](https://github.com/quay/quay/issues/2514))
- [0ea33dc30](https://github.com/quay/quay/commit/0ea33dc303162d3bd7ba145a752e343190615701): bump github.com/spf13/cobra from 1.7.0 to 1.8.0 in /config-tool ([#2455](https://github.com/quay/quay/issues/2455))
- [4a1e44f95](https://github.com/quay/quay/commit/4a1e44f95d5291b76b55c0552477948c654e570f): bump oslo-i18n from 3.25.1 to 6.2.0 ([#2501](https://github.com/quay/quay/issues/2501))
- [2f8efdaa8](https://github.com/quay/quay/commit/2f8efdaa8ef428a716eec3a42c9f289129ec34d1): bump websocket-client from 0.57.0 to 1.7.0 ([#2525](https://github.com/quay/quay/issues/2525))
- [da2ffe762](https://github.com/quay/quay/commit/da2ffe762f82e81c35660f9873ccee4a753e7410): bump github.com/minio/minio-go/v7 from 7.0.63 to 7.0.66 in /config-tool ([#2563](https://github.com/quay/quay/issues/2563))
- [f5a5e4e41](https://github.com/quay/quay/commit/f5a5e4e41f15085cdd3addddea35cffd4f225f4e): bump axios from 1.4.0 to 1.6.5 in /web ([#2589](https://github.com/quay/quay/issues/2589))
- [f5c78c5ab](https://github.com/quay/quay/commit/f5c78c5ab1f0f32fbbcf2010f356bd84fb62d443): bump jinja2 from 3.1.2 to 3.1.3 ([#2600](https://github.com/quay/quay/issues/2600))
### Build(Deps-Dev)
- [746e37274](https://github.com/quay/quay/commit/746e372741ce5b90f861a0eb9f07e5c391a3314a): bump dotenv-webpack from 7.1.0 to 8.0.1 in /web ([#2255](https://github.com/quay/quay/issues/2255))
- [5e1a54a58](https://github.com/quay/quay/commit/5e1a54a585b19d39248a04d5136eb46c796e9064): bump browserify-sign from 4.2.1 to 4.2.2 in /web ([#2439](https://github.com/quay/quay/issues/2439))
- [52275a3d8](https://github.com/quay/quay/commit/52275a3d82f23cbde878b69e54af91a414ef4163): bump eslint from 8.49.0 to 8.56.0 in /web ([#2566](https://github.com/quay/quay/issues/2566))
### Cache
- [be4edd02a](https://github.com/quay/quay/commit/be4edd02a3b39c0c8c84660a5e5e15aae79fa330): add caching for manifest requests (PROJQUAY-6482) ([#2522](https://github.com/quay/quay/issues/2522))
- [a7737722f](https://github.com/quay/quay/commit/a7737722fcb335180ec01812d9b3fa472bda3deb): adding caching on look_up repository (PROJQUAY-6472) ([#2521](https://github.com/quay/quay/issues/2521))
### Cdn
- [93c816b2b](https://github.com/quay/quay/commit/93c816b2b78881d3aa5ae797e6771d075a3bda30): add namespace and username to CDN redirect for usage calculation (PROJQUAY-5939) ([#2616](https://github.com/quay/quay/issues/2616))
### Chore
- [b23a22822](https://github.com/quay/quay/commit/b23a2282259317723fd85623871516604a5b5c3b): update local development clair to 4.7.2 ([#2692](https://github.com/quay/quay/issues/2692))
- [80c184f16](https://github.com/quay/quay/commit/80c184f168103046b8a2bfab1597ae53a1fbaa8f): extend market place subscription enddate (chore) ([#2663](https://github.com/quay/quay/issues/2663))
- [6d5e6293e](https://github.com/quay/quay/commit/6d5e6293e32202967720078206da0a417419ad06): use oci_model directly without proxy object ([#2618](https://github.com/quay/quay/issues/2618))
- [88168d087](https://github.com/quay/quay/commit/88168d0878b98d9f1ac1b3896877435a2624b515): adding debug logging for repository_lookup cache key(PROJQUAY-6472) ([#2610](https://github.com/quay/quay/issues/2610))
### Chore: Amd64 Nightly
- [84ac7f208](https://github.com/quay/quay/commit/84ac7f208985a9bef2da1c9057cb6370bc512ca9): add libpq-dev to fix issue while installing psycopg2 ([#2642](https://github.com/quay/quay/issues/2642))
### Configtool
- [94735bcfb](https://github.com/quay/quay/commit/94735bcfbd8ec9613eca0b0b643c44e35bf347cf): Adding validation for IBM Cloud Storage (PROJQUAY-6549) ([#2568](https://github.com/quay/quay/issues/2568))
### Database
- [9621d4efe](https://github.com/quay/quay/commit/9621d4efe356f1c7f9bc072c4d5df3d0af65027c): use psycopg2 instead of psycopg2-binary (PROJQUAY-6453) ([#2511](https://github.com/quay/quay/issues/2511))
### Deploy
- [bb0a63322](https://github.com/quay/quay/commit/bb0a63322fc9cba12ab9b9eccb5d883e30b7db60): update main deployment to add regitry worker count (PROJQUAY-6456) ([#2546](https://github.com/quay/quay/issues/2546))
- [aab56e439](https://github.com/quay/quay/commit/aab56e43977a3d45e314b7386e89e8261289c1b7): fix health check endpoint for quay deployment (PROJQUAY-6456) ([#2544](https://github.com/quay/quay/issues/2544))
- [248ea7719](https://github.com/quay/quay/commit/248ea77190cbbf2e604a27b8f123fed2bdd5885d): update deploy template add proxy port (PROJQUAY-6456) ([#2539](https://github.com/quay/quay/issues/2539))
- [2410c7a99](https://github.com/quay/quay/commit/2410c7a99c9d9731df05c889406db80bbe144544): add web worker count to deployment (PROJQUAY-6453) ([#2520](https://github.com/quay/quay/issues/2520))
- [7284542f1](https://github.com/quay/quay/commit/7284542f16eb3735bb2228fd7d0a7e15a3061f20): add DB pooling to py3 template (PROJQUAY-5550) ([#2474](https://github.com/quay/quay/issues/2474))
- [3f39a0fc6](https://github.com/quay/quay/commit/3f39a0fc6fffd0d3e279a10f99d56f77eabb6d18): Add connection pooling env variable (PROJQUAY-5550) ([#2472](https://github.com/quay/quay/issues/2472))
### Endpoints
- [827ca13aa](https://github.com/quay/quay/commit/827ca13aa01c130af0137a8272a5b92e7a144254): add error handler for RequestRedirect (PROJQUAY-6724) ([#2710](https://github.com/quay/quay/issues/2710))
### Feat
- [98811f539](https://github.com/quay/quay/commit/98811f539731b80c6d2de9a55011674d9225fd3e): Add auto-prune policy at repository level (PROJQUAY-6354) ([#2691](https://github.com/quay/quay/issues/2691))
### Federationuser(Ldap)
- [2c24975db](https://github.com/quay/quay/commit/2c24975dbb5ef7c2471863fb2d50918342ab9aa3): fixing keepalive settings for LDAP connections (PROJQUAY-5137) ([#2440](https://github.com/quay/quay/issues/2440))
### Fix
- [a8381d45d](https://github.com/quay/quay/commit/a8381d45d3932451269061ff02b35f0748b0fe5d): pull-through should tolerate missing tag (PROJQUAY-4849) ([#2598](https://github.com/quay/quay/issues/2598))
### Logs
- [e8ff33e72](https://github.com/quay/quay/commit/e8ff33e728eef4f70ceb2834c3431dca0139b09c): add failure logging for login, push, pull and delete events (PROJQUAY-5411) ([#1903](https://github.com/quay/quay/issues/1903))
### Manifest
- [0b3d35b71](https://github.com/quay/quay/commit/0b3d35b71d5a28a5d6c6e0c5dc5c249007dcfd31): support empty config for artifacts (PROJQUAY-6658) ([#2647](https://github.com/quay/quay/issues/2647))
### Marketplace
- [2ab7dc29f](https://github.com/quay/quay/commit/2ab7dc29f46c1b24deea5283a784e9ad9072b6fc): add support for quantity from subscriptions api (PROJQUAY-6551) ([#2633](https://github.com/quay/quay/issues/2633))
- [54bc56d5b](https://github.com/quay/quay/commit/54bc56d5bee2837b000a2ac22dbdd3839eb7103f): return array of valid subscriptions when looking up subscription (PROJQUAY-6551) ([#2613](https://github.com/quay/quay/issues/2613))
- [26451766a](https://github.com/quay/quay/commit/26451766ad5f49aa70d5900e6a42ab69e20921c4): make sure customer id from api is returned as an int (PROJQUAY-233) ([#2590](https://github.com/quay/quay/issues/2590))
- [1c893baba](https://github.com/quay/quay/commit/1c893baba533bb5853c220e0b9cf6ba56a9faa63): update reconciliationworker to use webCustomerId instead of ebsAccountNumber (PROJQUAY-233) ([#2582](https://github.com/quay/quay/issues/2582))
- [79723f1ce](https://github.com/quay/quay/commit/79723f1ce3725625ddc8a54351b50e5239ef1e56): add exception handling for reconciler (PROJQUAY-233) ([#2560](https://github.com/quay/quay/issues/2560))
- [1bf3f4482](https://github.com/quay/quay/commit/1bf3f44820da011a41cf53db16b9b67901588e02): update user ebs number lookup to find personal account numbers (PROJQUAY-233) ([#2545](https://github.com/quay/quay/issues/2545))
- [4c2433413](https://github.com/quay/quay/commit/4c2433413c7a567bba5a23baae761652bc0d549a): add logging for user api (PROJQUAY-233) ([#2513](https://github.com/quay/quay/issues/2513))
- [3aa212132](https://github.com/quay/quay/commit/3aa2121326b07e10dc46a98e4f33a6529bf83713): return None if subscription api times out (PROJQUAY-5363) ([#2437](https://github.com/quay/quay/issues/2437))
### Oci
- [8895caf97](https://github.com/quay/quay/commit/8895caf97ba6e06c885b222010c7159594645ab3): remove platform requirement for image index (PROJQUAY-6658) ([#2657](https://github.com/quay/quay/issues/2657))
### Oidc
- [3446d5630](https://github.com/quay/quay/commit/3446d5630b638f31335bca5d245f06277f2aa4b3): display error msg when signing in via username password (PROJQUAY-6740) ([#2714](https://github.com/quay/quay/issues/2714))
### Quayio
- [161a4717d](https://github.com/quay/quay/commit/161a4717d28f3da547be2eb605f02823f8233d1b): Remove cpu limits (PROJQUAY-6440) ([#2503](https://github.com/quay/quay/issues/2503))
### Quota
- [29258ae0c](https://github.com/quay/quay/commit/29258ae0c7b1ca0db9777042129ee5ac3e5532fb): removing repo size from quota verification (PROJQUAY-6637) ([#2704](https://github.com/quay/quay/issues/2704))
### Registry
- [e91b9e454](https://github.com/quay/quay/commit/e91b9e4543a7fc75abb3cf4bc17cf0a73ec748f0): allow pushing manifests with artifactType and subject fields (PROJQUAY-6673) ([#2659](https://github.com/quay/quay/issues/2659))
### Revert "Api
- [6fc77823d](https://github.com/quay/quay/commit/6fc77823da976fc5a73771e81684dd73a3dd6002): add caching for get_repository method (PROJQUAY-6472)" ([#2517](https://github.com/quay/quay/issues/2517))
### Secscan
- [1fa6ed5df](https://github.com/quay/quay/commit/1fa6ed5dfd1ac194eb01015c3b5a1b923677c545): enable gc for manifests by default (PROJQUAY-4126) ([#2485](https://github.com/quay/quay/issues/2485))
### Sso
- [3e6384e64](https://github.com/quay/quay/commit/3e6384e6424cfa5b1873b84fc52793049ba64981): adding error log for export compliance (PROJQUAY-6486) ([#2540](https://github.com/quay/quay/issues/2540))
### Storage
- [e243d233f](https://github.com/quay/quay/commit/e243d233f19c418e3d3d3804d05b787d79f68ba7): Fix big layer uploads for Ceph/RADOS driver (PROJQUAY-6586) ([#2601](https://github.com/quay/quay/issues/2601))
- [9f0e60e46](https://github.com/quay/quay/commit/9f0e60e46851311ae0c53e74c68ebe7cdbd04daf): adding IBM COS storage option (PROJQUAY-2679) ([#2470](https://github.com/quay/quay/issues/2470))
- [ad0d979c4](https://github.com/quay/quay/commit/ad0d979c488372fec004f5531a83c48954a5d74a): pass S3 region to S3Storage init (PROJQUAY-6375) ([#2459](https://github.com/quay/quay/issues/2459))
### Sts
- [233c12884](https://github.com/quay/quay/commit/233c1288496d360c8f4416d36ecebd63ab0ef4ea): Add STS support for S3 (PROJQUAY-6362) ([#2632](https://github.com/quay/quay/issues/2632))
### Task
- [e6bf6392a](https://github.com/quay/quay/commit/e6bf6392aab2c492f1e16fb55ad4e35b89108a89): Upgrade Quay nginx (PROJQUAY-6685) ([#2674](https://github.com/quay/quay/issues/2674))
### Ui
- [b6c6f00c3](https://github.com/quay/quay/commit/b6c6f00c3b024547b15d72bac0aba6914ce7e4db): fix bug in usage logs description (PROJQUAY-6755) ([#2711](https://github.com/quay/quay/issues/2711))
- [5e3381a42](https://github.com/quay/quay/commit/5e3381a425e95ab44853164373a7a78b3fa61eb0): add usage log table (PROJQUAY-6702) ([#2695](https://github.com/quay/quay/issues/2695))
- [4cb0a5748](https://github.com/quay/quay/commit/4cb0a57488f49f5eea01baa346c425963df4f22d): ui and initial scaffolding for OIDC auth (PROJQUAY-6298) ([#2646](https://github.com/quay/quay/issues/2646))
- [0c03e6af6](https://github.com/quay/quay/commit/0c03e6af6b2ea34049ae1bd9d7cf9b32a9d5921d): add chart for usage logs (PROJQUAY-6701) ([#2681](https://github.com/quay/quay/issues/2681))
- [b641538ba](https://github.com/quay/quay/commit/b641538badb60742dece91f52eca70519452fc76): removing repo settings and build UI feature flags (PROJQUAY-6617) ([#2680](https://github.com/quay/quay/issues/2680))
- [ca78dddfc](https://github.com/quay/quay/commit/ca78dddfc6ab09a6dcbbc0a560801e6737898ac8): add width and height for logo (PROJQUAY-5460) ([#2683](https://github.com/quay/quay/issues/2683))
- [00d983bf4](https://github.com/quay/quay/commit/00d983bf4bc09fb4d5522622e60f6d301ce002bc): view builds logs (PROJQUAY-6296) ([#2679](https://github.com/quay/quay/issues/2679))
- [426e1a946](https://github.com/quay/quay/commit/426e1a946d31cf7a35fb37c088c035fef3da2b4a): add overview to plugin (PROJQUAY-5460) ([#2682](https://github.com/quay/quay/issues/2682))
- [417e66ee7](https://github.com/quay/quay/commit/417e66ee76d0837ed442e93850110b2c8b5a1289): run builds (PROJQUAY-6297) ([#2636](https://github.com/quay/quay/issues/2636))
- [f312efbce](https://github.com/quay/quay/commit/f312efbce20d94061eef88f4ddd87ca4c3e3671d): fixing build trigger test (PROJQUAY-6695) ([#2677](https://github.com/quay/quay/issues/2677))
- [19f2bb81d](https://github.com/quay/quay/commit/19f2bb81d71698a729535496e2bb262c7554ad7d): add breadcrumbs for overview (PROJQUAY-5460) ([#2676](https://github.com/quay/quay/issues/2676))
- [696c35a8a](https://github.com/quay/quay/commit/696c35a8ae7ad5b46f41eb5e0a26229f10660457): fix docker and podman login command for windows (PROJQUAY-6648) ([#2644](https://github.com/quay/quay/issues/2644))
- [5f4c15beb](https://github.com/quay/quay/commit/5f4c15bebd2722e5ff4c76b78301bfa2f8184d3d): add export button for usage logs (PROJQUAY-6420) ([#2492](https://github.com/quay/quay/issues/2492))
- [5c44cc483](https://github.com/quay/quay/commit/5c44cc483f18a012c81197867c60b963b40c0c1e): add section for RH subscriptions under billing settings (PROJQUAY-5363) ([#2656](https://github.com/quay/quay/issues/2656))
- [df73b6e9e](https://github.com/quay/quay/commit/df73b6e9e1ed8f6404b02d2254d81944d08ffc7d): updating references to status.redhat.com (PROJQUAY-6654) ([#2645](https://github.com/quay/quay/issues/2645))
- [0981ce15a](https://github.com/quay/quay/commit/0981ce15a203b043ffac236d9adaf442bd81d496): fix scrollbars and various layout issues (PROJQUAY-6619) ([#2629](https://github.com/quay/quay/issues/2629))
- [7ba3a3d98](https://github.com/quay/quay/commit/7ba3a3d98887bb5034b033ccf1d23c6f731660c2): adjusting size of avatar (PROJQUAY-6676) ([#2660](https://github.com/quay/quay/issues/2660))
- [eec2c0fc5](https://github.com/quay/quay/commit/eec2c0fc5e95ebfed3c9ce2a424db84d8c342aa0): fixing tag list reset when rendering manifest lists (PROJQUAY-5793) ([#2643](https://github.com/quay/quay/issues/2643))
- [03b7fec21](https://github.com/quay/quay/commit/03b7fec2116854f89272f3103b1699bb59577e17): implementing github and gitlab build triggers (PROJQUAY-6585) ([#2614](https://github.com/quay/quay/issues/2614))
- [40bcd1f14](https://github.com/quay/quay/commit/40bcd1f141dd4141a4ecbb3cb21282053a678203): allow for regular expressions to be used in search (PROJQUAY-6597) ([#2611](https://github.com/quay/quay/issues/2611))
- [7cec2f669](https://github.com/quay/quay/commit/7cec2f66975370d5869f15f7ec67cd433a2a9244): implementing creation of custom git trigger (PROJQUAY-6299) ([#2599](https://github.com/quay/quay/issues/2599))
- [27cceb1bb](https://github.com/quay/quay/commit/27cceb1bb4b74a3f4e2a827fdfc347eebd5728ea): adding build trigger table (PROJQUAY-6295) ([#2570](https://github.com/quay/quay/issues/2570))
- [7357e317d](https://github.com/quay/quay/commit/7357e317d6951c01d0ee6ff24c0c6c29e6501eb5): adding build avatar image size (PROJQUAY-6575) ([#2580](https://github.com/quay/quay/issues/2580))
- [2a22ed09c](https://github.com/quay/quay/commit/2a22ed09c600b9d89d54ce7d6f535402414ac826): add dark mode to see Quay in a new light or lack thereof (PROJQUAY-6570) ([#2575](https://github.com/quay/quay/issues/2575))
- [77d6ad741](https://github.com/quay/quay/commit/77d6ad741b78d483c371ab1ec31b3a66b04f72b5): breadcrumbs fix when org and repo names are identical (PROJQUAY-6504) ([#2569](https://github.com/quay/quay/issues/2569))
- [6f365ed74](https://github.com/quay/quay/commit/6f365ed745b69030f159fe4c4c10ee8a4ff92aad): updating logo for quay.io (PROJQUAY-6531) ([#2559](https://github.com/quay/quay/issues/2559))
- [9b43b4752](https://github.com/quay/quay/commit/9b43b4752f73e13fc960c8c8d83c2bf4832da5b7): Prevent switch to beta UI toggle from rendering if user is anonymous (PROJQUAY-6526) ([#2558](https://github.com/quay/quay/issues/2558))
- [4f0c8db10](https://github.com/quay/quay/commit/4f0c8db1055b66712270c0751f88ceaeecddcb2c): show UI toogle to all users in quay.io (PROJQUAY-6505) ([#2553](https://github.com/quay/quay/issues/2553))
- [ac221a601](https://github.com/quay/quay/commit/ac221a601d300561a010b718e9cf133f48dbda98): implementing build history page (PROJQUAY-6293) ([#2523](https://github.com/quay/quay/issues/2523))
- [e6d357810](https://github.com/quay/quay/commit/e6d35781063b5393bb13edf6ce9fe2aa56ff80f6): updates Quay.io documentation redirect link (PROJQUAY-6473) ([#2516](https://github.com/quay/quay/issues/2516))
- [03490a061](https://github.com/quay/quay/commit/03490a0614ca0948a421251a1735fa46075de776): fix broken update of repo description (PROJQUAY-6243) ([#2554](https://github.com/quay/quay/issues/2554))
- [a9eaa380f](https://github.com/quay/quay/commit/a9eaa380f1797c7303c34c0d51675134d095eb8e): add breadcrumbs for teams page (PROJQUAY-6442) ([#2504](https://github.com/quay/quay/issues/2504))
- [a7b448c63](https://github.com/quay/quay/commit/a7b448c6300922ac43baca3f3f9ffe07dcf7c310): following capitalisation guidelines in the new ui   (PROJQUAY-6247) ([#2488](https://github.com/quay/quay/issues/2488))
- [29acc8da5](https://github.com/quay/quay/commit/29acc8da5e0cba24e70d5c5594fd324e0e7952c9): Allow adding user from create team wizard (PROJQUAY-6336) ([#2468](https://github.com/quay/quay/issues/2468))
- [0c08bfffa](https://github.com/quay/quay/commit/0c08bfffa242c56c44220e4ff8fd2b5f8f97b7c0): display manifest list size range (PROJQUAY-6393) ([#2469](https://github.com/quay/quay/issues/2469))
- [d860e40b3](https://github.com/quay/quay/commit/d860e40b3d1fd841c768567db3bc4e52dcfb4a3b): breadcrumbs on new ui (PROJQUAY-5452) ([#1893](https://github.com/quay/quay/issues/1893))
- [94ca5b31c](https://github.com/quay/quay/commit/94ca5b31c67a8512623792fdf14a05678f20b1d5): fix tab visibility for teams and membership (PROJQUAY-6333) ([#2451](https://github.com/quay/quay/issues/2451))
- [e2d25699d](https://github.com/quay/quay/commit/e2d25699d87237361a1c990f112c3c5c3f2c781a): fix search for bulk delete default permission modal (PROJQUAY-6369) ([#2464](https://github.com/quay/quay/issues/2464))
- [ccb3658a9](https://github.com/quay/quay/commit/ccb3658a90ac66a285f380e1ce738e97dd7bc3d3): allow current day to be selected for tag expiration (PROJQUAY-6262) ([#2448](https://github.com/quay/quay/issues/2448))
- [0b06da023](https://github.com/quay/quay/commit/0b06da023a3e16fcf1ba404a9eb4c970066c246a): Add form for repository state (PROJQUAY-5715) ([#2449](https://github.com/quay/quay/issues/2449))
- [7c0cc50a5](https://github.com/quay/quay/commit/7c0cc50a59845700cd08407f79157984c60cc5a0): Add landing page for quay.io (PROJQUAY-5460) ([#2264](https://github.com/quay/quay/issues/2264))
### User(Robots)
- [0dfa72d03](https://github.com/quay/quay/commit/0dfa72d03607142ebf1e7acb398ac32c9019a717): disallow robot login and create 2nd (PROJQUAY-5968) ([#2483](https://github.com/quay/quay/issues/2483))
### [Redhat-3.11] Autoprune
- [d084d6b88](https://github.com/quay/quay/commit/d084d6b882fa0b1b84968b4ac563fd687bc88b76): add alembic script to remove unique constraint on index (PROJQUAY-6782) ([#2732](https://github.com/quay/quay/issues/2732))
### [Redhat-3.11] Feat(Oidc)
- [d2ee37f07](https://github.com/quay/quay/commit/d2ee37f074fa8836cba4ab8f61d38db59e6c893a): add OIDC_DISABLE_USER_ENDPOINT parameter (PROJQUAY-6908) ([#2774](https://github.com/quay/quay/issues/2774))
### [Redhat-3.11] Oidc
- [d6d495d2e](https://github.com/quay/quay/commit/d6d495d2ebcf3c4b21071c04020c91f7d8e82522): allows users to login via cli (PROJQUAY-6873) ([#2771](https://github.com/quay/quay/issues/2771))
- [be53ca4c7](https://github.com/quay/quay/commit/be53ca4c75911927489b5ad17c09750d72bb88a0): use federated login service to sync quay teams (PROJQUAY-6741) ([#2726](https://github.com/quay/quay/issues/2726))
### [Redhat-3.11] Storage
- [6722a23dd](https://github.com/quay/quay/commit/6722a23dd23849fe35f3c28d3aec70776c473352): Increase GCP timeout (PROJQUAY-6819) ([#2745](https://github.com/quay/quay/issues/2745))
### [Redhat-3.11] Ui
- [540ed54ae](https://github.com/quay/quay/commit/540ed54ae691f90edd27ca5b3f7f2dfd4f8c5900): rename directory sync to team sync (PROJQUAY-6880) ([#2753](https://github.com/quay/quay/issues/2753))
- [a2bb47e4d](https://github.com/quay/quay/commit/a2bb47e4d9d92c1035d8e6a5539a1c3bdc8ae17f): updating nginx routing rule for userfiles (PROJQUAY-6841) ([#2744](https://github.com/quay/quay/issues/2744))
- [2cd0dcb01](https://github.com/quay/quay/commit/2cd0dcb0180986180ec642b4be3d5d719c265d7b): show delete option for robot accounts when team is synced with external group (PROJQUAY-6828) ([#2738](https://github.com/quay/quay/issues/2738))
- [85216682c](https://github.com/quay/quay/commit/85216682c75041e8ab79f2980943ec401f3aa337): show repository autoprune tab only for repo write permission (PROJQUAY-6780) ([#2733](https://github.com/quay/quay/issues/2733))
- [5286c33f8](https://github.com/quay/quay/commit/5286c33f8c971c691567d4b46df2c38673eb1d6d): add description for log kind autoprune policy (PROJQUAY-6781) ([#2734](https://github.com/quay/quay/issues/2734))
- [079484cd0](https://github.com/quay/quay/commit/079484cd004c92df200f8e9718bfe2e53cfcdb30): not displaying build tab when repo is mirror or readonly (PROJQUAY-6827) ([#2731](https://github.com/quay/quay/issues/2731))

<a name="v3.10.28"></a>
## [v3.10.28] - 2026-11-06
### Fix
- [7cf6c5d2e](https://github.com/quay/quay/commit/7cf6c5d2ea6658190abf6045f125292384ab96d6): specify site packages path for extra CA certificates ([#35](https://github.com/quay/quay/issues/35))
- [025ec91bc](https://github.com/quay/quay/commit/025ec91bcc8be776f5a3cd7f048c8f49a5473ebb): specify site packages path for extra CA certificates
### NO-ISSUE: Fix(Keyserver)
- [db2040f1c](https://github.com/quay/quay/commit/db2040f1cf2fccb413aa7a058bee8f5e673bce64): add validation to service key lifecycle operations
### [Redhat-3.10] NO-ISSUE: Chore(Containerfile)
- [fe1a9c208](https://github.com/quay/quay/commit/fe1a9c2081b4dd743c6b42368b2cbc99f568f5c6): align Containerfile.art with 3.14/3.15 standards ([#7706](https://github.com/quay/quay/issues/7706))
### [Redhat-3.10] PROJQUAY-13346: Fix(Cve)
- [ee74c0644](https://github.com/quay/quay/commit/ee74c0644ad749e808b90c6c7e09b834223bfdad): bump source-map-js for CVE-2026-93749 ([#7830](https://github.com/quay/quay/issues/7830))
### [Redhat-3.10] PROJQUAY-13432: Fix(Deps)
- [83e7d3c2f](https://github.com/quay/quay/commit/83e7d3c2f6867580058727ba2ffee228c04073c0): bump pypdf, urllib3 and other CVE pins ([#7618](https://github.com/quay/quay/issues/7618))
### [Redhat-3.10] PROJQUAY-13449: Fix(Cve)
- [92e98e345](https://github.com/quay/quay/commit/92e98e3454529cadf9126529ddd755fee72282b5): CVE-2026-101918 - PyJWT ([#7603](https://github.com/quay/quay/issues/7603))
### [Redhat-3.10] PROJQUAY-13524: Fix(Cve)
- [0777d2a70](https://github.com/quay/quay/commit/0777d2a702f91240a07105a109b671fb23081dc7): bump proxy-addr to 2.0.8 ([#7938](https://github.com/quay/quay/issues/7938))
### [Redhat-3.10] PROJQUAY-13540: Fix(Deps)
- [56da3469f](https://github.com/quay/quay/commit/56da3469faad04654cb28318d658727d831523b1): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7633](https://github.com/quay/quay/issues/7633))
### [Redhat-3.10] PROJQUAY-13572: Fix(Deps)
- [3b794b888](https://github.com/quay/quay/commit/3b794b888f70fbb79a77e2e2e18fda2e29cda157): bump click to 8.3.3 ([#7658](https://github.com/quay/quay/issues/7658))
### [Redhat-3.10] PROJQUAY-13748
- [1f6ddc29b](https://github.com/quay/quay/commit/1f6ddc29b0dda9ec088799c27670d0070803c79c): Fix for quay onboarding issue ([#7694](https://github.com/quay/quay/issues/7694))
### [Redhat-3.10] PROJQUAY-13829: Fix(Cve)
- [0241054b6](https://github.com/quay/quay/commit/0241054b650a22b3e6d2e699368ed7a72082d074): CVE-2026-112390 - bump pillow ([#7890](https://github.com/quay/quay/issues/7890))
### [Redhat-3.10] PROJQUAY-14097: Fix(Deps)
- [5f9b0cbc0](https://github.com/quay/quay/commit/5f9b0cbc06b7f9d80d3cc42adf29b2f0d35105e3): bump oauthlib to v4.0.0 ([#7926](https://github.com/quay/quay/issues/7926))
### Pull Requests
- Merge pull request [#50](https://github.com/quay/quay/issues/50) from Marcusk19/rosella-redhat-3.10


<a name="v3.10.27"></a>
## [v3.10.27] - 2026-10-08
### PROJQUAY-12875: Fix(Cve)
- [06e4352a9](https://github.com/quay/quay/commit/06e4352a988c26ec3a3df46546c31b33a33795d4): bump lxml to 6.1.3 for CVE-2026-49825 ([#7295](https://github.com/quay/quay/issues/7295))
### PROJQUAY-54770: Fix(Cve)
- [aa2c74dce](https://github.com/quay/quay/commit/aa2c74dcefacc977d62a106dd0f5d22e69d6ff46): CVE-2026-54770 - bump WebOb ([#7590](https://github.com/quay/quay/issues/7590))
### [Redhat-3.10] PROJQUAY-12894: Fix(Cve): CVE-2026-59879
- [368a59f2d](https://github.com/quay/quay/commit/368a59f2d08e8a3ad66d350a07a96562db25ab97): Bump immutable to 5.1.9 ([#7119](https://github.com/quay/quay/issues/7119))
### [Redhat-3.10] PROJQUAY-12991: Fix(Cve): CVE-2026-82417
- [420c80779](https://github.com/quay/quay/commit/420c80779baa7c7984c0b41480e439696f463255): Bump qs to 6.16.0 ([#7183](https://github.com/quay/quay/issues/7183))
### [Redhat-3.10] PROJQUAY-13195: Fix(Cve)
- [f298fc0a6](https://github.com/quay/quay/commit/f298fc0a6757ec8c26e54e076984a24cd55350c2): bump compression to 1.8.2 ([#7312](https://github.com/quay/quay/issues/7312))

<a name="v3.10.26"></a>
## [v3.10.26] - 2026-09-04
### [Redhat-3.10] NO-ISSUE: Fix(Ci)
- [bac17259b](https://github.com/quay/quay/commit/bac17259b0e382d21d111e409c02ca379f7fd865): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6787](https://github.com/quay/quay/issues/6787))
### [Redhat-3.10] PROJQUAY-12428: Fix(Api)
- [e50c7810e](https://github.com/quay/quay/commit/e50c7810e717550f692891e64d0b207a8785638c): hide robot account tokens from global readonly superusers ([#6863](https://github.com/quay/quay/issues/6863))
### [Redhat-3.10] PROJQUAY-12464: Fix(Cve)
- [23a3cbfed](https://github.com/quay/quay/commit/23a3cbfedad19271cb858161d1141ea8b88334f2): CVE-2026-69153 - postcss ([#6942](https://github.com/quay/quay/issues/6942))
### [Redhat-3.10] PROJQUAY-12470: Fix(Cve)
- [3c7393423](https://github.com/quay/quay/commit/3c7393423b0a0e58a10804cd50907416c676e6bc): CVE-2026-69152 - brace-expansion ([#6838](https://github.com/quay/quay/issues/6838))
### [Redhat-3.10] PROJQUAY-12477: Fix(Cve)
- [ccfb488e4](https://github.com/quay/quay/commit/ccfb488e430392a50b1df1eb983f55f59c4f0e48): CVE-2026-44705 - tmp ([#6869](https://github.com/quay/quay/issues/6869))
### [Redhat-3.10] PROJQUAY-12519: Deps
- [66a9cd792](https://github.com/quay/quay/commit/66a9cd792dc0dbc37a5db85576b4291b2be6c06f): Bump soupsieve to 2.8.4 ([#6883](https://github.com/quay/quay/issues/6883))
### [Redhat-3.10] PROJQUAY-12582: Fix(Cve)
- [55e39189d](https://github.com/quay/quay/commit/55e39189d866c4f4d7cb1b44761748e3b22d0e30): CVE-2026-73089 - bump browserslist ([#6963](https://github.com/quay/quay/issues/6963))
### [Redhat-3.10] PROJQUAY-12589: Fix(Cve)
- [4f3dc0dd0](https://github.com/quay/quay/commit/4f3dc0dd04dfb0ac5555fb91e05a2ec0349a69d4): CVE-2026-56852 - x/text bump ([#6852](https://github.com/quay/quay/issues/6852))
### [Redhat-3.10] PROJQUAY-12733: Fix(Cve)
- [846472842](https://github.com/quay/quay/commit/8464728427ff144a1d722ec52ac4416339f6181f): CVE-2026-67320 - bump axios to 1.19.0 ([#6926](https://github.com/quay/quay/issues/6926))
### [Redhat-3.10] PROJQUAY-12917: Fix(Cve)
- [01fa17b17](https://github.com/quay/quay/commit/01fa17b1775a7569e1871fb3371ace5f2fe3ade9): CVE-2026-84375 - Bump js-yaml to 3.15.2/4.3.2 ([#7066](https://github.com/quay/quay/issues/7066))

<a name="v3.10.25"></a>
## [v3.10.25] - 2026-08-05
### PROJQUAY-12120: Chore(Deps)
- [5b579c640](https://github.com/quay/quay/commit/5b579c640333f45cff8d99fdd2a15ec96b6667d5): override brace-expansion to address CVE-2026-13149 ([#6656](https://github.com/quay/quay/issues/6656))
### PROJQUAY-12213: Chore(Deps): Chore(Deps)
- [9ebee041b](https://github.com/quay/quay/commit/9ebee041b4566903f82e6877b68942bc18b6d8ff): override js-yaml to address CVE-2026-59869 ([#6679](https://github.com/quay/quay/issues/6679))
### PROJQUAY-12270: Chore(Deps)
- [1e347e934](https://github.com/quay/quay/commit/1e347e93431611512f2f130f56afca747a16954b): upgrade pyasn1 from 0.6.3 to 0.6.4 for CVE-2026-59885 ([#6609](https://github.com/quay/quay/issues/6609))
### PROJQUAY-12356: Fix(Mirroring)
- [038c50315](https://github.com/quay/quay/commit/038c50315e30c55e96ef84fce6241f81bb0737cc): prevent SSRF in repository sources ([#6718](https://github.com/quay/quay/issues/6718))
### [Redhat-3.10] PROJQUAY-12115: Fix(Cve)
- [d0ecd8c51](https://github.com/quay/quay/commit/d0ecd8c513df1cebee5f700fd0f615a07ec1d671): CVE-2026-45822 - decode-uri-component ([#6516](https://github.com/quay/quay/issues/6516))
### [Redhat-3.10] PROJQUAY-12337: Chore(Deps)
- [ae8e3de13](https://github.com/quay/quay/commit/ae8e3de1376e61eb52acbcc5252d8678d95535d2): Bump pillow to 12.3.0 ([#6626](https://github.com/quay/quay/issues/6626))

<a name="v3.10.24"></a>
## [v3.10.24] - 2026-07-08
### PROJQUAY-11708: Deps
- [f4dfd561c](https://github.com/quay/quay/commit/f4dfd561cdee3189d20eb799ba6c1d41a7c72cb4): Bump golang.org/x/net to version 0.55.0 ([#6343](https://github.com/quay/quay/issues/6343))
### [Redhat-3.10] PROJQUAY-10888: Fix(Proxy)
- [f3bae1950](https://github.com/quay/quay/commit/f3bae19502a135c62e5b77ad9f8dc12eb282eb54): prevent SSRF in proxy cache upstream registry configuration ([#6421](https://github.com/quay/quay/issues/6421))
### [Redhat-3.10] PROJQUAY-11712: Chore(Deps)
- [6cda50f3e](https://github.com/quay/quay/commit/6cda50f3edc434962ea12a045040b90328430e99): update go version to 1.25.0 ([#6310](https://github.com/quay/quay/issues/6310))
### [Redhat-3.10] PROJQUAY-11871: Fix(Cve)
- [fe81ea7d7](https://github.com/quay/quay/commit/fe81ea7d70b0126404ac9078e8d4212c1065c149): CVE-2026-12143 - form-data ([#6319](https://github.com/quay/quay/issues/6319))
### [Redhat-3.10] PROJQUAY-11961: Deps
- [1d58647d6](https://github.com/quay/quay/commit/1d58647d6c368e0b95356315989f2e4b8c42522a): bump sanitize-html to 2.17.5 ([#6369](https://github.com/quay/quay/issues/6369))

<a name="v3.10.23"></a>
## [v3.10.23] - 2026-06-26
### PROJQUAY-11613: Fix(Cve)
- [63231e9e7](https://github.com/quay/quay/commit/63231e9e7343c19648938b7b3726beb6749b8f02): CVE-2026-9277 - shell-quote ([#6189](https://github.com/quay/quay/issues/6189))
### [Redhat-3.10] Deps: Fix(Cve)
- [8b0ba7b35](https://github.com/quay/quay/commit/8b0ba7b35e67cd1b7d99e0fb941bd26739488fd0): CVE-2026-44432 - urllib3 (PROJQUAY-11592) ([#6136](https://github.com/quay/quay/issues/6136))
### [Redhat-3.10] Fix(Cve)
- [78fc25306](https://github.com/quay/quay/commit/78fc253069b3e81740bf3915e41c78f91757eeda): CVE-2026-48526 - PyJWT (PROJQUAY-11671) ([#6145](https://github.com/quay/quay/issues/6145))
### [Redhat-3.10] NO-ISSUE: Chore(Config-Tool)
- [36628ce28](https://github.com/quay/quay/commit/36628ce286340396ff95d317e472b045fa419811): update Go base image to 1… ([#6254](https://github.com/quay/quay/issues/6254))
### [Redhat-3.10] NO-ISSUE: Ci
- [d6b87fd81](https://github.com/quay/quay/commit/d6b87fd814e0ece6d57be191449d1ebef048726f): move vpc sg rule cleanup to dedicated workflow job ([#6157](https://github.com/quay/quay/issues/6157))
### [Redhat-3.10] NO-ISSUE: Fix(Ci)
- [fde9ffd33](https://github.com/quay/quay/commit/fde9ffd33e68eeb4412c58063cff0b3d385022b4): sync conventional commit check regex with master ([#6185](https://github.com/quay/quay/issues/6185))
### [Redhat-3.10] PROJQUAY-11721: Fix(Cve)
- [fd4d02140](https://github.com/quay/quay/commit/fd4d021403584eca39f77b08dfcc0eda5bc38b5c): CVE-2026-10143 - kafka-python bump ([#6198](https://github.com/quay/quay/issues/6198))
### [Redhat-3.10] PROJQUAY-11776: Chore(Web)
- [2cce17834](https://github.com/quay/quay/commit/2cce1783420f149ebf805bf951aefed5a4c241b3): bump axios to 1.16.1 ([#6178](https://github.com/quay/quay/issues/6178))

<a name="v3.10.22"></a>
## [v3.10.22] - 2026-05-20
### PROJQUAY-11339: Chore(Deps)
- [ab5817716](https://github.com/quay/quay/commit/ab5817716c53088255ab70f13ea32ba3a56ce48c): bump pillow and follow-redirects [redhat-3.10] ([#5975](https://github.com/quay/quay/issues/5975))
### [Redhat-3.10] Chore(Web)
- [97f1ba211](https://github.com/quay/quay/commit/97f1ba2114b2c52dde38aa366cf7651ffd5cf2dc): remove es5-ext transitive dependency (PROJQUAY-11473) ([#5903](https://github.com/quay/quay/issues/5903))
### [Redhat-3.10] Deps
- [126f7f3ad](https://github.com/quay/quay/commit/126f7f3ad7261bdcd880fd641f796077d8468fee): Bump go-jose to v4.1.4 (PROJQUAY-11471) ([#5896](https://github.com/quay/quay/issues/5896))
### [Redhat-3.10] PROJQUAY-11190: Fix(Data)
- [38a85c8d8](https://github.com/quay/quay/commit/38a85c8d8047aa56906ca13fa1c168f538d6b107): prevent RCE via unsafe pickle deserialization ([#6004](https://github.com/quay/quay/issues/6004))
### [Redhat-3.10] PROJQUAY-11280: Chore(Web)
- [07500ae0b](https://github.com/quay/quay/commit/07500ae0bcb9001c6a67d78c26b94d8750fb9120): bump axios to 1.15.0 ([#5953](https://github.com/quay/quay/issues/5953))
### [Redhat-3.10] PROJQUAY-11418: Fix(Security)
- [52c8a373a](https://github.com/quay/quay/commit/52c8a373a02f39f705a30e8b35c94b5aa9b90d6e): bump node forge to 1.4.0 ([#5925](https://github.com/quay/quay/issues/5925))
### [Redhat-3.10] PROJQUAY-11487: Chore(Web)
- [6b7ad61b5](https://github.com/quay/quay/commit/6b7ad61b51008ff26544a822c0688dc425f36ff4): bump axios to 1.15.2 ([#6026](https://github.com/quay/quay/issues/6026))
### [Redhat-3.10] PROJQUAY-11507: Chore(Deps)
- [d5ed97e88](https://github.com/quay/quay/commit/d5ed97e88020761338dbeaf02f519e34b790964e): Bump cryptography to version 46.0.7 ([#5989](https://github.com/quay/quay/issues/5989))

<a name="v3.10.21"></a>
## [v3.10.21] - 2026-04-20
### NO-ISSUE: Chore(Deps)
- [422e33595](https://github.com/quay/quay/commit/422e335957586b24dc48b72728f10a60dafab479): Regenerate requirements-build.txt for redhat-3.10 ([#5782](https://github.com/quay/quay/issues/5782))
### [Quay-3.10] Deps
- [59e137000](https://github.com/quay/quay/commit/59e13700034aea0cd3880d8fc0ce70b8010d95d6): Bump pgx to v5 (PROJQUAY-11004) ([#5714](https://github.com/quay/quay/issues/5714))
### [Redhat-3.10] Chore
- [02a17e7ab](https://github.com/quay/quay/commit/02a17e7abfb2fb1821e9c06bb99ad686d7569a20): remove unused jwt image ([#5717](https://github.com/quay/quay/issues/5717))
### [Redhat-3.10] PROJQUAY-10925
- [91f3f2493](https://github.com/quay/quay/commit/91f3f2493b05114755d9b28e56946dca04e82cd9): fix CVE-2026-29074 ([#5760](https://github.com/quay/quay/issues/5760))
### [Redhat-3.10] PROJQUAY-10984: Deps
- [6e317d6db](https://github.com/quay/quay/commit/6e317d6dbe84d0070b5c168e9a56023bbacc0d78): updated pyOpenSSL to 26.0.0 ([#5722](https://github.com/quay/quay/issues/5722))
### [Redhat-3.10] PROJQUAY-11081: Deps
- [34732ea6f](https://github.com/quay/quay/commit/34732ea6f52b7b31b2bf6133b7884ddf1149c8bd): updated immutable version to 5.1.5 ([#5643](https://github.com/quay/quay/issues/5643))
### [Redhat-3.10] PROJQUAY-11349: Fix(Config-Tool)
- [44da16a94](https://github.com/quay/quay/commit/44da16a94b6a106253b103771931db206d0c70da): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5786](https://github.com/quay/quay/issues/5786))

<a name="v3.10.20"></a>
## [v3.10.20] - 2026-04-02
### PROJQUAY-10994: Chore
- [0d6087a3a](https://github.com/quay/quay/commit/0d6087a3a1a59c1ff25b90090f067c18f1d0bf7e): fix CVE-2026-30922 in pyasn1 ([#5578](https://github.com/quay/quay/issues/5578))
### [Redhat-3.10] Deps
- [0e4baa1f4](https://github.com/quay/quay/commit/0e4baa1f47909b63d597df2cf4dbced9fd3e8160): regenerate requirements-build.txt (PROJQUAY-10910) ([#5622](https://github.com/quay/quay/issues/5622))
- [4f4116723](https://github.com/quay/quay/commit/4f41167230120f4f7de116327463ca778871d659): upgrade of PyJWT to 2.12.0 (PROJQUAY-10910) ([#5570](https://github.com/quay/quay/issues/5570))
- [65cb071ad](https://github.com/quay/quay/commit/65cb071ad2a59871a62c13c3fc9b67bc87094a68): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11041) ([#5560](https://github.com/quay/quay/issues/5560))
### [Redhat-3.10] PROJQUAY-10811
- [4b8c0f01f](https://github.com/quay/quay/commit/4b8c0f01f696e4a9c83ade8b790f920d4006e083): add callback URL validation to export action logs ([#5675](https://github.com/quay/quay/issues/5675))

<a name="v3.10.19"></a>
## [v3.10.19] - 2026-03-20
### [Redhat-3.10] Chore
- [eaa823043](https://github.com/quay/quay/commit/eaa8230433075aaa1137a6ff7e82595fe2f19c5d): work around tox-docker gateway IP detection failure ([#5072](https://github.com/quay/quay/issues/5072))
### [Redhat-3.10] Chore: PROJQUAY-10547
- [32058d0d1](https://github.com/quay/quay/commit/32058d0d12ab559609bfc9d6c8cfec18b6f2502e): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5195](https://github.com/quay/quay/issues/5195))
### [Redhat-3.10] Deps
- [3a447e180](https://github.com/quay/quay/commit/3a447e180792644bba00d9bd0e083b290ebd6499): upgrade of minimatch to 3.1.5 (PROJQUAY-10648) ([#5226](https://github.com/quay/quay/issues/5226))
- [b13afdef2](https://github.com/quay/quay/commit/b13afdef2c3f6c09269dcd5000eddc2774a337d5): upgrade of cryptography from 42.0.5 to 46.0.5 (PROJQUAY-10529) ([#5103](https://github.com/quay/quay/issues/5103))
### [Redhat-3.10] Fix
- [9e18d33d8](https://github.com/quay/quay/commit/9e18d33d87be5e55d9c2e5a5cc9da9cf53536ff3): use GitHub ARM runner for arm64 builds (PROJQUAY-0000) ([#5039](https://github.com/quay/quay/issues/5039))
### [Redhat-3.10] Fix(Ci)
- [842791763](https://github.com/quay/quay/commit/8427917632d987f870908f333b44fe2a29268a23): use unique intermediate tags for multi-arch builds (PROJQUAY-0000) ([#5051](https://github.com/quay/quay/issues/5051))
### [Redhat-3.10] NO-ISSUE
- [aee42f6d1](https://github.com/quay/quay/commit/aee42f6d11894794f1e39026fbb809b2d706264c): Update setuptool to 78.1.1 and requirements-build.txt ([#5273](https://github.com/quay/quay/issues/5273))
### [Redhat-3.10] NO-ISSUE: Fix(Ci)
- [a4784a9cd](https://github.com/quay/quay/commit/a4784a9cd30474bb83554515860215961f298e92): Update requirements-build.txt ([#5251](https://github.com/quay/quay/issues/5251))
### [Redhat-3.10] PROJQUAY-10506: Deps
- [9853ba55c](https://github.com/quay/quay/commit/9853ba55c0a0dcf6bd4b7535b92778ff61f2b8f5): upgrade of Authlib to 1.6.6  ([#5305](https://github.com/quay/quay/issues/5305))
### [Redhat-3.10] PROJQUAY-10540: Deps
- [7458d2f5a](https://github.com/quay/quay/commit/7458d2f5a61b459974f4c45ff86e3f0dde237899): updated axios version to 1.13.5 ([#5182](https://github.com/quay/quay/issues/5182))
### [Redhat-3.10] PROJQUAY-10677: Deps
- [7b22fe6dd](https://github.com/quay/quay/commit/7b22fe6ddc5ccc057c4cb6616ab43e98f66c1d92): Bump rollup to 2.80 ([#5370](https://github.com/quay/quay/issues/5370))
### [Redhat-3.10] PROJQUAY-10679: Chore(Deps)
- [72cb62b93](https://github.com/quay/quay/commit/72cb62b93cb2e1b8710d6e2146d5317547a100c2): upgrade pypdf to 6.7.2 for CVE-2026-27628 ([#5284](https://github.com/quay/quay/issues/5284))
### [Redhat-3.10] PROJQUAY-10851: Deps
- [6b47c446f](https://github.com/quay/quay/commit/6b47c446f3aad752f59acbd005b9e908a7136b68): upgrade of Authlib to 1.6.7 ([#5337](https://github.com/quay/quay/issues/5337))
### [Redhat-3.10] PROJQUAY-10946: Chore(Deps)
- [45951c4ef](https://github.com/quay/quay/commit/45951c4ef3400bddb0b09433f4e4d5f207c7efea): bump authlib from 1.6.7 to 1.6.9 ([#5431](https://github.com/quay/quay/issues/5431))

<a name="v3.10.18"></a>
## [v3.10.18] - 2026-01-27
### Build
- [7d93c9c37](https://github.com/quay/quay/commit/7d93c9c3786f65051a9f5701a00054312645f382): move quay to python 3.12 for redhat 3.10 (PROJQUAY-10271) ([#4854](https://github.com/quay/quay/issues/4854))
### Chore
- [6975caf6a](https://github.com/quay/quay/commit/6975caf6a2bda78e2d49a9e77836d24fe9495311): remove tekton files (PROJQUAY-0000) ([#4956](https://github.com/quay/quay/issues/4956))
### Deps
- [3ef77f84c](https://github.com/quay/quay/commit/3ef77f84c489c9d5bd7c61778832d68858798963): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10348) ([#4965](https://github.com/quay/quay/issues/4965))
- [0d54adfe8](https://github.com/quay/quay/commit/0d54adfe82a9537cdff32abc3dbc2085cc8cec96): updated node-forge version to 1.3.2 (PROJQUAY-9976) ([#4783](https://github.com/quay/quay/issues/4783))
- [aa98ac724](https://github.com/quay/quay/commit/aa98ac724c5bfd1ba8499031b44cbef7bf9503ef): upgrade of qs to 6.14.1 (PROJQUAY-10099) ([#4917](https://github.com/quay/quay/issues/4917))
- [1aeeabcb5](https://github.com/quay/quay/commit/1aeeabcb5dc21d6fa1061cb1a6810df2d1db035d): updated jws package to 4.0.1 (PROJQUAY-9982) ([#4815](https://github.com/quay/quay/issues/4815))
- [6c624ee66](https://github.com/quay/quay/commit/6c624ee667973aa76af48ac05c295447afe9fffd): Fix broken Types Test CI for 3.10,3.9 ([#4836](https://github.com/quay/quay/issues/4836))
### [Redhat-3.10] Chore(Deps)
- [a166ab52b](https://github.com/quay/quay/commit/a166ab52bc37be0471dfe80647b4b8689e8b284d): bump urllib3 to 2.6.3 and related AWS libs (PROJQUAY-10006) ([#4866](https://github.com/quay/quay/issues/4866))
### [Redhat-3.10] Deps
- [9d60b1251](https://github.com/quay/quay/commit/9d60b1251767ca9529b21356b7cb66c99d5d3563): Update trove-classifiers to 2025.9.11.17 (PROJQUAY-10085) ([#4904](https://github.com/quay/quay/issues/4904))
- [6b4a6c03e](https://github.com/quay/quay/commit/6b4a6c03e00b43f4a742a2f4522cb64deef57c85): Update setuptools-scm to 9.2.0 (PROJQUAY-10085) ([#4894](https://github.com/quay/quay/issues/4894))
- [1cf5c59c4](https://github.com/quay/quay/commit/1cf5c59c4b68ae7b2160bb622ef821ac75ca9a10): Update hatch-vcs to 0.4.0 (PROJQUAY-10085) ([#4885](https://github.com/quay/quay/issues/4885))
- [9baac0846](https://github.com/quay/quay/commit/9baac0846e5d1c079053e0644f842bafcd4ae8ae): Update hatchling to 1.27.0 (PROJQUAY-10085) ([#4878](https://github.com/quay/quay/issues/4878))
- [d096143d5](https://github.com/quay/quay/commit/d096143d5efc8c994cf4dd165761d114a0bcdca8): updating setuptools-rust ([#4862](https://github.com/quay/quay/issues/4862))
### [Redhat-3.10] Init
- [4c26a60d9](https://github.com/quay/quay/commit/4c26a60d9119f0e8243b5be8308848eb5ee6f45e): dynamically looking up python user base (PROJQUAY-9011) ([#4930](https://github.com/quay/quay/issues/4930))

<a name="v3.10.17"></a>
## [v3.10.17] - 2025-11-11

<a name="v3.10.16"></a>
## [v3.10.16] - 2025-10-13
### [Redhat-3.10] Deps
- [102b9f020](https://github.com/quay/quay/commit/102b9f0202658022b8d7a86ffa434bd241e07bb4): update Authlib version to 1.6.5 (PROJQUAY-9437) ([#4353](https://github.com/quay/quay/issues/4353))

<a name="v3.10.15"></a>
## [v3.10.15] - 2025-09-10

<a name="v3.10.14"></a>
## [v3.10.14] - 2025-09-01
### [Redhat 3.10] Deps
- [cb03e58a8](https://github.com/quay/quay/commit/cb03e58a869c3dfe955c55764236adab0c099180): update sha.js to 2.4.12 (PROJQUAY-9344) ([#4223](https://github.com/quay/quay/issues/4223))
### [Redhat-3.10] Deps
- [677d1f240](https://github.com/quay/quay/commit/677d1f24098c6687771c6b22d70f36beb54138b2): update cipher-base to version 1.0.6 (PROJQUAY-9338) ([#4233](https://github.com/quay/quay/issues/4233))

<a name="v3.10.13"></a>
## [v3.10.13] - 2025-07-28

<a name="v3.10.12"></a>
## [v3.10.12] - 2025-07-07
### Build
- [7f3c064e1](https://github.com/quay/quay/commit/7f3c064e1d6e00133513b05a557c259b8ef05cb3): Konflux 3.10 (PROJQUAY-8960) ([#3990](https://github.com/quay/quay/issues/3990))
### Cherrypick
- [e126527b1](https://github.com/quay/quay/commit/e126527b13e06f76c612ccdd9d4e0039ac03c876): updating hack script for gathering python dependencies on konflux (PROJQUAY-8804) ([#3989](https://github.com/quay/quay/issues/3989))
### Ci
- [1cba8b2af](https://github.com/quay/quay/commit/1cba8b2af27b603dceaa0e108928737d690a9e93): fixing app type import (PROJQUAY-8991) ([#4038](https://github.com/quay/quay/issues/4038))
### Deps
- [afe5cf89c](https://github.com/quay/quay/commit/afe5cf89c7fbf0931bad42081d827ba14dde05c3): upgrading gevent (PROJQUAY-8938) ([#4031](https://github.com/quay/quay/issues/4031))
### [Redhat-3.10] Build
- [550cf42e6](https://github.com/quay/quay/commit/550cf42e69eb0b3606dc9af164e595fadd46f048): rpm lock for konflux builds (PROJQUAY-8930) ([#3995](https://github.com/quay/quay/issues/3995))
- [f57c4ef28](https://github.com/quay/quay/commit/f57c4ef2860a134f4310e5ef490999461cd9f3fd): add artifacts lockfile (PROJQUAY-8931) ([#3934](https://github.com/quay/quay/issues/3934))
- [b38b3da12](https://github.com/quay/quay/commit/b38b3da12c6e345ee21abf95c07b429afbd7fc1f): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3983](https://github.com/quay/quay/issues/3983))
### [Redhat-3.10] Deps
- [7f865c9a4](https://github.com/quay/quay/commit/7f865c9a49a25a291d3760538f22451aac4dec4e): update pbkdf2 to version 3.1.3 (PROJQUAY-9093)  ([#4116](https://github.com/quay/quay/issues/4116))
### [Redhat-3.10] Dockerfile
- [c6543e84a](https://github.com/quay/quay/commit/c6543e84a435c122d68481e6c4bfec8a0d3da1ef): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#4011](https://github.com/quay/quay/issues/4011))
### [Redhat-3.10] Proxycache(Permissions)
- [eb6899410](https://github.com/quay/quay/commit/eb6899410d9794ebc4b1cfec7e596b24dc1a4891): CVE-2025-4374 (PROJQUAY-8892) ([#3963](https://github.com/quay/quay/issues/3963))

<a name="v3.10.11"></a>
## [v3.10.11] - 2025-05-22
### [Redhat-3.10] Dockerfile
- [e5d033350](https://github.com/quay/quay/commit/e5d03335051dd07855909abaef314472f5066069): dockerfile changes for konflux (PROJQUAY-8804) ([#3823](https://github.com/quay/quay/issues/3823))

<a name="v3.10.10"></a>
## [v3.10.10] - 2025-04-23
### Changelog
- [4db7bd3c5](https://github.com/quay/quay/commit/4db7bd3c55b321ba53f34030628a497e11bf561b): fixing wrong version ([#3808](https://github.com/quay/quay/issues/3808))
### Chore
- [99daad580](https://github.com/quay/quay/commit/99daad58088800cb22e05cab06f6daf6c8d87943): move github runners to ubuntu-22.04 ([#3783](https://github.com/quay/quay/issues/3783)) ([#3793](https://github.com/quay/quay/issues/3793))
- [ac4f8510d](https://github.com/quay/quay/commit/ac4f8510d803d83af5866d419967c615a1be6ba4): Change in the CIDR for Z ([#3693](https://github.com/quay/quay/issues/3693)) ([#3768](https://github.com/quay/quay/issues/3768))
- [b13f45033](https://github.com/quay/quay/commit/b13f450338bace7803d477a95ad0e2f49f598c51): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3706](https://github.com/quay/quay/issues/3706)) ([#3713](https://github.com/quay/quay/issues/3713))
### [Redhat-3.10] Deps
- [714a8fc1e](https://github.com/quay/quay/commit/714a8fc1e0dcb14dab700a99377ee2b3ce6dee23): bump gunicorn (PROJQUAY-8726) ([#3735](https://github.com/quay/quay/issues/3735))

<a name="v3.10.9"></a>
## [v3.10.9] - 2025-02-13
### [Redhat-3.10] Deps
- [1028df4f0](https://github.com/quay/quay/commit/1028df4f00167a5cbe158e2fe146ea01cf446a73): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3637](https://github.com/quay/quay/issues/3637))

<a name="v3.10.8"></a>
## [v3.10.8] - 2025-01-27
### Dep
- [b44279f75](https://github.com/quay/quay/commit/b44279f752cff03759821b170fef332b29c125c0): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3548](https://github.com/quay/quay/issues/3548))
### Ui
- [aa374a970](https://github.com/quay/quay/commit/aa374a970b6259f5fd6e82877c2cd2ba7385adf2): fixing cypress flake (PROJQUAY-8352) ([#3520](https://github.com/quay/quay/issues/3520))
### [Redhat-3.10] Dep
- [42d8541ca](https://github.com/quay/quay/commit/42d8541cabd872396cbcbce27fbbb6134f6ce434): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3534](https://github.com/quay/quay/issues/3534))

<a name="v3.10.7"></a>
## [v3.10.7] - 2024-12-10
### Api
- [e1fc6e1c6](https://github.com/quay/quay/commit/e1fc6e1c65b7ca1f89662d20074fd57192bc1e09): adding permissions for global readonly superuser (PROJQUAY-7545) ([#3080](https://github.com/quay/quay/issues/3080))
- [0eefefa7c](https://github.com/quay/quay/commit/0eefefa7ce75b5b472f92761788d8a651bf3fd6b): adding endpoints to FEATURE_SUPERUSERS_FULL_ACCESS (PROJQUAY-7308) ([#2942](https://github.com/quay/quay/issues/2942))
### Dep
- [a584caf25](https://github.com/quay/quay/commit/a584caf258d82dd532fb5b5e3ddf7afcedceb496): updating axios (PROJQUAY-7657) ([#3469](https://github.com/quay/quay/issues/3469))
### Deps
- [9d86901ed](https://github.com/quay/quay/commit/9d86901ed8df2d42c684b2a8937df5dcb1629231): bump protobuf (PROJQUAY-7970) ([#3331](https://github.com/quay/quay/issues/3331)) ([#3483](https://github.com/quay/quay/issues/3483))
- [3d75743b6](https://github.com/quay/quay/commit/3d75743b63a31441ec8550bbe240531462ae4da8): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3420](https://github.com/quay/quay/issues/3420)) ([#3482](https://github.com/quay/quay/issues/3482))
- [2d0cbc148](https://github.com/quay/quay/commit/2d0cbc14879b8baeb296364831cf31fc0b55424f): Upgrade express and dependencies (PROJQUAY-7800) ([#3433](https://github.com/quay/quay/issues/3433))
### Revert "Deps
- [5c1d54163](https://github.com/quay/quay/commit/5c1d541638a1ab0e8e23347aed62ba0654892fba): Upgrade express and dependencies (PROJQUAY-7800)" ([#3452](https://github.com/quay/quay/issues/3452))
### [Redhat-3.10] Api
- [c1bc61e4f](https://github.com/quay/quay/commit/c1bc61e4f1f7800fb03726d0344811482ca5d622): adding global readonly user to list repo endpoint (PROJQUAY-7549) ([#3087](https://github.com/quay/quay/issues/3087))
- [2119c14ea](https://github.com/quay/quay/commit/2119c14eabe320de5ada38dc51a9856b52b1860d): adding token to global readonly user list robots (PROJQUAY-7545) ([#3084](https://github.com/quay/quay/issues/3084))
- [071257c03](https://github.com/quay/quay/commit/071257c03937a323699fca0fc10f3f3191d45416): adding global readonly superuser to superuser endpoints (PROJQUAY-7542) ([#3078](https://github.com/quay/quay/issues/3078))
### [Redhat-3.10] Deps
- [a196e5985](https://github.com/quay/quay/commit/a196e598566b0d7322f3daa941ce7f38a9fe85c9): downgrading cryptography ([#3495](https://github.com/quay/quay/issues/3495))
### [Redhat-3.10] Ui
- [507e07a65](https://github.com/quay/quay/commit/507e07a659fad31ea2a2e8d0b5d8c0b9a083e8f1): removing bootbox ([#3480](https://github.com/quay/quay/issues/3480))

<a name="v3.10.6"></a>
## [v3.10.6] - 2024-06-04

<a name="v3.10.5"></a>
## [v3.10.5] - 2024-04-08
### Cherrypick
- [02635f5fc](https://github.com/quay/quay/commit/02635f5fccbd5870be87a9aa41f77d160612a877): commit f2417670 from master (PROJQUAY-6895) ([#2797](https://github.com/quay/quay/issues/2797))
### [Redhat-3.10] Quota
- [30496b29c](https://github.com/quay/quay/commit/30496b29c4f7f99de4b3440eb2cecf116a5c4b47): removing repo size from quota verification (PROJQUAY-6637) ([#2708](https://github.com/quay/quay/issues/2708))

<a name="v3.10.4"></a>
## [v3.10.4] - 2024-02-07

<a name="v3.10.3"></a>
## [v3.10.3] - 2024-01-23
### [Redhat-3.10] Fix
- [4dd833adf](https://github.com/quay/quay/commit/4dd833adf16cc3bcd2530028bfb60c5a8d80ac20): pull-through should tolerate missing tag (PROJQUAY-4849) ([#2617](https://github.com/quay/quay/issues/2617))
### [Redhat-3.10] Ui
- [5a9cabd00](https://github.com/quay/quay/commit/5a9cabd00cbe921f02af766d69bff46a0ab04ff1): fix broken update of repo description (PROJQUAY-6243) ([#2612](https://github.com/quay/quay/issues/2612))

<a name="v3.10.2"></a>
## [v3.10.2] - 2024-01-08
### [Redhat-3.10] Configtool
- [a5ec0422e](https://github.com/quay/quay/commit/a5ec0422eab667d07d5053bf4d44f78129d663e2): Adding validation for IBM Cloud Storage (PROJQUAY-6549) ([#2581](https://github.com/quay/quay/issues/2581))

<a name="v3.10.1"></a>
## [v3.10.1] - 2023-12-05
### [Redhat-3.10] Api
- [1499ae5cf](https://github.com/quay/quay/commit/1499ae5cf2e0b6dc3adf35dd262d2f0d91258a9f): adding nickname decorator to autoprune policy endpoints (PROJQUAY-6483) ([#2535](https://github.com/quay/quay/issues/2535))
### [Redhat-3.10] Autoprune
- [73b36220b](https://github.com/quay/quay/commit/73b36220b35e929fb7b57f893dbfccdfb4c45c9c): adding audit logs to namespace autoprune policy API (PROJQUAY-6229) ([#2538](https://github.com/quay/quay/issues/2538))
### [Redhat-3.10] Storage
- [9dde03599](https://github.com/quay/quay/commit/9dde03599862f6f4f3b3ef41ebb1db8234442edb): adding IBM COS storage option (PROJQUAY-2679) ([#2536](https://github.com/quay/quay/issues/2536))
### [Redhat-3.10] Ui
- [d4b18ad4f](https://github.com/quay/quay/commit/d4b18ad4fa01eda0cd74d0b9ed3063e5686195c4): fix search for bulk delete default permission modal (PROJQUAY-6369) ([#2467](https://github.com/quay/quay/issues/2467))
- [bf6733ffa](https://github.com/quay/quay/commit/bf6733ffa24a67dcb2b5dcddc8e38a883f234328): fix tab visibility for teams and membership (PROJQUAY-6333) ([#2482](https://github.com/quay/quay/issues/2482))
- [fea7c2cb7](https://github.com/quay/quay/commit/fea7c2cb7c82b9b08651ba1b3e6212c6ab4d0cec): breadcrumbs on new ui (PROJQUAY-5452) ([#2490](https://github.com/quay/quay/issues/2490))
- [4d3aa4dd0](https://github.com/quay/quay/commit/4d3aa4dd0a4c92801c0ea2048fa16e9fac307054): Allow adding user from create team wizard (PROJQUAY-6336) ([#2502](https://github.com/quay/quay/issues/2502))
### [Redhat-3.10] User(Robots)
- [2044413b8](https://github.com/quay/quay/commit/2044413b83273bc49ac7d3bb929763722e5a2376): disallow robot login and create 2nd (PROJQUAY-5968) ([#2541](https://github.com/quay/quay/issues/2541))

<a name="v3.10.0"></a>
## [v3.10.0] - 2023-11-15
### Api
- [e5a5e1781](https://github.com/quay/quay/commit/e5a5e17814670305463e1c230359963d4ccb01fe): accepting empty body for create robot endpoints (PROJQUAY-6224) ([#2420](https://github.com/quay/quay/issues/2420))
- [c93b6d080](https://github.com/quay/quay/commit/c93b6d080d0464a0ac40b71f0b76b906adebedfa): fix duplicate robot accounts (PROJQUAY-5931) ([#2192](https://github.com/quay/quay/issues/2192))
- [a095e1f93](https://github.com/quay/quay/commit/a095e1f938827b18fc987d3bfa7bf2e0f1207e91): Adding ignore timezone flag when parsing datetime (PROJQUAY-5360) ([#2027](https://github.com/quay/quay/issues/2027))
- [2371c4d60](https://github.com/quay/quay/commit/2371c4d605a3b2a6c8ac239e39a461cb621f7089): allow robot token creation with a pre-defined token (PROJQUAY-5414) ([#1972](https://github.com/quay/quay/issues/1972))
- [e38d70f0c](https://github.com/quay/quay/commit/e38d70f0cb4136e2fd79e5dafaced6736110b699): add permanently delete tag usage log (PROJQUAY-5496) ([#1887](https://github.com/quay/quay/issues/1887))
### Audit
- [e1e8dc8ef](https://github.com/quay/quay/commit/e1e8dc8efb12ee362123da67b0ba87de77fcf4bd): ignore errors due to read-only mode in audit logs (PROJQUAY-5598) ([#1928](https://github.com/quay/quay/issues/1928))
### Authentication(LDAP)
- [7ecf97b9f](https://github.com/quay/quay/commit/7ecf97b9fc1aa43a7dec4cf498ca0e8e05344492): allow LDAP referrals to not be followed (PROJQUAY-5291)  ([#1905](https://github.com/quay/quay/issues/1905))
### Autoprune
- [30efa2af7](https://github.com/quay/quay/commit/30efa2af7670c62f72ac62af4dde272270bb78eb): preventing prune of mirror or readonly repos (PROJQUAY-6235) ([#2425](https://github.com/quay/quay/issues/2425))
- [e8a6552cd](https://github.com/quay/quay/commit/e8a6552cd0e8f8e8ebb48b26f2d4cdc0ff363eb6): updating task status to running (PROJQUAY-6213) ([#2413](https://github.com/quay/quay/issues/2413))
- [fa8aaa328](https://github.com/quay/quay/commit/fa8aaa328fa62ba7b969e1527c58b95691bef16b): background worker (PROJQUAY-6095) ([#2402](https://github.com/quay/quay/issues/2402))
- [1676cc04e](https://github.com/quay/quay/commit/1676cc04e5538017175eb5a547d3c0dbd07dadc6): UI settings (PROJQUAY-6097) ([#2399](https://github.com/quay/quay/issues/2399))
- [22c4bbfee](https://github.com/quay/quay/commit/22c4bbfee5c3c05559993f3f7279ff26bcfc49e4): add auto-prune policy endpoints (PROJQUAY-6096) ([#2393](https://github.com/quay/quay/issues/2393))
- [0e496b46a](https://github.com/quay/quay/commit/0e496b46a5d9b794c9c58318724e8bb84a7f9fcc): add initial setup for the autoprune feature (PROJQUAY-6094) ([#2277](https://github.com/quay/quay/issues/2277))
### Billing
- [e44783fe1](https://github.com/quay/quay/commit/e44783fe19abb98e71358a58d5f769fa042f752e): Assign SKU to org (PROJQUAY-5363) ([#1989](https://github.com/quay/quay/issues/1989))
### Build(Deps)
- [74248c6ef](https://github.com/quay/quay/commit/74248c6ef4039bb40c97e719ff6d884f7a60b773): bump urllib3 from 1.26.17 to 1.26.18 ([#2416](https://github.com/quay/quay/issues/2416))
- [5cadff869](https://github.com/quay/quay/commit/5cadff869d45b42cd5aea9d66072a83752dbe17b): bump golang.org/x/oauth2 from 0.12.0 to 0.13.0 in /config-tool ([#2390](https://github.com/quay/quay/issues/2390))
- [577d68248](https://github.com/quay/quay/commit/577d682485f78dbab0ebd8e7273d69746fcc26d4): bump golang.org/x/net from 0.15.0 to 0.17.0 in /config-tool ([#2403](https://github.com/quay/quay/issues/2403))
- [2b5325ed7](https://github.com/quay/quay/commit/2b5325ed7d50e306ea5d54e565ad170277d44b84): bump [@patternfly](https://github.com/patternfly)/react-charts from 7.0.1 to 7.1.1 in /web ([#2387](https://github.com/quay/quay/issues/2387))
- [632a9a59b](https://github.com/quay/quay/commit/632a9a59bbf6c2e805291cf513f335617cb170c4): bump github.com/aws/aws-sdk-go from 1.45.22 to 1.45.24 in /config-tool ([#2392](https://github.com/quay/quay/issues/2392))
- [30c628af0](https://github.com/quay/quay/commit/30c628af02846ded621248cccff2ae1ba464f5eb): bump sqlalchemy from 1.4.31 to 1.4.49 ([#2377](https://github.com/quay/quay/issues/2377))
- [f672d67bc](https://github.com/quay/quay/commit/f672d67bcf70d201d8b63d6704417f5301f8802f): bump deprecated from 1.2.7 to 1.2.14 ([#2374](https://github.com/quay/quay/issues/2374))
- [d35aace93](https://github.com/quay/quay/commit/d35aace93073eb42fb6f8dac00e05f6451b06cc7): bump flask-restful from 0.3.9 to 0.3.10 ([#2379](https://github.com/quay/quay/issues/2379))
- [a05017c3e](https://github.com/quay/quay/commit/a05017c3e1df6cecd300143d109ddf9bf06e7460): bump zope-event from 4.5.0 to 5.0 ([#2378](https://github.com/quay/quay/issues/2378))
- [ba1887173](https://github.com/quay/quay/commit/ba188717336cec1601873fa333ea9c76a60126d1): bump python-swiftclient from 3.8.1 to 4.4.0 ([#2372](https://github.com/quay/quay/issues/2372))
- [e7661f7e9](https://github.com/quay/quay/commit/e7661f7e9b86511fcd157d6662ad41be431e3a78): bump react-scripts from 5.0.0 to 5.0.1 in /web ([#2297](https://github.com/quay/quay/issues/2297))
- [fbfd4d8d8](https://github.com/quay/quay/commit/fbfd4d8d8bc76a6fa0273e348c6e86f9d7461cf0): bump splunk-sdk from 1.7.3 to 1.7.4 ([#2371](https://github.com/quay/quay/issues/2371))
- [57cb5210d](https://github.com/quay/quay/commit/57cb5210d1deb4ea0e3259b2be328dd4942f243c): bump pymysql from 0.9.3 to 1.1.0 ([#2375](https://github.com/quay/quay/issues/2375))
- [004090cb5](https://github.com/quay/quay/commit/004090cb5dd6a5ee0d29d2c98aa019bfec6efe52): bump github.com/Azure/azure-storage-blob-go from 0.11.0 to 0.15.0 in /config-tool ([#2322](https://github.com/quay/quay/issues/2322))
- [ed85c27d2](https://github.com/quay/quay/commit/ed85c27d2a88830030d7ab10a22cc9cc9f24650a): bump decorator from 4.4.1 to 5.1.1 ([#2369](https://github.com/quay/quay/issues/2369))
- [b6088b471](https://github.com/quay/quay/commit/b6088b471b8622a721dad278d403f1760bcef92e): bump jsonpointer from 2.0 to 2.4 ([#2365](https://github.com/quay/quay/issues/2365))
- [365c3228c](https://github.com/quay/quay/commit/365c3228c400f6867267ed51c171ad70bc831958): bump python-ldap from 3.4.0 to 3.4.3 ([#2362](https://github.com/quay/quay/issues/2362))
- [092f5a343](https://github.com/quay/quay/commit/092f5a343d27492169fb7613fb5dc18a4626d8a4): bump pygithub from 1.45 to 2.1.1 ([#2354](https://github.com/quay/quay/issues/2354))
- [e00b314a7](https://github.com/quay/quay/commit/e00b314a742beeb10589309729dfe706af70fa32): bump psycopg2-binary from 2.9.3 to 2.9.9 ([#2356](https://github.com/quay/quay/issues/2356))
- [5ef0bc6c9](https://github.com/quay/quay/commit/5ef0bc6c9035d56e0019821127340ed5948d66fc): bump zipp from 2.1.0 to 3.17.0 ([#2355](https://github.com/quay/quay/issues/2355))
- [0bf258f97](https://github.com/quay/quay/commit/0bf258f9715a954c3b79ce7d54284e2509ed8c9e): bump pip from 22.2.1 to 23.2.1 ([#2351](https://github.com/quay/quay/issues/2351))
- [6d580332a](https://github.com/quay/quay/commit/6d580332aba856b0642b6bc7474ddc685371f6d9): bump setuptools-scm[toml] from 7.1.0 to 8.0.4 ([#2353](https://github.com/quay/quay/issues/2353))
- [bf914c54d](https://github.com/quay/quay/commit/bf914c54d7cc4c3428423be89cb923184ead1787): bump protobuf from 3.18.3 to 3.20.3 ([#2348](https://github.com/quay/quay/issues/2348))
- [d7ea068e9](https://github.com/quay/quay/commit/d7ea068e987187beee234ecf2aaee2490159f127): bump netifaces from 0.10.9 to 0.11.0 ([#2350](https://github.com/quay/quay/issues/2350))
- [1de5983ca](https://github.com/quay/quay/commit/1de5983ca79121c35c311c2fd7caf48f687c4a99): bump boto3 from 1.21.42 to 1.28.61 ([#2347](https://github.com/quay/quay/issues/2347))
- [f5bd2f75b](https://github.com/quay/quay/commit/f5bd2f75b181d8b1eabfd092b13a467ea3f99df2): bump toposort from 1.5 to 1.10 ([#2346](https://github.com/quay/quay/issues/2346))
- [8e2324a5c](https://github.com/quay/quay/commit/8e2324a5cc0c335bd86b05113c3ef4d25ed5dabe): bump github.com/olekukonko/tablewriter from 0.0.5-0.20200416053754-163badb3bac6 to 0.0.5 in /config-tool ([#2327](https://github.com/quay/quay/issues/2327))
- [5057d5244](https://github.com/quay/quay/commit/5057d5244aa944358707497bf5c387300d689a41): bump mako from 1.2.2 to 1.2.4 ([#2343](https://github.com/quay/quay/issues/2343))
- [c67f623ec](https://github.com/quay/quay/commit/c67f623ec373307597552018f58bdb1f59ed3f15): bump babel from 2.9.1 to 2.13.0 ([#2340](https://github.com/quay/quay/issues/2340))
- [f6c5463a2](https://github.com/quay/quay/commit/f6c5463a2cccbc77e0627cf8a2ba120e03d89e86): bump requests-aws4auth from 0.9 to 1.2.3 ([#2338](https://github.com/quay/quay/issues/2338))
- [c0a4ea9de](https://github.com/quay/quay/commit/c0a4ea9de311da09c4b82906c3e7ce156855ad0c): bump github.com/minio/minio-go/v7 from 7.0.40 to 7.0.63 in /config-tool ([#2326](https://github.com/quay/quay/issues/2326))
- [3cf8a3b88](https://github.com/quay/quay/commit/3cf8a3b88d5f5f2d450602b10fa442454a9facc4): bump github.com/swaggo/http-swagger from 1.3.3 to 1.3.4 in /config-tool ([#2320](https://github.com/quay/quay/issues/2320))
- [3937ae19a](https://github.com/quay/quay/commit/3937ae19ab9fff5a067d0c933f54cb5b68c530b5): bump gunicorn from 20.1.0 to 21.2.0 ([#2335](https://github.com/quay/quay/issues/2335))
- [9598f0e28](https://github.com/quay/quay/commit/9598f0e2882e427fabb8dd90eacf757dab031746): bump click from 8.1.3 to 8.1.7 ([#2334](https://github.com/quay/quay/issues/2334))
- [450351a2b](https://github.com/quay/quay/commit/450351a2bca4cfc3f2a16663c23ebde9194c4fa9): bump github.com/jackc/pgx/v4 from 4.11.0 to 4.18.1 in /config-tool ([#2317](https://github.com/quay/quay/issues/2317))
- [8513df69d](https://github.com/quay/quay/commit/8513df69d87768489e52961648aefb705f72328a): bump hashids from 1.2.0 to 1.3.1 ([#2332](https://github.com/quay/quay/issues/2332))
- [27fceecbd](https://github.com/quay/quay/commit/27fceecbdabb08410993ceec5324bcb22bf262a5): bump peewee from 3.13.1 to 3.16.3 ([#2323](https://github.com/quay/quay/issues/2323))
- [adbe34be6](https://github.com/quay/quay/commit/adbe34be671fba7c67f692d7abb35d3aec04c1e1): bump tldextract from 2.2.2 to 3.6.0 ([#2310](https://github.com/quay/quay/issues/2310))
- [0604ee7d3](https://github.com/quay/quay/commit/0604ee7d39a5fe036cb122b3bf18120d8d9699e4): bump python-magic from 0.4.15 to 0.4.27 ([#2324](https://github.com/quay/quay/issues/2324))
- [79f92d794](https://github.com/quay/quay/commit/79f92d794d4e778e733637086b78d0b0937a31c0): bump github.com/ncw/swift from 1.0.52 to 1.0.53 in /config-tool ([#2316](https://github.com/quay/quay/issues/2316))
- [598c4499f](https://github.com/quay/quay/commit/598c4499f63e45b39b9117e2b10154c9decf6e93): bump github.com/sirupsen/logrus from 1.9.0 to 1.9.3 in /config-tool ([#2318](https://github.com/quay/quay/issues/2318))
- [26ec33cd3](https://github.com/quay/quay/commit/26ec33cd3e02a0db08be36ffcf133305e0f65c6b): bump github.com/aws/aws-sdk-go from 1.44.282 to 1.45.22 in /config-tool ([#2319](https://github.com/quay/quay/issues/2319))
- [2f146e375](https://github.com/quay/quay/commit/2f146e375446a22bc4677164e90163aed973efd8): bump supervisor from 4.1.0 to 4.2.5 ([#2314](https://github.com/quay/quay/issues/2314))
- [bb0aadef2](https://github.com/quay/quay/commit/bb0aadef25b76f1ae53d52ebed5a0194fe26e09c): bump lxml from 4.9.2 to 4.9.3 ([#2311](https://github.com/quay/quay/issues/2311))
- [f8442e276](https://github.com/quay/quay/commit/f8442e2764341f1109b88d6ad1e8ad20493ffb76): bump stevedore from 1.31.0 to 5.1.0 ([#2313](https://github.com/quay/quay/issues/2313))
- [aca6ff5c2](https://github.com/quay/quay/commit/aca6ff5c2e49dcd2d5e8833659a8fd814628a45e): bump github.com/dave/jennifer from 1.4.0 to 1.7.0 in /config-tool ([#2306](https://github.com/quay/quay/issues/2306))
- [f6edd1994](https://github.com/quay/quay/commit/f6edd1994eb2d3b4489e5c310e76a35c9bef3299): bump github.com/creasty/defaults from 1.4.0 to 1.7.0 in /config-tool ([#2295](https://github.com/quay/quay/issues/2295))
- [e64dc6e9f](https://github.com/quay/quay/commit/e64dc6e9f2e1a0e2d4068de97e080148e988dd73): bump github.com/go-redis/redis/v8 from 8.0.0-beta.6 to 8.11.5 in /config-tool ([#2292](https://github.com/quay/quay/issues/2292))
- [4dca4fff3](https://github.com/quay/quay/commit/4dca4fff34c1dea298191b65a190d58e8347f1d3): bump github.com/go-ldap/ldap/v3 from 3.2.4 to 3.4.6 in /config-tool ([#2305](https://github.com/quay/quay/issues/2305))
- [b5e3077a1](https://github.com/quay/quay/commit/b5e3077a147519188185a9e83ff3173a235e4d4f): bump github.com/swaggo/swag from 1.8.1 to 1.16.2 in /config-tool ([#2304](https://github.com/quay/quay/issues/2304))
- [ef41e99f8](https://github.com/quay/quay/commit/ef41e99f8c415d2977a57bd0017860fb62af979d): bump rehash from 1.0.0 to 1.0.1 ([#2289](https://github.com/quay/quay/issues/2289))
- [1821afaf1](https://github.com/quay/quay/commit/1821afaf125deeeace6b84ef767c79569498a47e): bump bintrees from 2.1.0 to 2.2.0 ([#2287](https://github.com/quay/quay/issues/2287))
- [108ed710e](https://github.com/quay/quay/commit/108ed710e218d744e0673c414ad06def492d41eb): bump github.com/lib/pq from 1.10.7 to 1.10.9 in /config-tool ([#2302](https://github.com/quay/quay/issues/2302))
- [f1cf5ea8d](https://github.com/quay/quay/commit/f1cf5ea8d4c4771bceecc7a8bfe0401791e78021): bump golang.org/x/oauth2 from 0.0.0-20190226205417-e64efc72b421 to 0.12.0 in /config-tool ([#2301](https://github.com/quay/quay/issues/2301))
- [9071a0dd7](https://github.com/quay/quay/commit/9071a0dd7cbfbd7b592f8088c34e16e63e801f26): bump github.com/go-sql-driver/mysql from 1.5.0 to 1.7.1 in /config-tool ([#2293](https://github.com/quay/quay/issues/2293))
- [6c8078f1b](https://github.com/quay/quay/commit/6c8078f1b203d717e9151d4c1cdcec7ea597c421): bump cuelang.org/go from 0.2.1 to 0.6.0 in /config-tool ([#2294](https://github.com/quay/quay/issues/2294))
- [665364e0b](https://github.com/quay/quay/commit/665364e0b991b87a3c72ef42c4792e11e06b7203): bump dumb-init from 1.2.2 to 1.2.5.post1 ([#2286](https://github.com/quay/quay/issues/2286))
- [834f2b9a3](https://github.com/quay/quay/commit/834f2b9a3a22bfb994ddaedbe06afee44e2f0a6e): bump github.com/iancoleman/strcase from 0.0.0-20191112232945-16388991a334 to 0.3.0 in /config-tool ([#2290](https://github.com/quay/quay/issues/2290))
- [ef9faee76](https://github.com/quay/quay/commit/ef9faee763751e6c759f6084ba9aa00e1de22939): bump pillow from 9.3.0 to 10.0.1 ([#2283](https://github.com/quay/quay/issues/2283))
- [d2e5a69b2](https://github.com/quay/quay/commit/d2e5a69b26338cf4282d8b673b4a1a3e4b52092e): bump pyjwt from 2.4.0 to 2.8.0 ([#2166](https://github.com/quay/quay/issues/2166))
- [b4e1640fb](https://github.com/quay/quay/commit/b4e1640fb954b74ac12cd076a2db5e85c93735a7): bump tzlocal from 2.0.0 to 5.0.1 ([#2139](https://github.com/quay/quay/issues/2139))
- [6ea6609f7](https://github.com/quay/quay/commit/6ea6609f71f75a73a65301200c8e05cd55484f87): bump urllib3 from 1.26.9 to 1.26.17 ([#2278](https://github.com/quay/quay/issues/2278))
- [da9d29fb2](https://github.com/quay/quay/commit/da9d29fb290cb4ef30c40ffe45a2df14197ed28e): bump oslo-utils from 4.12.2 to 6.2.1 ([#2224](https://github.com/quay/quay/issues/2224))
- [e93951389](https://github.com/quay/quay/commit/e93951389552db4f51fbd5442f19c5a3e67d1b75): bump gevent from 21.8.0 to 23.9.1 ([#2260](https://github.com/quay/quay/issues/2260))
- [6afb41d5f](https://github.com/quay/quay/commit/6afb41d5f4dbd4392aa48d7c0b8a68520430c014): bump [@cypress](https://github.com/cypress)/request and cypress in /config-tool/pkg/lib/editor ([#2259](https://github.com/quay/quay/issues/2259))
- [07fab33f2](https://github.com/quay/quay/commit/07fab33f2eae8b18e0561220546a70cf87226f43): bump cryptography from 41.0.3 to 41.0.4 ([#2248](https://github.com/quay/quay/issues/2248))
- [8c80c8049](https://github.com/quay/quay/commit/8c80c80492b22b78139acb4ea9388c20a21c941c): bump [@patternfly](https://github.com/patternfly)/react-charts from 6.94.19 to 7.0.1 in /web ([#2254](https://github.com/quay/quay/issues/2254))
- [de234ad8a](https://github.com/quay/quay/commit/de234ad8a707d8de2ddb269606cfadae45385b6a): bump [@types](https://github.com/types)/node from 16.18.46 to 20.6.5 in /web ([#2251](https://github.com/quay/quay/issues/2251))
- [e3d9b3ef9](https://github.com/quay/quay/commit/e3d9b3ef942a554418007bb84157f7792192755b): bump highlight.js from 9.18.3 to 11.8.0 in /config-tool/pkg/lib/editor ([#2226](https://github.com/quay/quay/issues/2226))
- [eff731e0a](https://github.com/quay/quay/commit/eff731e0a82507b22bf65cc333f66238693b4e95): bump [@redhat](https://github.com/redhat)-cloud-services/frontend-components-config-utilities from 1.5.31 to 3.0.4 in /web ([#2241](https://github.com/quay/quay/issues/2241))
- [2736b96de](https://github.com/quay/quay/commit/2736b96de0b0b4b3bedc90157cda91a87a4cfe1f): bump grpcio from 1.53.0 to 1.58.0 ([#2238](https://github.com/quay/quay/issues/2238))
- [98836c4b2](https://github.com/quay/quay/commit/98836c4b2fcd569ae82db965bdbfd9898accac2d): bump requests-oauthlib from 1.3.0 to 1.3.1 ([#2223](https://github.com/quay/quay/issues/2223))
- [de6582e7b](https://github.com/quay/quay/commit/de6582e7be1acd01b6ebb30db03f5c894986788a): bump web-vitals from 2.1.4 to 3.4.0 in /web ([#2219](https://github.com/quay/quay/issues/2219))
- [d894940f2](https://github.com/quay/quay/commit/d894940f2e43b077db86af9922988d6840da602c): bump loader-utils, css-loader, karma-webpack, ngtemplate-loader and style-loader in /config-tool/pkg/lib/editor ([#2184](https://github.com/quay/quay/issues/2184))
- [8c96c1ebd](https://github.com/quay/quay/commit/8c96c1ebdda99e0a6292642b6fa6803aad2da7d4): bump isodate from 0.6.0 to 0.6.1 ([#2199](https://github.com/quay/quay/issues/2199))
- [8cd72db07](https://github.com/quay/quay/commit/8cd72db07cb372be3e468170f91a9d8edd75d4f0): bump setuptools from 65.5.1 to 68.1.2 ([#2179](https://github.com/quay/quay/issues/2179))
- [4f1dc0689](https://github.com/quay/quay/commit/4f1dc0689bdf2e9ada7ee4b123fcd2b9e7827070): bump cypress from 10.10.0 to 12.17.4 in /web ([#2171](https://github.com/quay/quay/issues/2171))
- [63d33c3a5](https://github.com/quay/quay/commit/63d33c3a5c1779fb9035c804719ddc120d6df3f9): bump idna from 2.8 to 3.4 ([#2178](https://github.com/quay/quay/issues/2178))
- [085e488c0](https://github.com/quay/quay/commit/085e488c01a8997c6b1918a3a9f6415a1c9d5d68): bump pycparser from 2.20 to 2.21 ([#2169](https://github.com/quay/quay/issues/2169))
- [f6d9d00e3](https://github.com/quay/quay/commit/f6d9d00e35cd7f225adb155ca935be6d3bcb9b13): bump react-router-dom from 6.3.0 to 6.15.0 in /web ([#2174](https://github.com/quay/quay/issues/2174))
- [1cfee1c77](https://github.com/quay/quay/commit/1cfee1c778fbd8ae641a7e4e885be09f7a8f3ab1): bump pyasn1-modules from 0.2.8 to 0.3.0 ([#2168](https://github.com/quay/quay/issues/2168))
- [a531a79fb](https://github.com/quay/quay/commit/a531a79fbc1979ed9679afd804e5aaa41b482f72): bump urijs from 1.19.2 to 1.19.11 in /config-tool/pkg/lib/editor ([#2164](https://github.com/quay/quay/issues/2164))
- [0046cb518](https://github.com/quay/quay/commit/0046cb518c25c621841b015f243ebc7c38d98b89): bump moment-timezone from 0.4.1 to 0.5.35 in /config-tool/pkg/lib/editor ([#2158](https://github.com/quay/quay/issues/2158))
- [1e18a5466](https://github.com/quay/quay/commit/1e18a5466be500b628a1f5e3139afe193df776f0): bump ejs and webpack-bundle-analyzer in /config-tool/pkg/lib/editor ([#2163](https://github.com/quay/quay/issues/2163))
- [5a0d40019](https://github.com/quay/quay/commit/5a0d400192c4dee9c20c7f8938cd64d415305960): bump jsrsasign from 10.1.13 to 10.5.25 in /config-tool/pkg/lib/editor ([#2161](https://github.com/quay/quay/issues/2161))
- [da0e6efdd](https://github.com/quay/quay/commit/da0e6efdd4bd2eb230a608d12b0fdcb0a9721c40): bump moment from 2.27.0 to 2.29.4 in /config-tool/pkg/lib/editor ([#2160](https://github.com/quay/quay/issues/2160))
- [9fbd49b37](https://github.com/quay/quay/commit/9fbd49b37b09e1c323b738f29eab1d4939af2579): bump jszip from 3.5.0 to 3.8.0 in /config-tool/pkg/lib/editor ([#2073](https://github.com/quay/quay/issues/2073))
- [743fa178a](https://github.com/quay/quay/commit/743fa178a1c5e9203590dcc4beed71467cbacd91): bump jquery from 1.12.4 to 3.5.0 in /config-tool/pkg/lib/editor ([#2075](https://github.com/quay/quay/issues/2075))
- [c31f8eeab](https://github.com/quay/quay/commit/c31f8eeab71e8254428dd522c5518a51204c888e): bump tqdm from 4.65.0 to 4.66.1 ([#2142](https://github.com/quay/quay/issues/2142))
- [48da4ccdb](https://github.com/quay/quay/commit/48da4ccdb249a6d2ace0e5c58952da8820d37b3a): bump [@types](https://github.com/types)/jest from 27.4.1 to 29.5.3 in /web ([#2144](https://github.com/quay/quay/issues/2144))
- [f25d99acb](https://github.com/quay/quay/commit/f25d99acb860b7f051a6684b06d11ff63991aa00): bump [@testing](https://github.com/testing)-library/user-event in /web ([#2147](https://github.com/quay/quay/issues/2147))
- [65b8037bd](https://github.com/quay/quay/commit/65b8037bd9285946ba94c821614d8760ad85e880): bump packaging from 21.3 to 23.1 ([#2141](https://github.com/quay/quay/issues/2141))
- [cffbedbf5](https://github.com/quay/quay/commit/cffbedbf544246c325ed7285f251d59efe00e88e): bump authlib from 1.2.0 to 1.2.1 ([#2143](https://github.com/quay/quay/issues/2143))
- [1548b6186](https://github.com/quay/quay/commit/1548b6186cc15f7221b09aa796f35cfd6f4b7f07): bump msrest from 0.6.21 to 0.7.1 ([#2125](https://github.com/quay/quay/issues/2125))
- [d2b8cdd40](https://github.com/quay/quay/commit/d2b8cdd40d1f5773618ee8139487a92cb4663ade): bump stripe from 5.2.0 to 5.5.0 ([#2127](https://github.com/quay/quay/issues/2127))
- [60083341e](https://github.com/quay/quay/commit/60083341e0637e545198464a860f69f95c5e9962): bump setuptools-scm[toml] from 4.1.2 to 7.1.0 ([#2124](https://github.com/quay/quay/issues/2124))
- [b31c95d39](https://github.com/quay/quay/commit/b31c95d399a4c5e7ccdbb30dd01be5ea1879a327): bump [@patternfly](https://github.com/patternfly)/react-icons from 4.93.6 to 4.93.7 in /web ([#2122](https://github.com/quay/quay/issues/2122))
- [1668d714f](https://github.com/quay/quay/commit/1668d714f0493eee16b71438a89d86c0358e1952): bump requests-file from 1.4.3 to 1.5.1 ([#2126](https://github.com/quay/quay/issues/2126))
- [13e14e7d5](https://github.com/quay/quay/commit/13e14e7d5e03544df7a77b2c63860d157058fd2c): bump typing-extensions from 4.0.1 to 4.7.1 ([#2123](https://github.com/quay/quay/issues/2123))
- [5c497a6af](https://github.com/quay/quay/commit/5c497a6affb1ec5767416c8ed13efbf1d97517a0): bump cryptography from 3.3.2 to 41.0.3 ([#2090](https://github.com/quay/quay/issues/2090))
- [14712ac7b](https://github.com/quay/quay/commit/14712ac7bc197242017cd42c1ea861cd6e9c8691): bump mini-css-extract-plugin from 2.6.1 to 2.7.6 in /web ([#2101](https://github.com/quay/quay/issues/2101))
- [8d4ed561f](https://github.com/quay/quay/commit/8d4ed561fa17374fbdd03e9ab0916c45d6024ca0): bump ts-jest from 26.5.6 to 29.1.1 in /web ([#2103](https://github.com/quay/quay/issues/2103))
- [356dea09f](https://github.com/quay/quay/commit/356dea09f137ee50698c6ced30a0786bfacef68a): bump semantic-version from 2.8.4 to 2.10.0 ([#2099](https://github.com/quay/quay/issues/2099))
- [0da495f5f](https://github.com/quay/quay/commit/0da495f5ff7ef696aae0dddd28531373822045e9): bump cryptography and pyOpenSSL (PROJQUAY-5120) ([#2086](https://github.com/quay/quay/issues/2086))
- [9c4f0be88](https://github.com/quay/quay/commit/9c4f0be885819394572e5edcd03754ba2802c42c): bump golang.org/x/net (PROJQUAY-5339) ([#2091](https://github.com/quay/quay/issues/2091))
- [b9262fd9c](https://github.com/quay/quay/commit/b9262fd9c54b93a332f6ae7d3d68a2e1823e701f): bump pbr from 5.10.0 to 5.11.1 ([#2050](https://github.com/quay/quay/issues/2050))
- [8d9a5bc75](https://github.com/quay/quay/commit/8d9a5bc752a2e8ce128c9c9a876604a805f7aed7): bump axios from 0.27.2 to 1.4.0 in /web ([#2047](https://github.com/quay/quay/issues/2047))
- [a175f9dc9](https://github.com/quay/quay/commit/a175f9dc900a643e57cbece68f190982ddf0d01d): bump recoil from 0.7.2 to 0.7.7 in /web ([#2045](https://github.com/quay/quay/issues/2045))
- [6c1f49729](https://github.com/quay/quay/commit/6c1f49729d1190dcac27c22957d9e0e9780d7f99): bump certifi from 2022.12.7 to 2023.7.22 ([#2061](https://github.com/quay/quay/issues/2061))
- [82f1a2173](https://github.com/quay/quay/commit/82f1a2173d95d66194ce1c03f1246d8fd964571b): bump config-tool to v0.1.21 ([#2051](https://github.com/quay/quay/issues/2051))
- [81a236de5](https://github.com/quay/quay/commit/81a236de5f38d1e5e5035ec95618b194087d4275): bump minimatch, recursive-readdir and serve in /web ([#1686](https://github.com/quay/quay/issues/1686))
- [9ddc60edf](https://github.com/quay/quay/commit/9ddc60edf81dfe2ed6b4fb3cf472d1692a7360e3): bump config-tool to v0.1.20 ([#2039](https://github.com/quay/quay/issues/2039))
- [31bc720a6](https://github.com/quay/quay/commit/31bc720a6a77eb4a6bf40bcce646f04e889a091c): bump [@patternfly](https://github.com/patternfly)/react-charts in /web ([#2034](https://github.com/quay/quay/issues/2034))
- [700adb74c](https://github.com/quay/quay/commit/700adb74ce2982b7908a2c9c682d285a9b9e0717): bump reportlab from 3.5.55 to 3.6.13 (PROJQUAY-5691) ([#2000](https://github.com/quay/quay/issues/2000))
- [a1b416d06](https://github.com/quay/quay/commit/a1b416d06e216e560f5d2adf065128b43f80c56f): bump word-wrap from 1.2.3 to 1.2.4 in /web ([#2018](https://github.com/quay/quay/issues/2018))
- [b77f5fefb](https://github.com/quay/quay/commit/b77f5fefb92c999008cba6a3d48111d3ba0db00a): bump semver from 5.7.1 to 5.7.2 in /web ([#2012](https://github.com/quay/quay/issues/2012))
- [b1d36d34f](https://github.com/quay/quay/commit/b1d36d34f94a2655baca9cbf6ca00890961ddacb): bump grpcio from 1.46.3 to 1.53.0 ([#2003](https://github.com/quay/quay/issues/2003))
- [c0fcf2469](https://github.com/quay/quay/commit/c0fcf2469e7e58cc09048d6771e8d8e35e42dd7d): bump config-tool to v0.1.19 ([#2001](https://github.com/quay/quay/issues/2001))
- [9db821c89](https://github.com/quay/quay/commit/9db821c898af3d180253083863e8bd2b409279dd): bump pypdf2 from 1.27.6 to 1.27.9 ([#1998](https://github.com/quay/quay/issues/1998))
- [cb7b37912](https://github.com/quay/quay/commit/cb7b37912e5c5ee1ca5a49da1e1f9de466a5c3b4): bump requests from 2.27.1 to 2.31.0 ([#1899](https://github.com/quay/quay/issues/1899))
### Build(Deps-Dev)
- [4ebed1f5e](https://github.com/quay/quay/commit/4ebed1f5e1acca0fb57147a04453c3c684e7d4cd): bump webpack-merge from 5.9.0 to 5.10.0 in /web ([#2410](https://github.com/quay/quay/issues/2410))
- [0e51b040d](https://github.com/quay/quay/commit/0e51b040d427668d27536616222d12f24e7b3507): bump ts-loader from 9.4.4 to 9.5.0 in /web ([#2388](https://github.com/quay/quay/issues/2388))
- [f74d04812](https://github.com/quay/quay/commit/f74d04812456027fc4751fc55e2c7218ef9747d3): bump types-docutils from 0.17.1 to 0.20.0.3 ([#2376](https://github.com/quay/quay/issues/2376))
- [eaee1d6a7](https://github.com/quay/quay/commit/eaee1d6a7b7a104bff8cf69151b427e779fc9a6d): bump tsconfig-paths-webpack-plugin from 3.5.2 to 4.1.0 in /web ([#2298](https://github.com/quay/quay/issues/2298))
- [3dbf7ce03](https://github.com/quay/quay/commit/3dbf7ce031004729645d168181245236d7f3ec16): bump types-tzlocal from 3.0.0 to 5.1.0.0 ([#2370](https://github.com/quay/quay/issues/2370))
- [a88835073](https://github.com/quay/quay/commit/a888350739ff7cd6626a612f1d0691e337bb4599): bump types-html5lib from 1.1.11.14 to 1.1.11.15 ([#2366](https://github.com/quay/quay/issues/2366))
- [02b270d30](https://github.com/quay/quay/commit/02b270d3094a998abe49e876658522f5ba80e41b): bump types-python-dateutil from 2.8.2 to 2.8.19.14 ([#2368](https://github.com/quay/quay/issues/2368))
- [26ab11669](https://github.com/quay/quay/commit/26ab11669c0d067b6e7a2c69a85b5246d37ea900): bump types-boto from 2.49.2 to 2.49.18.9 ([#2361](https://github.com/quay/quay/issues/2361))
- [3b48cf372](https://github.com/quay/quay/commit/3b48cf372e3a43cf55d67b0baddb2de347de7cc4): bump types-setuptools from 57.4.2 to 68.2.0.0 ([#2363](https://github.com/quay/quay/issues/2363))
- [90d36a041](https://github.com/quay/quay/commit/90d36a04184d698986d7cf675e6317824c409975): bump types-freezegun from 1.1.2 to 1.1.10 ([#2359](https://github.com/quay/quay/issues/2359))
- [1b016de4f](https://github.com/quay/quay/commit/1b016de4f311abe897994ce3022fcfded04e8e37): bump types-stripe from 3.5.2.10 to 3.5.2.14 ([#2352](https://github.com/quay/quay/issues/2352))
- [31400f498](https://github.com/quay/quay/commit/31400f4983c06bb9326166cd5490d998ac4ba3aa): bump termcolor from 1.1.0 to 2.3.0 ([#2344](https://github.com/quay/quay/issues/2344))
- [37078841a](https://github.com/quay/quay/commit/37078841aa9cd8831ca36cf61d6201a37879f678): bump types-pytz from 2021.3.0 to 2023.3.1.1 ([#2342](https://github.com/quay/quay/issues/2342))
- [f4c458148](https://github.com/quay/quay/commit/f4c458148abeade6a7934963c6d61a5133b946bb): bump types-ipaddress from 1.0.1 to 1.0.8 ([#2339](https://github.com/quay/quay/issues/2339))
- [94e019b9c](https://github.com/quay/quay/commit/94e019b9c592c54b026d83d6c244c56974ffbeba): bump types-six from 1.16.2 to 1.16.21.9 ([#2333](https://github.com/quay/quay/issues/2333))
- [95196162e](https://github.com/quay/quay/commit/95196162e3ab8ef42ad75a98ce0b851c2835fe99): bump moto from 4.1.4 to 4.2.5 ([#2330](https://github.com/quay/quay/issues/2330))
- [927de34f9](https://github.com/quay/quay/commit/927de34f96b50d3b13340c86857913473ca08906): bump types-mock from 4.0.3 to 5.1.0.2 ([#2328](https://github.com/quay/quay/issues/2328))
- [68ef32a55](https://github.com/quay/quay/commit/68ef32a55bf8df18b211a8c9b22a91dc02fa5ee9): bump types-deprecated from 1.2.3 to 1.2.9.3 ([#2315](https://github.com/quay/quay/issues/2315))
- [fb735b5fa](https://github.com/quay/quay/commit/fb735b5fa588a533a5e89db051719cbbf3b18267): bump parameterized from 0.8.1 to 0.9.0 ([#2312](https://github.com/quay/quay/issues/2312))
- [eeff86cc4](https://github.com/quay/quay/commit/eeff86cc4f62320b7f39bbdb62d5499e02153bb3): bump types-beautifulsoup4 from 4.12.0.5 to 4.12.0.6 ([#2288](https://github.com/quay/quay/issues/2288))
- [31e435c66](https://github.com/quay/quay/commit/31e435c66ff3841fc29c63e6354930283b052554): bump postcss from 8.4.29 to 8.4.31 in /config-tool/pkg/lib/editor ([#2284](https://github.com/quay/quay/issues/2284))
- [0349923fc](https://github.com/quay/quay/commit/0349923fcece1d1baf8c51a4b94b2f7f08c89df3): bump prettier from 3.0.2 to 3.0.3 in /web ([#2272](https://github.com/quay/quay/issues/2272))
- [5e3f13299](https://github.com/quay/quay/commit/5e3f13299289dcf12a0a52beea78234fc6084081): bump axios-mock-adapter from 1.20.0 to 1.22.0 in /web ([#2222](https://github.com/quay/quay/issues/2222))
- [d50fef9e6](https://github.com/quay/quay/commit/d50fef9e603bf6d8ca0dcdafb77c9224c32814cb): bump json5 from 1.0.1 to 1.0.2 in /config-tool/pkg/lib/editor ([#2211](https://github.com/quay/quay/issues/2211))
- [a0e1f4ae5](https://github.com/quay/quay/commit/a0e1f4ae5341562c683c439ef5071c78f70cd70f): bump css-minimizer-webpack-plugin from 3.4.1 to 5.0.1 in /web ([#2239](https://github.com/quay/quay/issues/2239))
- [0ff7862df](https://github.com/quay/quay/commit/0ff7862df8b0e56227547e6c468191c7d0261b10): bump eslint from 8.48.0 to 8.49.0 in /web ([#2220](https://github.com/quay/quay/issues/2220))
- [c7f9bc048](https://github.com/quay/quay/commit/c7f9bc048326c0ba3166dcd2ebfd567c3c6c0a66): bump eslint-plugin-import from 2.28.0 to 2.28.1 in /web ([#2203](https://github.com/quay/quay/issues/2203))
- [ac0a0e7cc](https://github.com/quay/quay/commit/ac0a0e7ccfe25f452bd2443819f648ef74a9ede8): bump httmock from 1.3.0 to 1.4.0 ([#2200](https://github.com/quay/quay/issues/2200))
- [5c5f45f5e](https://github.com/quay/quay/commit/5c5f45f5e06a975106ed67d32be924c5fb861c81): bump webpack-merge from 5.8.0 to 5.9.0 in /web ([#2204](https://github.com/quay/quay/issues/2204))
- [109bc965e](https://github.com/quay/quay/commit/109bc965e2e1ca2d4999eadc4d21a9de998156ae): bump eslint from 8.13.0 to 8.48.0 in /web ([#2206](https://github.com/quay/quay/issues/2206))
- [706a873db](https://github.com/quay/quay/commit/706a873db13cb75fd795b446e5febda8e2761af6): bump prettier from 2.6.2 to 3.0.2 in /web ([#2146](https://github.com/quay/quay/issues/2146))
- [e400a0c22](https://github.com/quay/quay/commit/e400a0c22c5f89dd35d571654b13d262b1f6e3b3): bump source-map-loader from 0.1.5 to 1.1.3 in /config-tool/pkg/lib/editor ([#2181](https://github.com/quay/quay/issues/2181))
- [0e75ffa34](https://github.com/quay/quay/commit/0e75ffa34230a6749543f6cea61d258443ed19a1): bump svg-url-loader from 7.1.1 to 8.0.0 in /web ([#2176](https://github.com/quay/quay/issues/2176))
- [72ae94ea7](https://github.com/quay/quay/commit/72ae94ea7f230fb1670e5d69831704336c1b981a): bump angular-mocks and [@types](https://github.com/types)/angular-mocks in /config-tool/pkg/lib/editor ([#2172](https://github.com/quay/quay/issues/2172))
- [d51dae5f2](https://github.com/quay/quay/commit/d51dae5f21cce5fb1d1f49e4b078fd5fb24e74dd): bump webpack-cli from 3.3.9 to 4.10.0 in /config-tool/pkg/lib/editor ([#2170](https://github.com/quay/quay/issues/2170))
- [4fcc2c942](https://github.com/quay/quay/commit/4fcc2c9427c2981b53c58be5d190206f43ab6ac5): bump qs in /config-tool/pkg/lib/editor ([#2072](https://github.com/quay/quay/issues/2072))
- [ceac5375a](https://github.com/quay/quay/commit/ceac5375a5cf31a1739cb52b80145f6c710abe1f): bump eslint-config-prettier in /web ([#2145](https://github.com/quay/quay/issues/2145))
- [4594d6475](https://github.com/quay/quay/commit/4594d64758a5a850ec39d078f0c547ebe1b5d151): bump style-loader from 3.3.1 to 3.3.3 in /web ([#2119](https://github.com/quay/quay/issues/2119))
- [79a49be3c](https://github.com/quay/quay/commit/79a49be3c1d630f3ea89825146005318fc147eb2): bump eslint-plugin-react-hooks in /web ([#2118](https://github.com/quay/quay/issues/2118))
- [6dbf6f162](https://github.com/quay/quay/commit/6dbf6f1627a90e29a2fbf07b6f48d879f4278481): bump css-loader from 6.7.1 to 6.8.1 in /web ([#2121](https://github.com/quay/quay/issues/2121))
- [24da49544](https://github.com/quay/quay/commit/24da495449d89914f0cc6af895b36fdb1ceab5ac): bump eslint-plugin-jsx-a11y from 6.5.1 to 6.7.1 in /web ([#2100](https://github.com/quay/quay/issues/2100))
- [8e0ca32c8](https://github.com/quay/quay/commit/8e0ca32c8fc90cd7cb8b535297c8bf2142eae5fd): bump webpack-cli from 4.9.2 to 5.1.4 in /web ([#2102](https://github.com/quay/quay/issues/2102))
- [8c4d37a4e](https://github.com/quay/quay/commit/8c4d37a4e875eb50e61d018053b4ba0264f0aeab): bump word-wrap in /config-tool/pkg/lib/editor ([#2074](https://github.com/quay/quay/issues/2074))
- [c8b788f1c](https://github.com/quay/quay/commit/c8b788f1ca33f3e1de00d8510197ca5bd50b5152): bump sass from 1.51.0 to 1.64.1 in /web ([#2048](https://github.com/quay/quay/issues/2048))
- [0bf9269e6](https://github.com/quay/quay/commit/0bf9269e607679d8ad7dcdaf514440fc010c656f): bump terser-webpack-plugin from 5.3.3 to 5.3.9 in /web ([#2046](https://github.com/quay/quay/issues/2046))
- [f8bb624a1](https://github.com/quay/quay/commit/f8bb624a13dde24eeaf174259ebd0bf215aa8613): bump eslint-plugin-import from 2.26.0 to 2.28.0 in /web ([#2067](https://github.com/quay/quay/issues/2067))
- [f30eefb5a](https://github.com/quay/quay/commit/f30eefb5a4045143562f95dab203bede860559e5): bump ts-node from 10.7.0 to 10.9.1 in /web ([#2033](https://github.com/quay/quay/issues/2033))
- [a653e147d](https://github.com/quay/quay/commit/a653e147d7cba50fc21becb867c81f5bea1667c1): bump types-cryptography from 3.3.7 to 3.3.23.2 ([#2030](https://github.com/quay/quay/issues/2030))
- [e4f610491](https://github.com/quay/quay/commit/e4f610491021f8e7438b4edad9bd5e2a06c55825): bump ts-loader from 9.3.0 to 9.4.4 in /web ([#2031](https://github.com/quay/quay/issues/2031))
- [8d5fa6ffd](https://github.com/quay/quay/commit/8d5fa6ffd6ebec2f5887c966327f97ab306120c1): bump eslint-plugin-react from 7.29.4 to 7.33.0 in /web ([#2032](https://github.com/quay/quay/issues/2032))
- [fb9ea5f1c](https://github.com/quay/quay/commit/fb9ea5f1ca65268b42513420293d51e096b30bb6): bump webpack from 5.72.1 to 5.76.0 in /web ([#1787](https://github.com/quay/quay/issues/1787))
### Chore
- [636f31af8](https://github.com/quay/quay/commit/636f31af8b5b211c87d5ee8750fa2ed3429d4bbb): add build dependencies for build dependencies ([#2396](https://github.com/quay/quay/issues/2396))
- [cd4449740](https://github.com/quay/quay/commit/cd4449740842ec4f606222fc1accdd9687e76a31): add hack/update-requirements-build.sh ([#2384](https://github.com/quay/quay/issues/2384))
- [6c1869288](https://github.com/quay/quay/commit/6c1869288c67e1155b03ad5ed62b45b22864267f): update dependabot.yml ([#2329](https://github.com/quay/quay/issues/2329))
- [3d896ba12](https://github.com/quay/quay/commit/3d896ba125880961ad54529a5dec070d4e2b205e): add requirements-build.txt ([#2321](https://github.com/quay/quay/issues/2321))
- [57d9daab6](https://github.com/quay/quay/commit/57d9daab6095e822a15955d48c5af4a05b0d2460): enable dependabot for config-tool ([#2285](https://github.com/quay/quay/issues/2285))
- [5dbdd3783](https://github.com/quay/quay/commit/5dbdd378385d011db4e13a34aac1852309916765): add tests for blobupload ([#2216](https://github.com/quay/quay/issues/2216))
- [44d24a259](https://github.com/quay/quay/commit/44d24a259e53bad8a62d5a3a831bc9d14685c822): remove cached data from the final image ([#2275](https://github.com/quay/quay/issues/2275))
- [41d49eb6a](https://github.com/quay/quay/commit/41d49eb6a487a8841d342c3895354b371f9bcf10): preinstall grpcio for Z ([#2263](https://github.com/quay/quay/issues/2263))
- [6bdb1147a](https://github.com/quay/quay/commit/6bdb1147a05e659832c465a943b6197bfd6eb34a): fix missing grpc build with openssl for Z ([#2262](https://github.com/quay/quay/issues/2262))
- [e1e98e963](https://github.com/quay/quay/commit/e1e98e96319b2949496a5983713a8ba63b13b389): fix failing nightly and also use ssh action for ppc64le ([#2261](https://github.com/quay/quay/issues/2261))
- [912f99c17](https://github.com/quay/quay/commit/912f99c174aa659b49a2c464b3c8df6d634f85bc): add **/node_modules to dockerignore ([#2258](https://github.com/quay/quay/issues/2258))
- [ef1b4a97b](https://github.com/quay/quay/commit/ef1b4a97b05103e7b2259fddef325fd9ab98745c): make eslint to ignore css files ([#2243](https://github.com/quay/quay/issues/2243))
- [7ab69bed6](https://github.com/quay/quay/commit/7ab69bed6be00735fc55cec4c6d28bf118fe0856): don't chmod on every file in Dockerfile ([#2233](https://github.com/quay/quay/issues/2233))
- [72f7c64ed](https://github.com/quay/quay/commit/72f7c64ed6511ba9c0c140eb76aa99a765e6b393): update werkzeug and related package versions (PROJQUAY-5098) ([#1982](https://github.com/quay/quay/issues/1982))
- [fb29b5258](https://github.com/quay/quay/commit/fb29b52581cd33c4c9184bcff726de55651d107e): add /config-tool/pkg/lib/editor to dependabot.yml ([#2165](https://github.com/quay/quay/issues/2165))
- [bda3de656](https://github.com/quay/quay/commit/bda3de656b1e46be46daabfcf17cfc2f731d4936): remove set buildx rc version as not needed anymore ([#2162](https://github.com/quay/quay/issues/2162))
- [5f63b3a7b](https://github.com/quay/quay/commit/5f63b3a7bb878c0393a24e313cc9b180b8885ccd): drop deprecated tables and remove unused code (PROJQUAY-522) ([#2089](https://github.com/quay/quay/issues/2089))
- [e72773bbc](https://github.com/quay/quay/commit/e72773bbce80b9f2422e66739b0d030137313e80): add cypress tests for config-tool ([#2152](https://github.com/quay/quay/issues/2152))
- [5c8715400](https://github.com/quay/quay/commit/5c8715400930fcb386529b130ba06c9b590cd5c7): upload coverage reports to Codecov ([#2150](https://github.com/quay/quay/issues/2150))
- [cf687a619](https://github.com/quay/quay/commit/cf687a619f27eebb052aaf15a230719a4e31e732): fix s390x nightly ci ([#2138](https://github.com/quay/quay/issues/2138))
- [35d270858](https://github.com/quay/quay/commit/35d2708583ec3bcf3252c23f6925889371116b28): fix ppc64le nightly test run ([#2134](https://github.com/quay/quay/issues/2134))
- [f7d08df9e](https://github.com/quay/quay/commit/f7d08df9eb2664b7cbc1e3b52a31d556433ba7b5): remove husky ([#2130](https://github.com/quay/quay/issues/2130))
- [4363c5166](https://github.com/quay/quay/commit/4363c516677af78124c58cf531844e1128ebaea4): run pre-commit checks only on pull requests ([#2129](https://github.com/quay/quay/issues/2129))
- [b051a00c9](https://github.com/quay/quay/commit/b051a00c9ce2ae51c404ca32ac249c4c6e52896d): fix build of PyYAML on linux/ppc64le ([#2109](https://github.com/quay/quay/issues/2109))
- [20845a136](https://github.com/quay/quay/commit/20845a136f31a2206af22f947a085d0a973e4736): Remove reference to Image table from the backfill replication script ([#2110](https://github.com/quay/quay/issues/2110))
- [309c007b0](https://github.com/quay/quay/commit/309c007b0f3efedcc5111638845caa4d72f8236e): updated build-and-publish for s390x ([#2098](https://github.com/quay/quay/issues/2098))
- [e5d7fc57a](https://github.com/quay/quay/commit/e5d7fc57a64413cad59668056297b423dc014ddf): Run pre-commit checks on pull requests ([#1978](https://github.com/quay/quay/issues/1978))
- [5e76a528e](https://github.com/quay/quay/commit/5e76a528e44993b70ae9f86f03533665b048ff4f): Add build dependency for reportlab ([#2087](https://github.com/quay/quay/issues/2087))
- [17c949595](https://github.com/quay/quay/commit/17c94959521e0ec347530228aaedec4395ff5f34): Reformat python scripts in config-tool
- [efc3206da](https://github.com/quay/quay/commit/efc3206da7b4c57b9ffc51df767bd6136c61dcff): Merge config-tool/.github into .github
- [02463a7e1](https://github.com/quay/quay/commit/02463a7e1ae70f35b333ebba40fd51e59fcf3c6d): Rename github.com/quay/config-tool to github.com/quay/quay/config-tool
- [9aa07cc0d](https://github.com/quay/quay/commit/9aa07cc0dcfef8b45ad5fa4a87bbf810bd0376dd): Use config-tool from this repo
- [7a487644e](https://github.com/quay/quay/commit/7a487644e1c121d132d00023c8157658684b8704): use isinstance to check instance type ([#2068](https://github.com/quay/quay/issues/2068))
- [c1a5fcebb](https://github.com/quay/quay/commit/c1a5fcebbe8e61374cb5471d535a8602321f3bfc): Bump pushgateway to 1.6.0 (PROJQUAY-5874) ([#2040](https://github.com/quay/quay/issues/2040))
- [4a816c765](https://github.com/quay/quay/commit/4a816c765d4fd961a029e13e0ee6fab5695a80e1): Add build dependencies for lxml 4.9.2 ([#2053](https://github.com/quay/quay/issues/2053))
- [8f8fff74f](https://github.com/quay/quay/commit/8f8fff74f3cc78389e33f24174e0d918530c844b): Do not require ticket for build(deps-dev) ([#2037](https://github.com/quay/quay/issues/2037))
- [ab13b4ce2](https://github.com/quay/quay/commit/ab13b4ce24f9badf5a52bb699ad226755539b44f): Add config for dependabot ([#2029](https://github.com/quay/quay/issues/2029))
- [2fbc7a09f](https://github.com/quay/quay/commit/2fbc7a09f828932a7ef412d24ebe4f0094b57a73): Fix regexp in pull_request_linting.yaml ([#2026](https://github.com/quay/quay/issues/2026))
- [0555695e2](https://github.com/quay/quay/commit/0555695e218342c51fe8da08c30ab8da43d49f5e): Use stable Cython ([#2021](https://github.com/quay/quay/issues/2021))
- [1b00005fb](https://github.com/quay/quay/commit/1b00005fb41cbbde295ad2c15de7be7625b0269d): Use latest go-toolset for config-tool ([#2019](https://github.com/quay/quay/issues/2019))
- [ae53ae8bd](https://github.com/quay/quay/commit/ae53ae8bd249a0dd75e95f44d00903245601b3ab): Bump PyYAML ([#2017](https://github.com/quay/quay/issues/2017))
- [380aa7770](https://github.com/quay/quay/commit/380aa7770c3ee9ec50e5ccb12ab85f87c52a665a): Use conventional-commit-checker-action for Jira check (PROJQUAY-5672) ([#1990](https://github.com/quay/quay/issues/1990))
- [ea49bb53a](https://github.com/quay/quay/commit/ea49bb53a33db3153be403b30ab045f563f24849): Bump mypy ([#1962](https://github.com/quay/quay/issues/1962))
- [64fe64fda](https://github.com/quay/quay/commit/64fe64fda24161174a34894cb4c62f1f647c8995): Updated checks for s390x ZVSI builder ([#1987](https://github.com/quay/quay/issues/1987))
- [d622a788d](https://github.com/quay/quay/commit/d622a788d72e1783cf1b249d6376d066b61e1e2f): Unhandled exceptions should not occur during OCI conformance tests ([#1984](https://github.com/quay/quay/issues/1984))
- [6c26a591e](https://github.com/quay/quay/commit/6c26a591e3701031ba4ee5f730edcfcb8a08a168): updated secrets and added status of ZVSI ([#1981](https://github.com/quay/quay/issues/1981))
- [13351ac6b](https://github.com/quay/quay/commit/13351ac6b79386eb9b285eabd873cabf98185abe): Bump dependencies that cause syntax warnings (PROJQUAY-5650) ([#1976](https://github.com/quay/quay/issues/1976))
- [e317abc3e](https://github.com/quay/quay/commit/e317abc3e61830f526447fddda83469870ac3251): Bump gitleaks, add isort and lint-staged to pre-commit ([#1963](https://github.com/quay/quay/issues/1963))
- [d48df9b25](https://github.com/quay/quay/commit/d48df9b251ef929923d295e3905832c9e552edf7): deprecate image table support (PROJQUAY-522) ([#1841](https://github.com/quay/quay/issues/1841))
- [6d7c6d733](https://github.com/quay/quay/commit/6d7c6d73327ec521550ca95daa7f5defb83e335f): Use buildx v0.11.0-rc2 ([#1960](https://github.com/quay/quay/issues/1960))
- [3b5880417](https://github.com/quay/quay/commit/3b58804172c56da7f17fda74a9b8962b6e14c2a1): Get REGISTRY from GitHub secrets ([#1958](https://github.com/quay/quay/issues/1958))
- [bad80f11e](https://github.com/quay/quay/commit/bad80f11edb13ebbcb2dc0c0e725b8fc39621c7d): Disable provenance for Quay images ([#1955](https://github.com/quay/quay/issues/1955))
- [1a96bd2f2](https://github.com/quay/quay/commit/1a96bd2f299f1199436a264f0d3afb8ff6f1ab60): updated s390x builder ([#1931](https://github.com/quay/quay/issues/1931))
### Chore: Fix Isort Config And Remove `Isort
- [84fa795ae](https://github.com/quay/quay/commit/84fa795ae7567a0e249c5e50fe0e16dd8a8897ae): skip_file` ([#2196](https://github.com/quay/quay/issues/2196))
### Compliance
- [8314a5851](https://github.com/quay/quay/commit/8314a5851564025ed353cb968bcd5e3ddc4cb432): Update export hold email (PROJQUAY-6024) ([#2230](https://github.com/quay/quay/issues/2230))
### Config
- [eede634af](https://github.com/quay/quay/commit/eede634af92c09c3f9f4e363d5f3a16558e1521d): updating GeoLite2-Country (PROJQUAY-6023) ([#2218](https://github.com/quay/quay/issues/2218))
- [e62241428](https://github.com/quay/quay/commit/e622414280f4760fe449800b0429eb84f71271b5): Enable notifications for new indexes by default (PROJQUAY-5682) ([#1993](https://github.com/quay/quay/issues/1993))
### Core
- [700884f46](https://github.com/quay/quay/commit/700884f462828f406dea64cc381ddc7e595d7374): fix nightly test failures ([#2133](https://github.com/quay/quay/issues/2133))
### Data
- [ff68f86c9](https://github.com/quay/quay/commit/ff68f86c90f1931675ff3d2655287683c518cdc7): Fix error getting tag while calculating scan results SLO ([#1952](https://github.com/quay/quay/issues/1952))
### Database
- [d47cea46f](https://github.com/quay/quay/commit/d47cea46fa99eb01151fe50942a67d63dd6e77b3): remove foreign key constraints from deprecated tables (PROJQUAY-4879) ([#1348](https://github.com/quay/quay/issues/1348))
### Deploy
- [848ed3c33](https://github.com/quay/quay/commit/848ed3c333d1f85b2c3b9ca7805534d4718263de): update configmap for slo dashboard (PROJQUAY-6221) ([#2419](https://github.com/quay/quay/issues/2419))
- [ee2e12abd](https://github.com/quay/quay/commit/ee2e12abd4413c6df12c892be6aba7239b8d37f1): Add a startup probe to the py3 deployment (PROJQUAY-522) ([#2149](https://github.com/quay/quay/issues/2149))
### Documentation
- [b42f2d7a2](https://github.com/quay/quay/commit/b42f2d7a23a2373300a5dc04a6b87ee56acf4a7a): Change tag template link location for build triggers (PROJQUAY-6044) ([#2234](https://github.com/quay/quay/issues/2234))
### Feat(Config-Tool)
- [9ab64f205](https://github.com/quay/quay/commit/9ab64f205239994ce003578ca242e89af0f49a49): add SSL client authentication (PROJQUAY-2417) ([#2157](https://github.com/quay/quay/issues/2157))
### Federationuser(Ldap)
- [4719f46c2](https://github.com/quay/quay/commit/4719f46c2c837714e6a89cde4358b9de13e96563): adding keepalive settings for LDAP connections (PROJQUAY-5137) ([#1975](https://github.com/quay/quay/issues/1975))
### Fix
- [1643b40c3](https://github.com/quay/quay/commit/1643b40c3a448d5405d2272255cb6b42179464c9): Pass CONTAINER_RUNTIME to quay-builder (PROJQUAY-5910) ([#2096](https://github.com/quay/quay/issues/2096))
### Frontend
- [02feee3ef](https://github.com/quay/quay/commit/02feee3efe1539dfe0b364e3261251130360c6bd): Change frontend name so that correct paths will be generated (RHCLOUD-28385) ([#2244](https://github.com/quay/quay/issues/2244))
### Geo-Rep
- [88fd1bae9](https://github.com/quay/quay/commit/88fd1bae9a12428d715d93e635e3d60ea84d1846): Initialize features from config in util script (PROJQUAY-5627) ([#1966](https://github.com/quay/quay/issues/1966))
- [2d93fc7cd](https://github.com/quay/quay/commit/2d93fc7cd09236412a108b5f644a0470c9ac7c1e): Add util script to remove geo-rep location and corresponding image locations (PROJQUAY-4995) ([#1892](https://github.com/quay/quay/issues/1892))
### Georep
- [faa0315a0](https://github.com/quay/quay/commit/faa0315a04cf6eb8e55197d303f556974035464c): Add error handling for remove location script (PROJQUAY-5878) ([#2071](https://github.com/quay/quay/issues/2071))
### Georeplication
- [abfde5b9d](https://github.com/quay/quay/commit/abfde5b9d2cf7d7145e68a00c9274011b4fe0661): Enqueue blobs for replication on manifest list pushes (PROJQUAY-5256) ([#2212](https://github.com/quay/quay/issues/2212))
### Init(Postgresclientcerts)
- [324844bd5](https://github.com/quay/quay/commit/324844bd5ca0f18c20823e805814e4251de2912a): add Postgresql client certificate authentication (PROJQUAY-2417) ([#2156](https://github.com/quay/quay/issues/2156))
### Logs
- [3fd695cf8](https://github.com/quay/quay/commit/3fd695cf8627bddf04ad83e8ddcc4e6ca89bfb08): Add autologin to splunk's connect() to allow retries (PROJQUAY-5621) ([#1956](https://github.com/quay/quay/issues/1956))
- [f5be32d84](https://github.com/quay/quay/commit/f5be32d840822d8ce5fcaa303d3586bc25342172): ssl_ca_path should be optional (PROJQUAY-4993) ([#1913](https://github.com/quay/quay/issues/1913))
### Marketplace
- [685cbef1a](https://github.com/quay/quay/commit/685cbef1a2ad7bdf27a2ed6728814ea7576208b7): use get method for ebsAccountNumber lookup (PROJQUAY-6219) ([#2417](https://github.com/quay/quay/issues/2417))
### Oci
- [d193d90a0](https://github.com/quay/quay/commit/d193d90a0ef1bc14eef348d6f19dc6498180e405): Allow optional components in the image config to be set to "null" (PROJQUAY-5634) ([#1961](https://github.com/quay/quay/issues/1961))
### Pagination
- [f56382eeb](https://github.com/quay/quay/commit/f56382eeb96e7fafb7a3758954c54c0b43af3ccd): Fixing paginate for /api/v1/superuser/logs API ([#2006](https://github.com/quay/quay/issues/2006))
### Quota
- [2a672551f](https://github.com/quay/quay/commit/2a672551fc8bc55e2b59f3c9bfacb76f96692a66): prevent tag creation on rejected manifest (PROJQUAY-3906) ([#2247](https://github.com/quay/quay/issues/2247))
- [9a9355e5f](https://github.com/quay/quay/commit/9a9355e5f2202ed4c50184fdfc33ba8ce3e9cc14): adding indexes to the quota size tables (PROJQUAY-6048) ([#2268](https://github.com/quay/quay/issues/2268))
- [dcdf132fc](https://github.com/quay/quay/commit/dcdf132fceff9ac12acc5b0ce285b2474111084b): removing extra calls to get namespace quotas (PROJQUAY-6048) ([#2267](https://github.com/quay/quay/issues/2267))
- [d453882bd](https://github.com/quay/quay/commit/d453882bd0e2029e5d4b07f28514b79a55e2964b): fixing registry total worker failing to start (PROJQUAY-6010) ([#2217](https://github.com/quay/quay/issues/2217))
- [db4fc0412](https://github.com/quay/quay/commit/db4fc04124af1606af2f221ddf1fa59d5742ba30): disabling quota worker when running config editor (PROJQUAY-5925) ([#2131](https://github.com/quay/quay/issues/2131))
### Reconfigure
- [f013a27b6](https://github.com/quay/quay/commit/f013a27b6f37e842f1cef646f34a3a675513142d): Remove ca-bundle.crt and service-ca.crt (PROJQUAY-5233) ([#2231](https://github.com/quay/quay/issues/2231))
### Revert "Build(Deps)
- [e3c15efa3](https://github.com/quay/quay/commit/e3c15efa32b2927cf69e954f841a02ba2c3c99b9): bump tldextract from 2.2.2 to 3.6.0 ([#2310](https://github.com/quay/quay/issues/2310))" ([#2414](https://github.com/quay/quay/issues/2414))
- [cb9d068b8](https://github.com/quay/quay/commit/cb9d068b8eb96969aac029e74ffa379fa08abc1d): bump peewee from 3.13.1 to 3.16.3 ([#2323](https://github.com/quay/quay/issues/2323))" ([#2398](https://github.com/quay/quay/issues/2398))
- [4e88cd8b8](https://github.com/quay/quay/commit/4e88cd8b80478d3d481a02bfc53bc2900cdea7f9): bump pymysql from 0.9.3 to 1.1.0" ([#2397](https://github.com/quay/quay/issues/2397))
### Revert "Chore
- [93033cb42](https://github.com/quay/quay/commit/93033cb4276bc065e6e4023f38144edc3d0ca16e): Bump PyYAML ([#2017](https://github.com/quay/quay/issues/2017))" ([#2044](https://github.com/quay/quay/issues/2044))
- [284b10595](https://github.com/quay/quay/commit/284b10595b15c40a6c1c65c51eba40b860cb38b8): Use stable Cython ([#2021](https://github.com/quay/quay/issues/2021))" ([#2043](https://github.com/quay/quay/issues/2043))
- [6b0c22d5a](https://github.com/quay/quay/commit/6b0c22d5a769a4f67b2b726a3591672ed211df73): Bump dependencies that cause syntax warnings (PROJQUAY-5650) ([#1976](https://github.com/quay/quay/issues/1976))" ([#1983](https://github.com/quay/quay/issues/1983))
### Secscan
- [54fcfd14f](https://github.com/quay/quay/commit/54fcfd14f9b0b6632e0dffe0b5ade7216eb7708d): Cache clair vuln reports (PROJQUAY-6057) ([#2245](https://github.com/quay/quay/issues/2245))
- [8d0ee3865](https://github.com/quay/quay/commit/8d0ee3865ed6a60c9086a123dee032a4d8e1c906): fix metrics to track all request types to secscan service (PROJQUAY-3839) ([#2108](https://github.com/quay/quay/issues/2108))
- [93086fa58](https://github.com/quay/quay/commit/93086fa5888601996c7d4dfe4b936ed59c2ecd9c): update error from secscan delete (PROJQUAY-0000) ([#2077](https://github.com/quay/quay/issues/2077))
- [0ea482695](https://github.com/quay/quay/commit/0ea4826956b534b22e068e10c0112cce52f7c346): garbage collect manifests ([#1663](https://github.com/quay/quay/issues/1663))
### Secscan_model
- [50224e2dd](https://github.com/quay/quay/commit/50224e2dd1d5d37bb058887b82bed1aea024356c): attempt urldecoding `fixed_in_version` (PROJQUAY-5886) ([#2060](https://github.com/quay/quay/issues/2060))
### Setup
- [ce1c043e8](https://github.com/quay/quay/commit/ce1c043e8fab28ebc96bff4883d62160e4dba96f): Add models pkgs to setup.py (PROJQUAY-5414) ([#2002](https://github.com/quay/quay/issues/2002))
### Storage
- [3e9cff6cf](https://github.com/quay/quay/commit/3e9cff6cf314c3f8a08fbf0b47e71173c4a1e1d7): adding maximum_chunk_size_gb storage option (PROJQUAY-2679) ([#2186](https://github.com/quay/quay/issues/2186))
- [af97203ec](https://github.com/quay/quay/commit/af97203ec7815f075b2200d6af29d3c3c716e980): Check for request context before getting host header (PROJQUAY-5860) ([#2024](https://github.com/quay/quay/issues/2024))
- [8cacdf19b](https://github.com/quay/quay/commit/8cacdf19b2662e6add0b2613e0a423f4ec20c6d7): make cloudfront_distribution_org_overrides optional (PROJQUAY-5788) ([#2004](https://github.com/quay/quay/issues/2004))
- [c49077cff](https://github.com/quay/quay/commit/c49077cff641d03ef2891c396c54db5b28707a8b): Do nothing when completing chunked upload if chunk list is empty (PROJQUAY-5489) ([#2005](https://github.com/quay/quay/issues/2005))
- [a985bb6c2](https://github.com/quay/quay/commit/a985bb6c28949afb6043ac1b69a224e306f1f5df): Add Host header matching for multi CDN storage (PROJQUAY-5415) ([#1969](https://github.com/quay/quay/issues/1969))
### Superuser
- [6a39d59f6](https://github.com/quay/quay/commit/6a39d59f6514bc11fda300027fbabdbe88dac447): lowering page limit (PROJQUAY-5178) ([#1912](https://github.com/quay/quay/issues/1912))
### UI
- [f1f610246](https://github.com/quay/quay/commit/f1f6102464b409a3aafb4e6cdc6fefbf159a82a2): Delete normal user org by super user (PROJQUAY-5639) ([#1994](https://github.com/quay/quay/issues/1994))
- [6b9c0f725](https://github.com/quay/quay/commit/6b9c0f7259b28dee2fe126f196a1076325f58c82): Replace time to wait with event waits in cypress tests ([#1980](https://github.com/quay/quay/issues/1980))
- [00b3a02ef](https://github.com/quay/quay/commit/00b3a02ef088d1a30028b08ad0a4dbf3278f753b): Robot Accounts page perms fix (PROJQUAY-5487) ([#1977](https://github.com/quay/quay/issues/1977))
### Ui
- [2ec1eea34](https://github.com/quay/quay/commit/2ec1eea340524ad7cbdff8ef8d654d302c217772): fixing RobotAccount AddToTeam console error (PROJQUAY-6233) ([#2424](https://github.com/quay/quay/issues/2424))
- [88f40d9a5](https://github.com/quay/quay/commit/88f40d9a50ca9cf72febed79ed34b4a7c96a97fd): Implement drawer to add a new team member (PROJQUAY-6032) ([#2270](https://github.com/quay/quay/issues/2270))
- [72f0a895d](https://github.com/quay/quay/commit/72f0a895d48d2c4e3ef75f59869e9123c0ec63b3): Add organization and user account settings (PROJQUAY-4553) ([#2151](https://github.com/quay/quay/issues/2151))
- [5d5e7c16b](https://github.com/quay/quay/commit/5d5e7c16b13247723f09190f97e6a297ff9b2264): Add create new team button (PROJQUAY-5685) ([#2309](https://github.com/quay/quay/issues/2309))
- [81bf63474](https://github.com/quay/quay/commit/81bf63474942351422055f4cb4970284b6042f86): Add bulk deletion for default permissions (PROJQUAY-6093) ([#2336](https://github.com/quay/quay/issues/2336))
- [38fd992f3](https://github.com/quay/quay/commit/38fd992f305cb271f1481a3deaf87d80bc7b67e4): Fix styling conflict with RedHatInsights (PROJQUAY-6085) ([#2418](https://github.com/quay/quay/issues/2418))
- [fb5eb3fa0](https://github.com/quay/quay/commit/fb5eb3fa09974c31b0e4e56f77fbb4c2b7ec740a): Compact tables & extend page count to 20 (PROJQUAY-6183) ([#2412](https://github.com/quay/quay/issues/2412))
- [2b07f1afb](https://github.com/quay/quay/commit/2b07f1afbb2832ab03c96953c0ade34a6a1a6901): Update all Patternfly deprecated components (PROJQUAY-6085) ([#2401](https://github.com/quay/quay/issues/2401))
- [7a4074359](https://github.com/quay/quay/commit/7a40743593952f6ac48bb6bdbd7c80ebc0571878): Add missing props for create robot acocunt modal (PROJQUAY-6184) ([#2405](https://github.com/quay/quay/issues/2405))
- [ad6b1c836](https://github.com/quay/quay/commit/ad6b1c8367b62153e31e6785a805fa61de6561fd): fix for useTeams hook when data is null (PROJQUAY-6177) ([#2404](https://github.com/quay/quay/issues/2404))
- [27f1699b7](https://github.com/quay/quay/commit/27f1699b72c213033bce99dfcddc9ee70f2d3dd2): Add delay after write operations (PROJQUAY-6146) ([#2400](https://github.com/quay/quay/issues/2400))
- [033bcf677](https://github.com/quay/quay/commit/033bcf677217e89c4d1396b6264ea27d82d8d656): Upgrade to PatternFly v5 (PROJQUAY-6085) ([#2281](https://github.com/quay/quay/issues/2281))
- [48b300a8b](https://github.com/quay/quay/commit/48b300a8bfe2ad781bf938d64330ea01bde7b93c): adding alerts for robot account actions (PROJQUAY-5946) ([#2228](https://github.com/quay/quay/issues/2228))
- [e428d88a8](https://github.com/quay/quay/commit/e428d88a8aef17440bcf996e0cf4885ec5ea8a9a): combining robot account hooks into a single file (PROJQUAY-5945) ([#2266](https://github.com/quay/quay/issues/2266))
- [ff602c2ef](https://github.com/quay/quay/commit/ff602c2ef326526de0fa1c2ffaf5788bfc2e8263): adding robot account support for user namespace (PROJQUAY-5945) ([#2183](https://github.com/quay/quay/issues/2183))
- [b76fa5bc9](https://github.com/quay/quay/commit/b76fa5bc9fa8b1dde7ddcac861f8fa81d00292c3): Default Permissions tab (PROJQUAY-4570) ([#1856](https://github.com/quay/quay/issues/1856))
- [8a704ae26](https://github.com/quay/quay/commit/8a704ae26cb7f0c0e84fde175214900e70792980): Fix public path for console dot (PROJQUAY-5938) ([#2194](https://github.com/quay/quay/issues/2194))
- [59288733f](https://github.com/quay/quay/commit/59288733f97cb927f67e285834a23abc23f52aa1): Get public path form env variable (PROJQUAY-5938) ([#2193](https://github.com/quay/quay/issues/2193))
- [226684dfc](https://github.com/quay/quay/commit/226684dfc784b2cd549cf39aba5cc3184d015020): Teams and members (PROJQUAY-4569) ([#2007](https://github.com/quay/quay/issues/2007))
- [3ad946084](https://github.com/quay/quay/commit/3ad9460846cee83a23d4c4359f07e3cf2e91ab48): adding tag history panel (PROJQUAY-5720) ([#2115](https://github.com/quay/quay/issues/2115))
- [c62dae11b](https://github.com/quay/quay/commit/c62dae11b3aca8f5463edb287ced2ce8a02214a3): adding delete tag by row (PROJQUAY-5933) ([#2117](https://github.com/quay/quay/issues/2117))
- [36a78ade5](https://github.com/quay/quay/commit/36a78ade508e02cc431caaabf150e19c49b9cfe0): Robot Accounts tab fixes (PROJQUAY-5914) ([#2097](https://github.com/quay/quay/issues/2097))
- [a5d22fc4b](https://github.com/quay/quay/commit/a5d22fc4b06b6375f2abeb58b6610b5b1f40c007): adding set expiration tag option (PROJQUAY-5290) ([#2059](https://github.com/quay/quay/issues/2059))
- [62ce1574f](https://github.com/quay/quay/commit/62ce1574fa581cdf5a06172058c3e1683b18e5c4): adding edit labels tag operation (PROJQUAY-5290) ([#2028](https://github.com/quay/quay/issues/2028))
- [c8bc48e32](https://github.com/quay/quay/commit/c8bc48e3268656129d4b7c907e0bd35a4c9ffbd5): adding create tag option and generic alerts (PROJQUAY-5290) ([#1996](https://github.com/quay/quay/issues/1996))
- [65c1829b8](https://github.com/quay/quay/commit/65c1829b82960ff6b59aa0120478a71bdcdf2a43): displaying quota totals on user namespaces (PROJQUAY-5581) ([#1953](https://github.com/quay/quay/issues/1953))
- [d7864ed4e](https://github.com/quay/quay/commit/d7864ed4eeec57cdf9573b5d4cfadb33ba7ebb93): Add custom TOS support (PROJQUAY-5648) ([#1973](https://github.com/quay/quay/issues/1973))
- [3152b1021](https://github.com/quay/quay/commit/3152b1021e70061737c39f18f849c2755b77f08c): display sizes as base 2  (PROJQUAY-5524) ([#1968](https://github.com/quay/quay/issues/1968))
- [78598d6ab](https://github.com/quay/quay/commit/78598d6ab33c377979305229dc00ae8ee222c2cf): adding null check on dark logo ([#1942](https://github.com/quay/quay/issues/1942))
- [e97a3eb48](https://github.com/quay/quay/commit/e97a3eb48f083ace2ed47ee94eee43ebe3895d0b): changing quota configuration byte units to base 1000 (PROJQUAY-5595) ([#1939](https://github.com/quay/quay/issues/1939))
### User
- [dd96025ff](https://github.com/quay/quay/commit/dd96025ff56f92f87042655cd65302a9d49e8b98): Support custom LDAP memberOf attribute (PROJQUAY-5928) ([#2406](https://github.com/quay/quay/issues/2406))
### User(Robots)
- [67028af9e](https://github.com/quay/quay/commit/67028af9e22c2d5e3754e3700eaba8a71473eb50): disallow robot login and create (PROJQUAY-5968) ([#2155](https://github.com/quay/quay/issues/2155))
### [Redhat-3.10] Autoprune
- [3f7331794](https://github.com/quay/quay/commit/3f7331794d3668ca84eb4ccb1b8498beabc61518): validating input to autoprune policy (PROJQUAY-6230) ([#2461](https://github.com/quay/quay/issues/2461))
### [Redhat-3.10] Federationuser(Ldap)
- [8ecfd47f6](https://github.com/quay/quay/commit/8ecfd47f6a7ed1eb0321c789bc1730cb34ecf9b8): fixing keepalive settings for LDAP connections (PROJQUAY-5137) ([#2489](https://github.com/quay/quay/issues/2489))
### [Redhat-3.10] Secscan
- [db1c73682](https://github.com/quay/quay/commit/db1c7368253917b34650359774dcd2c9781e010c): enable gc for manifests by default (PROJQUAY-4126) ([#2486](https://github.com/quay/quay/issues/2486))
### [Redhat-3.10] Ui
- [304d35b86](https://github.com/quay/quay/commit/304d35b86def7bf6624a61e7585829df67307b23): Add form for repository state (PROJQUAY-5715) ([#2484](https://github.com/quay/quay/issues/2484))
- [026561ce9](https://github.com/quay/quay/commit/026561ce932b237494b0f773714222f6950db38c): allow current day to be selected for tag expiration (PROJQUAY-6262) ([#2466](https://github.com/quay/quay/issues/2466))
### Pull Requests
- Merge pull request [#2065](https://github.com/quay/quay/issues/2065) from dmage/merge-config-tool


<a name="v3.9.28"></a>
## [v3.9.28] - 2026-11-06
### Fix
- [f30824295](https://github.com/quay/quay/commit/f30824295a9221fbf9aa7270cef67d76a0eb6718): specify site packages path for extra CA certificates
### NO-ISSUE: Fix(Keyserver)
- [d495eaf78](https://github.com/quay/quay/commit/d495eaf7825b97a8d6a8844fef166a62f42ad49d): add validation to service key lifecycle operations
### [Redhat-3.9] PROJQUAY-13439: Fix(Deps)
- [67eb09e53](https://github.com/quay/quay/commit/67eb09e53dc053ce226628bfbb755b0278c3e6a2): bump pypdf, urllib3 and other CVE pins ([#7620](https://github.com/quay/quay/issues/7620))
### [Redhat-3.9] PROJQUAY-13456: Fix(Cve)
- [f2ecbe54f](https://github.com/quay/quay/commit/f2ecbe54fa0ba4601fc1ea7417e4739dcc4ba2e9): CVE-2026-101918 - PyJWT ([#7604](https://github.com/quay/quay/issues/7604))
### [Redhat-3.9] PROJQUAY-13525: Fix(Cve)
- [7d46a7364](https://github.com/quay/quay/commit/7d46a736491caa5ed7572dab5c40627eb68fdc59): bump proxy-addr to 2.0.8 ([#7940](https://github.com/quay/quay/issues/7940))
### [Redhat-3.9] PROJQUAY-13541: Fix(Deps)
- [9b0f54e45](https://github.com/quay/quay/commit/9b0f54e459b3ee2866d824000b8b235a58af29a3): bump cryptography to 50.0.0 and pyOpenSSL to 26.4.0 ([#7634](https://github.com/quay/quay/issues/7634))
### [Redhat-3.9] PROJQUAY-13573: Fix(Deps)
- [029e0d48b](https://github.com/quay/quay/commit/029e0d48b8892f6e43a5161521216b21669ed798): bump click to 8.3.3 ([#7659](https://github.com/quay/quay/issues/7659))
### [Redhat-3.9] PROJQUAY-13749
- [8c052ab04](https://github.com/quay/quay/commit/8c052ab04511efd565f0794f71e8d2a57c9df605): Fix for quay onboarding issue ([#7695](https://github.com/quay/quay/issues/7695))
### [Redhat-3.9] PROJQUAY-13832: Fix(Cve)
- [869c7aa75](https://github.com/quay/quay/commit/869c7aa757ded30a3f9bf107e2d5417e81bdfa5c): CVE-2026-112390 - bump pillow ([#7889](https://github.com/quay/quay/issues/7889))
### [Redhat-3.9] PROJQUAY-14104: Fix(Deps)
- [0979d944c](https://github.com/quay/quay/commit/0979d944cc75219633d7840fb05cd76004f46d2b): bump oauthlib to v4.0.0 ([#7927](https://github.com/quay/quay/issues/7927))
### Pull Requests
- Merge pull request [#51](https://github.com/quay/quay/issues/51) from Marcusk19/rosella-redhat-3.9
- Merge pull request [#34](https://github.com/quay/quay/issues/34) from Marcusk19/redhat-3.9-site-packages


<a name="v3.9.27"></a>
## [v3.9.27] - 2026-09-30
### PROJQUAY-12882: Fix(Cve)
- [816b72d03](https://github.com/quay/quay/commit/816b72d03b4629def4623ded7901b61fbb16c37c): bump lxml to 6.1.3 for CVE-2026-49825 ([#7296](https://github.com/quay/quay/issues/7296))
### PROJQUAY-12966: Fix(Cve)
- [6dabe9975](https://github.com/quay/quay/commit/6dabe9975b13f28b964a849ac4aec9efacc863cd): CVE-2026-84292 - bump fast-uri ([#7125](https://github.com/quay/quay/issues/7125))
### [Redhat-3.9] PROJQUAY-12832: Fix(Cve)
- [0c26642cb](https://github.com/quay/quay/commit/0c26642cbcfb54f7f004bfbd124e3fcd6b167dab): CVE-2026-54770 - bump WebOb to 1.8.11 ([#7204](https://github.com/quay/quay/issues/7204))
### [Redhat-3.9] PROJQUAY-12891: Fix(Cve): CVE-2026-59879
- [9de074d6f](https://github.com/quay/quay/commit/9de074d6ff60a81cd72c9b2b4c319d4bc7ccca57): Bump immutable to 5.1.9 ([#7120](https://github.com/quay/quay/issues/7120))
### [Redhat-3.9] PROJQUAY-12990: Fix(Cve): CVE-2026-82417
- [2c2718d90](https://github.com/quay/quay/commit/2c2718d908c35610fdf96af0492e4ebb705175a3): Bump qs to 6.16.0 ([#7184](https://github.com/quay/quay/issues/7184))
### [Redhat-3.9] PROJQUAY-13197: Fix(Cve)
- [468b8fa83](https://github.com/quay/quay/commit/468b8fa8301cad4998af4e2420b68107775e14da): bump compression to 1.8.2 ([#7314](https://github.com/quay/quay/issues/7314))

<a name="v3.9.26"></a>
## [v3.9.26] - 2026-09-04
### PROJQUAY-12750: Fix(Deps)
- [ff6800956](https://github.com/quay/quay/commit/ff6800956dad0f8c1bcbd12dfa9762562aabc3a4): update fast-uri to >=3.19 for CVE-2026-16221 ([#7032](https://github.com/quay/quay/issues/7032))
### [Redhat-3.9] NO-ISSUE: Fix(Ci)
- [5665b3215](https://github.com/quay/quay/commit/5665b3215cffa9242aea7010059f034e8915d6c1): pin s390x buildkit to v0.30.0 to avoid runc masking regression ([#6753](https://github.com/quay/quay/issues/6753))
### [Redhat-3.9] PROJQUAY-12427: Fix(Api)
- [09cad921f](https://github.com/quay/quay/commit/09cad921fda2e2c2dfa19df8b0607360c844ec72): hide robot account tokens from global readonly superusers ([#6864](https://github.com/quay/quay/issues/6864))
### [Redhat-3.9] PROJQUAY-12466: Fix(Cve)
- [809f3a587](https://github.com/quay/quay/commit/809f3a5879f23077443d6b6213c9fbe0942b1fc4): CVE-2026-69153 - postcss ([#6944](https://github.com/quay/quay/issues/6944))
### [Redhat-3.9] PROJQUAY-12468: Fix(Cve)
- [073c25b3e](https://github.com/quay/quay/commit/073c25b3e793be18951cba243b4ad88bf33cf015): CVE-2026-69152 - brace-expansion ([#6839](https://github.com/quay/quay/issues/6839))
### [Redhat-3.9] PROJQUAY-12481: Fix(Cve)
- [4e04b70c8](https://github.com/quay/quay/commit/4e04b70c8a96704d98a5e982502b89c2ba79a188): CVE-2026-44705 - tmp ([#6870](https://github.com/quay/quay/issues/6870))
### [Redhat-3.9] PROJQUAY-12517: Deps
- [e52b45b35](https://github.com/quay/quay/commit/e52b45b3578b34d4d97000339f254b3fa4c2e1df): Bump soupsieve to 2.8.4 ([#6884](https://github.com/quay/quay/issues/6884))
### [Redhat-3.9] PROJQUAY-12581: Fix(Cve)
- [fc67b7084](https://github.com/quay/quay/commit/fc67b7084c444e07978d6de8eeb6c8f2a4fb1913): CVE-2026-73089 - bump browserslist ([#6959](https://github.com/quay/quay/issues/6959))
### [Redhat-3.9] PROJQUAY-12586: Fix(Cve)
- [2fd64919d](https://github.com/quay/quay/commit/2fd64919db65a91637467b13188286f2b2bc7a22): CVE-2026-56852 - x/text bump ([#6853](https://github.com/quay/quay/issues/6853))
### [Redhat-3.9] PROJQUAY-12740: Fix(Cve)
- [7d398a798](https://github.com/quay/quay/commit/7d398a7983585291ee27590d8f0ef14c62905b9b): CVE-2026-67320 - bump axios to 1.19.0 ([#6927](https://github.com/quay/quay/issues/6927))
### [Redhat-3.9] PROJQUAY-12920: Fix(Cve)
- [42d6ea503](https://github.com/quay/quay/commit/42d6ea503ec825f3c75baac8b27caa7aec7ebd6d): CVE-2026-84375 - Bump js-yaml to 3.15.2/4.3.2 ([#7070](https://github.com/quay/quay/issues/7070))

<a name="v3.9.25"></a>
## [v3.9.25] - 2026-08-05
### PROJQUAY-12126: Chore(Deps)
- [a00545664](https://github.com/quay/quay/commit/a005456649c16678bb993312c946b1d1bc2cb751): override brace-expansion to address CVE-2026-13149 ([#6657](https://github.com/quay/quay/issues/6657))
### PROJQUAY-12217: Chore(Deps): Chore(Deps)
- [d75ba3776](https://github.com/quay/quay/commit/d75ba3776a3a8ef7f54c9bed1695edc8392da488): override js-yaml to address CVE-2026-59869 ([#6680](https://github.com/quay/quay/issues/6680))
### PROJQUAY-12352: Fix(Mirroring)
- [8bb1f7db8](https://github.com/quay/quay/commit/8bb1f7db8127d412f73f5d7bdb539d8a11ddae9f): prevent SSRF in repository sources ([#6724](https://github.com/quay/quay/issues/6724))
### [Redhat-3.9] PROJQUAY-12277: Chore(Deps)
- [0d1924c51](https://github.com/quay/quay/commit/0d1924c511d95d6ea1173137e77e99fb01cf79bc): upgrade pyasn1 from 0.6.3 to 0.6.4 for CVE-2026-59885 ([#6611](https://github.com/quay/quay/issues/6611))
### [Redhat-3.9] PROJQUAY-12329: Chore(Deps)
- [71cf59a90](https://github.com/quay/quay/commit/71cf59a90fd6a65a997dd51f0add4bd50ba89a78): Bump pillow to 12.3.0 ([#6627](https://github.com/quay/quay/issues/6627))

<a name="v3.9.24"></a>
## [v3.9.24] - 2026-07-14
### PROJQUAY-11706: Deps
- [5c3f112c5](https://github.com/quay/quay/commit/5c3f112c5ba781db2d87ec82eaebc0379a4e035d): Bump golang.org/x/net to version 0.55.0 ([#6346](https://github.com/quay/quay/issues/6346))
### PROJQUAY-12082: Fix(Cve)
- [9bf0aefa5](https://github.com/quay/quay/commit/9bf0aefa569d97531536c5336a3ba4105bfc5192): CVE-2026-13676 - FastUri ([#6361](https://github.com/quay/quay/issues/6361))
### [Redhat-3.9] NO-ISSUE: Chore(Config-Tool)
- [8b9f09246](https://github.com/quay/quay/commit/8b9f092462e14592eae9a87a34c237039cee6eec): update Go base image to 1… ([#6255](https://github.com/quay/quay/issues/6255))
### [Redhat-3.9] NO-ISSUE: Ci
- [a34995dc0](https://github.com/quay/quay/commit/a34995dc0e5d9dc7902b97684381541281abdb8b): move vpc sg rule cleanup to dedicated workflow job ([#6288](https://github.com/quay/quay/issues/6288))
### [Redhat-3.9] PROJQUAY-10894: Fix(Proxy)
- [4ef68c908](https://github.com/quay/quay/commit/4ef68c9086e1f9ee87a768ee3870d64b82d5beac): prevent SSRF in proxy cache upstream registry configuration ([#6422](https://github.com/quay/quay/issues/6422))
### [Redhat-3.9] PROJQUAY-11712: Chore(Deps)
- [56d8e58b9](https://github.com/quay/quay/commit/56d8e58b9e132a948f8633746b62d74d9c2140d3): update go version to 1.25.0 ([#6312](https://github.com/quay/quay/issues/6312))
### [Redhat-3.9] PROJQUAY-11876: Fix(Cve)
- [0513ffbfb](https://github.com/quay/quay/commit/0513ffbfbe6482471efdcaa68811892c3f661ada): CVE-2026-12143 - form-data ([#6320](https://github.com/quay/quay/issues/6320))
### [Redhat-3.9] PROJQUAY-11958: Deps
- [79449fa82](https://github.com/quay/quay/commit/79449fa82e51c1e88c20c901c1f3df6c1790ab1a): bump sanitize-html to 2.17.5 ([#6370](https://github.com/quay/quay/issues/6370))
### [Redhat-3.9] PROJQUAY-12114: Fix(Cve)
- [b1f04cfc7](https://github.com/quay/quay/commit/b1f04cfc7d7ac5968fa5649164956afc6579f1df): CVE-2026-45822 - decode-uri-component ([#6508](https://github.com/quay/quay/issues/6508))

<a name="v3.9.23"></a>
## [v3.9.23] - 2026-06-19
### PROJQUAY-11612: Fix(Cve)
- [5f49de918](https://github.com/quay/quay/commit/5f49de9188de2720ab8c38eb879c1c4c1516ec4b): CVE-2026-9277 - shell-quote ([#6190](https://github.com/quay/quay/issues/6190))
### PROJQUAY-11663: Fix(Cve)
- [55e7e229f](https://github.com/quay/quay/commit/55e7e229fb9f3649baa3899e96cf197f88be6c6e): CVE-2026-6322 - FastUri ([#6205](https://github.com/quay/quay/issues/6205))
### [Redhat-3.9] Deps: Fix(Cve)
- [0279af360](https://github.com/quay/quay/commit/0279af360e9dca7d780bb762bdf44a1b3d6757f3): CVE-2026-44432 - urllib3 (PROJQUAY-11591) ([#6137](https://github.com/quay/quay/issues/6137))
### [Redhat-3.9] Fix(Cve)
- [0f6d37dc8](https://github.com/quay/quay/commit/0f6d37dc8d55fa7da7d0d6076b68640e840c5b95): CVE-2026-48526 - PyJWT (PROJQUAY-11671) ([#6146](https://github.com/quay/quay/issues/6146))
### [Redhat-3.9] NO-ISSUE: Fix(Ci)
- [638246799](https://github.com/quay/quay/commit/638246799f60ceadb6e4ff604c9a5e103543c9dd): sync conventional commit check regex with master ([#6186](https://github.com/quay/quay/issues/6186))
### [Redhat-3.9] PROJQUAY-11715: Fix(Cve)
- [8a85ea7ae](https://github.com/quay/quay/commit/8a85ea7aee84d02a7f50227074b3be6b273d8b83): CVE-2026-10143 - kafka-python bump ([#6199](https://github.com/quay/quay/issues/6199))
### [Redhat-3.9] PROJQUAY-11785: Chore(Web)
- [79676ede4](https://github.com/quay/quay/commit/79676ede431661f5963b4106b89e631524a54d19): bump axios to 1.16.1 ([#6179](https://github.com/quay/quay/issues/6179))

<a name="v3.9.22"></a>
## [v3.9.22] - 2026-05-20
### PROJQUAY-11346: Chore(Deps)
- [ca5c13aca](https://github.com/quay/quay/commit/ca5c13aca9b3ee9fbc7e85cd0d37029c3da4b991): bump pillow and follow-redirects [redhat-3.9] ([#5976](https://github.com/quay/quay/issues/5976))
### [Redhat-3.9] Chore(Web)
- [ce72ddfb6](https://github.com/quay/quay/commit/ce72ddfb6e80c5d5c9f76165041a08df257d45d8): remove es5-ext transitive dependency (PROJQUAY-11473) ([#5904](https://github.com/quay/quay/issues/5904))
### [Redhat-3.9] Deps
- [196f1a76f](https://github.com/quay/quay/commit/196f1a76f3709a9451525a9258f6dbda7c7c78f0): Bump go-jose to v4.1.4 PROJQUAY-11472 ([#5905](https://github.com/quay/quay/issues/5905))
### [Redhat-3.9] PROJQUAY-11187: Fix(Data)
- [bb1344afe](https://github.com/quay/quay/commit/bb1344afe38689763759db1b371056ce46d11caa): prevent RCE via unsafe pickle deserialization ([#6005](https://github.com/quay/quay/issues/6005))
### [Redhat-3.9] PROJQUAY-11287: Chore(Web)
- [a37328e25](https://github.com/quay/quay/commit/a37328e251858b4124001926b71553542743acbb): bump axios to 1.15.0 ([#5954](https://github.com/quay/quay/issues/5954))
### [Redhat-3.9] PROJQUAY-11419: Fix(Security)
- [eace51bea](https://github.com/quay/quay/commit/eace51beaddd0594bd10fe4dafcccfce199eb37f): bump node forge to 1.4.0 ([#5924](https://github.com/quay/quay/issues/5924))
### [Redhat-3.9] PROJQUAY-11494: Chore(Web)
- [7b96223e3](https://github.com/quay/quay/commit/7b96223e37820cbe565db93e708d8382e5540b8e): bump axios to 1.15.2 ([#6027](https://github.com/quay/quay/issues/6027))
### [Redhat-3.9] PROJQUAY-11514: Chore(Deps)
- [7612ead81](https://github.com/quay/quay/commit/7612ead81c189c027b872f74aeae835e356d928b): Bump cryptography to version 46.0.7 ([#5990](https://github.com/quay/quay/issues/5990))

<a name="v3.9.21"></a>
## [v3.9.21] - 2026-04-20
### NO-ISSUE: Chore(Deps)
- [edf0a7a7d](https://github.com/quay/quay/commit/edf0a7a7d1e0719f4c6d3e8f4b2349166e72ae57): Regenerate requirements-build.txt for redhat-3.9 ([#5783](https://github.com/quay/quay/issues/5783))
### [Quay-3.9] Deps
- [49e8359f5](https://github.com/quay/quay/commit/49e8359f5726911b820a13adb31657bd1aed13bf): Bump pgx to v5 (PROJQUAY-11071) ([#5719](https://github.com/quay/quay/issues/5719))
### [Redhat-3.9] Chore
- [366ae10c7](https://github.com/quay/quay/commit/366ae10c74c0d0cec2f404af408cb1f193553de8): remove unused jwt image ([#5718](https://github.com/quay/quay/issues/5718))
### [Redhat-3.9] Deps
- [1a8f9267c](https://github.com/quay/quay/commit/1a8f9267c5ebad787cb7ebbd671ac8988e30770f): updated pyOpenSSL to 26.0.0 (PROJQUAY-11032) ([#5723](https://github.com/quay/quay/issues/5723))
### [Redhat-3.9] PROJQUAY-10929
- [439287c3d](https://github.com/quay/quay/commit/439287c3d62740da74286ee2384290c275cc0ee7): fix CVE-2026-29074 ([#5761](https://github.com/quay/quay/issues/5761))
### [Redhat-3.9] PROJQUAY-11087: Deps
- [383f32391](https://github.com/quay/quay/commit/383f3239156f4d242ab43781c8c43a65030a0274): updated immutable version to 5.1.5  ([#5644](https://github.com/quay/quay/issues/5644))
### [Redhat-3.9] PROJQUAY-11350: Fix(Config-Tool)
- [76ecf255b](https://github.com/quay/quay/commit/76ecf255b3476460978852611451ba67cf8bee21): remove malformed struct tag space on DistributedStorageArgs.Signature ([#5787](https://github.com/quay/quay/issues/5787))

<a name="v3.9.20"></a>
## [v3.9.20] - 2026-04-02
### PROJQUAY-11160: Chore
- [0a7e26517](https://github.com/quay/quay/commit/0a7e265172bc30532254f152b72ddea6823609b8): fix CVE-2026-30922 in pyasn1 ([#5612](https://github.com/quay/quay/issues/5612))
### [Redhat-3.9] Deps
- [ec0e22e63](https://github.com/quay/quay/commit/ec0e22e63b4b855ad8a13d8fe643ff4505b0b0f3): regenerate requirements-build.txt (PROJQUAY-10916) ([#5649](https://github.com/quay/quay/issues/5649))
- [ac49c5b1f](https://github.com/quay/quay/commit/ac49c5b1f3473fa2f4ff191db2a74187bcda9b71): upgrade of PyJWT to 2.12.0 (PROJQUAY-10916) ([#5571](https://github.com/quay/quay/issues/5571))
- [188954a02](https://github.com/quay/quay/commit/188954a0240afc75e695fdd35e0bdddbf5a41d06): upgrade of jsrsasign to 11.1.1 (PROJQUAY-11068) ([#5553](https://github.com/quay/quay/issues/5553))
### [Redhat-3.9] PROJQUAY-10812
- [313892d23](https://github.com/quay/quay/commit/313892d23e6977a0dcaf1e222372808712466c2b): add callback URL validation to export action logs ([#5676](https://github.com/quay/quay/issues/5676))
### [Redhat-3.9] PROJQUAY-10946: Chore(Deps)
- [98fddb62a](https://github.com/quay/quay/commit/98fddb62acd98dfc2b998e4a89b54ff2a5741ee3): bump authlib from 1.6.7 to 1.6.9 ([#5434](https://github.com/quay/quay/issues/5434))

<a name="v3.9.19"></a>
## [v3.9.19] - 2026-03-11
### NO-ISSUE: Fix(Ci)
- [9ef4e59f8](https://github.com/quay/quay/commit/9ef4e59f88313d5130a3951866a2943ecb966553): Add step install ibmcli and remove pip from requirements.txt ([#5233](https://github.com/quay/quay/issues/5233))
- [81cb0dfb8](https://github.com/quay/quay/commit/81cb0dfb8d873a27b71e3ce2fe0357ade25db378): Cherrypick build publish to 3.9 ([#5230](https://github.com/quay/quay/issues/5230))
### [Redhat-3.9] Build(Deps): PROJQUAY-10856
- [4dfb2aaee](https://github.com/quay/quay/commit/4dfb2aaeee34c338b69a963ce52a5325b46d84c2): upgrade of Authlib to 1.6.7 ([#5342](https://github.com/quay/quay/issues/5342))
### [Redhat-3.9] Chore
- [3d59de79c](https://github.com/quay/quay/commit/3d59de79c0e5ff623ddaee7425aae4b61e8f9713): work around tox-docker gateway IP detection failure ([#5068](https://github.com/quay/quay/issues/5068))
### [Redhat-3.9] Chore(Deps)
- [5614a1a00](https://github.com/quay/quay/commit/5614a1a007418383c7b0d3d9d2a9acc7b4c6baef): upgrade pypdf to 6.7.2 for CVE-2026-27628 (PROJQUAY-10684) ([#5287](https://github.com/quay/quay/issues/5287))
### [Redhat-3.9] Chore: PROJQUAY-10552
- [0d07729cf](https://github.com/quay/quay/commit/0d07729cf91500fe0166ad75a12038da12de1d2d): upgrade pillow to 12.1.1 for CVE-2026-25990 ([#5216](https://github.com/quay/quay/issues/5216))
### [Redhat-3.9] Deps
- [95250062c](https://github.com/quay/quay/commit/95250062c65e4d49a213fcb8e91f5e56bd3c58cd): upgrade of minimatch to version 3.1.5 (PROJQUAY-10647) ([#5227](https://github.com/quay/quay/issues/5227))
- [60a439a39](https://github.com/quay/quay/commit/60a439a39f7ff0ec6053b660742ecf980d764bc7): upgrade of cryptography from 42.0.5 to 46.0.5 (PROJQUAY-10534) ([#5104](https://github.com/quay/quay/issues/5104))
### [Redhat-3.9] NO-ISSUE
- [518ea4e79](https://github.com/quay/quay/commit/518ea4e79d37c9f9451eeb7b384567f358ad44bc): Update setuptool to 78.1.1 and requirements-build.txt ([#5274](https://github.com/quay/quay/issues/5274))
### [Redhat-3.9] NO-ISSUE: Fix(Ci)
- [6058df2a5](https://github.com/quay/quay/commit/6058df2a5d73dd0727b9831187e1b7e6854faa34): Update requirements-build.txt ([#5252](https://github.com/quay/quay/issues/5252))
### [Redhat-3.9] PROJQUAY-10506: Deps
- [c07828947](https://github.com/quay/quay/commit/c078289474eb492098a07c4ada018ef540a50289): upgrade of Authlib to 1.6.6  ([#5306](https://github.com/quay/quay/issues/5306))
### [Redhat-3.9] PROJQUAY-10545: Deps
- [e76c135e8](https://github.com/quay/quay/commit/e76c135e8c3d2cb6575706e283323e89346e30c6): updated axios version to 1.13.5 ([#5279](https://github.com/quay/quay/issues/5279))
### [Redhat-3.9] PROJQUAY-10677: Deps
- [aca444d2e](https://github.com/quay/quay/commit/aca444d2e0698acdeec94f76f622292d9eeb54c0): Bump rollup to 2.80 ([#5372](https://github.com/quay/quay/issues/5372))

<a name="v3.9.18"></a>
## [v3.9.18] - 2026-02-11
### Build
- [c0b036de3](https://github.com/quay/quay/commit/c0b036de345f12720494cfaab66a524b3c081949): move quay to python 3.12 for redhat 3.9 (PROJQUAY-10272) ([#4867](https://github.com/quay/quay/issues/4867))
### Chore
- [e85a47e16](https://github.com/quay/quay/commit/e85a47e164e2c84d377b861b5a712c9a56c3b545): remove tekton files (PROJQUAY-0000) ([#4957](https://github.com/quay/quay/issues/4957))
### Deps
- [33059b77a](https://github.com/quay/quay/commit/33059b77a22bec2d3ed482cdc5d218e388236187): updated jws package to 4.0.1 (PROJQUAY-10121) ([#4816](https://github.com/quay/quay/issues/4816))
- [bc21fed58](https://github.com/quay/quay/commit/bc21fed588775e68d971a7b6f46c88d21e475ee4): upgrade of wheel from 0.41.2 to 0.46.2 (PROJQUAY-10374) ([#4967](https://github.com/quay/quay/issues/4967))
- [2821ab8a7](https://github.com/quay/quay/commit/2821ab8a785999a8d6b750934d785ba31965cda5): Update requirements files for Python 3.12 (PROJQUAY-10272) ([#4959](https://github.com/quay/quay/issues/4959))
- [c4e4d3b80](https://github.com/quay/quay/commit/c4e4d3b806a866f77fcaace5162e84cd4839e514): Update requirements-build.txt (PROJQUAY-10272) ([#4948](https://github.com/quay/quay/issues/4948))
### [Redhat-3.9] Chore
- [4676cbb08](https://github.com/quay/quay/commit/4676cbb088af97909c85ac5a688282d1da08add9): remove set buildx rc version as not needed anymore ([#4733](https://github.com/quay/quay/issues/4733))

<a name="v3.9.17"></a>
## [v3.9.17] - 2025-11-11
### [Redhat-3.9] Deps
- [a7ef0ba08](https://github.com/quay/quay/commit/a7ef0ba08cceae0f625929936c37184f65325bfb): update Authlib version to 1.6.5 (PROJQUAY-9441) ([#4354](https://github.com/quay/quay/issues/4354))

<a name="v3.9.16"></a>
## [v3.9.16] - 2025-09-09
### [Redhat 3.9] Deps
- [096f28f98](https://github.com/quay/quay/commit/096f28f98958ffa9a75f33dc4cf459ed53b3fd40): update sha.js to 2.4.12 (PROJQUAY-9345) ([#4224](https://github.com/quay/quay/issues/4224))
### [Redhat-3.9] Deps
- [8dc1301cf](https://github.com/quay/quay/commit/8dc1301cf2f7558a5c36af92197968afa39381fa): update cipher-base to version 1.0.6 (PROJQUAY-9339) ([#4234](https://github.com/quay/quay/issues/4234))

<a name="v3.9.15"></a>
## [v3.9.15] - 2025-08-15

<a name="v3.9.14"></a>
## [v3.9.14] - 2025-08-01

<a name="v3.9.13"></a>
## [v3.9.13] - 2025-07-07
### Build
- [f37f2ec41](https://github.com/quay/quay/commit/f37f2ec415ee43297ec9168c19b58c86f5e55597): Konflux 3.9 (PROJQUAY-8964) ([#3991](https://github.com/quay/quay/issues/3991))
### Cherrypick
- [ba0211174](https://github.com/quay/quay/commit/ba0211174394ed37f43abb65f49f71c3844af002): 3.9 cherry pick (PROJQUAY-0000) ([#3988](https://github.com/quay/quay/issues/3988))
### Ci
- [2b7da175e](https://github.com/quay/quay/commit/2b7da175e16fef40e594dad4dd2a992582abdf46): fixing app type import (PROJQUAY-8991) ([#4039](https://github.com/quay/quay/issues/4039))
### Deps
- [7c9003600](https://github.com/quay/quay/commit/7c900360097a755d37fa187df5b78661e974bced): upgrading gevent (PROJQUAY-8938) ([#4033](https://github.com/quay/quay/issues/4033))
### [Redhat-3.9] Build
- [8a6702f59](https://github.com/quay/quay/commit/8a6702f596743c68d07a5fe5f51ecd56192dd0de): rpm lock for konflux builds (PROJQUAY-8930) ([#3996](https://github.com/quay/quay/issues/3996))
- [9854973bd](https://github.com/quay/quay/commit/9854973bd35995734a518808dfa188ac9565da5d): add artifacts lockfile (PROJQUAY-8931) ([#3933](https://github.com/quay/quay/issues/3933))
- [a2c245d2e](https://github.com/quay/quay/commit/a2c245d2e4d1dbb4b30b0b4eaabad8fdbece45c0): Add rust build dependencies for cryptography (PROJQUAY-8804) ([#3984](https://github.com/quay/quay/issues/3984))
### [Redhat-3.9] Deps
- [af75809c9](https://github.com/quay/quay/commit/af75809c9e401e17aa5ffcae4a32d4856dd84c32): update pbkdf2 to version 3.1.3 (PROJQUAY-9094) ([#4117](https://github.com/quay/quay/issues/4117))
### [Redhat-3.9] Dockerfile
- [e8ccdcbcd](https://github.com/quay/quay/commit/e8ccdcbcdb15dad43912694f181d0abf46d620a8): set GOPATH env var before running go build in dockerfile (PROJQUAY-8789) ([#3839](https://github.com/quay/quay/issues/3839))
### [Redhat-3.9] Proxycache(Permissions)
- [f86e344ad](https://github.com/quay/quay/commit/f86e344ad2cdf35846b7932f930c6efa9e0dda34): CVE-2025-4374 (PROJQUAY-8892) ([#3964](https://github.com/quay/quay/issues/3964))

<a name="v3.9.12"></a>
## [v3.9.12] - 2025-05-22
### Dockerfile
- [91f20b920](https://github.com/quay/quay/commit/91f20b920d0f52583495f894358eb8b1098abf83): dockerfile changes for konflux (PROJQUAY-8804) ([#3824](https://github.com/quay/quay/issues/3824))

<a name="v3.9.11"></a>
## [v3.9.11] - 2025-04-17
### Chore
- [5380d64ad](https://github.com/quay/quay/commit/5380d64ad2322959e6df214eb72adbb05774b894): move github runners to ubuntu-22.04 ([#3783](https://github.com/quay/quay/issues/3783)) ([#3794](https://github.com/quay/quay/issues/3794))
- [2f43058d8](https://github.com/quay/quay/commit/2f43058d817c5de952751bc31132a5d9aea7bc39): revert [#3714](https://github.com/quay/quay/issues/3714) and remove pip from requirements.txt in workflow ([#3729](https://github.com/quay/quay/issues/3729))
- [f62ee5767](https://github.com/quay/quay/commit/f62ee57673b02fbac264b8ca204bd13085428221): upgrade jinja to 3.1.6 (PROJQUAY-8657) ([#3718](https://github.com/quay/quay/issues/3718))
### Deps
- [9510f94a4](https://github.com/quay/quay/commit/9510f94a44c2e628369dfc7f7932c7ffe62fdbd2): bump gunicorn (PROJQUAY-8726) ([#3742](https://github.com/quay/quay/issues/3742))

<a name="v3.9.10"></a>
## [v3.9.10] - 2025-03-14
### Api
- [6b07d7282](https://github.com/quay/quay/commit/6b07d7282ba77e9ae0f394073dfa2a6af1ca77a1): accepting empty body for create robot endpoints (PROJQUAY-6224) ([#3682](https://github.com/quay/quay/issues/3682))
### Chore
- [80d8af47d](https://github.com/quay/quay/commit/80d8af47d2c2fc190592dcbe1a2896df5f8dbaee): removing pip from requirements.txt file ([#3714](https://github.com/quay/quay/issues/3714))
### Ci
- [b620e304c](https://github.com/quay/quay/commit/b620e304c501cbd36d691bd99acd96596d15bcfd): updating user for s390x test instance to wfuser ([#3525](https://github.com/quay/quay/issues/3525))
### Dep
- [566d8baef](https://github.com/quay/quay/commit/566d8baefd3cfa078a06c349f65fe63b10fb2a01): updating jinja2 to 3.1.5 (PROJQUAY-8375) ([#3549](https://github.com/quay/quay/issues/3549))
### Deps
- [89cae83fa](https://github.com/quay/quay/commit/89cae83fa31e2abb87b2a7dc1563b7cfdf0be3b4): updating jquery to 3.5.0 (PROJQUAY-8522) ([#3640](https://github.com/quay/quay/issues/3640))
### Ui
- [e5cd81143](https://github.com/quay/quay/commit/e5cd81143f2187b07fbce70dc8bb3ab1de59ac24): fixing cypress flake (PROJQUAY-8352) ([#3521](https://github.com/quay/quay/issues/3521))
### [Redhat-3.9] Build(Deps)
- [1d08b96bd](https://github.com/quay/quay/commit/1d08b96bd41b33e4dee74887cb4632d04cea2bb9): bump jquery from 1.12.4 to 3.5.0 in /config-tool/pkg/lib/editor ([#3667](https://github.com/quay/quay/issues/3667))
### [Redhat-3.9] Chore
- [db4894886](https://github.com/quay/quay/commit/db489488652da347ca371bca943e6fa3c7078116): update werkzeug and related package versions (PROJQUAY-5098) ([#3570](https://github.com/quay/quay/issues/3570))
### [Redhat-3.9] Dep
- [f44ac01b2](https://github.com/quay/quay/commit/f44ac01b259b15187df0b920ae325cbca4226807): upgrading actions/download-artifact to v4 (PROJQUAY-8379) ([#3535](https://github.com/quay/quay/issues/3535))

<a name="v3.9.9"></a>
## [v3.9.9] - 2024-12-16
### Dep
- [a89ec59ba](https://github.com/quay/quay/commit/a89ec59ba01e4be6558f003630ace952f6b52f11): updating axios (PROJQUAY-7657) ([#3462](https://github.com/quay/quay/issues/3462)) ([#3504](https://github.com/quay/quay/issues/3504))
### Deps
- [9a6539dc9](https://github.com/quay/quay/commit/9a6539dc9e4c93ecadfcd3b14aade44999be6c77): adding requirements-build.txt ([#3518](https://github.com/quay/quay/issues/3518))
- [617c1fd10](https://github.com/quay/quay/commit/617c1fd10bc75d592e7004dfce30fe54914ce36b): bump protobuf (PROJQUAY-7970) ([#3331](https://github.com/quay/quay/issues/3331)) ([#3487](https://github.com/quay/quay/issues/3487))
- [1375269ee](https://github.com/quay/quay/commit/1375269eebd1b407aaeb8bbcb5171eac3a4d7a19): downgrading cryptography ([#3492](https://github.com/quay/quay/issues/3492)) ([#3501](https://github.com/quay/quay/issues/3501))
- [0d813cf3a](https://github.com/quay/quay/commit/0d813cf3ad0d6b98662c14d9a33c7342a8487a70): Upgrade cryptography package to 43.0.3 (PROJQUAY-7032) ([#3420](https://github.com/quay/quay/issues/3420)) ([#3485](https://github.com/quay/quay/issues/3485))
### [Redhat-3.9] Ui
- [02d6f64ee](https://github.com/quay/quay/commit/02d6f64ee79b94de4ebc35c703d621753d3f1880): removing bootbox ([#3505](https://github.com/quay/quay/issues/3505))

<a name="v3.9.8"></a>
## [v3.9.8] - 2024-06-06

<a name="v3.9.7"></a>
## [v3.9.7] - 2024-04-23
### Cherrypick
- [e9743d3d9](https://github.com/quay/quay/commit/e9743d3d9588cb73e1aa260529ddac5553c21bfb): commit f2417670 from master (PROJQUAY-6895) ([#2796](https://github.com/quay/quay/issues/2796))

<a name="v3.9.6"></a>
## [v3.9.6] - 2024-01-09
### Reconfigure
- [255169303](https://github.com/quay/quay/commit/255169303def620618ec410294d34637852d8821): Add auth to comit to operator endpoint

<a name="v3.9.5"></a>
## [v3.9.5] - 2023-11-07
### Build(Deps)
- [384aa6e5d](https://github.com/quay/quay/commit/384aa6e5df2af3ca4fd46b8f7243ca167676716a): bump urllib3 from 1.26.9 to 1.26.18 (PROJQUAY-6110) ([#2458](https://github.com/quay/quay/issues/2458))

<a name="v3.9.4"></a>
## [v3.9.4] - 2023-10-26
### Build(Deps)
- [ef2035c74](https://github.com/quay/quay/commit/ef2035c7489649542374ecc4792139ed9745f7f0): bump golang.org/x/net from 0.13.0 to 0.17.0 (PROJQUAY-6208) ([#2435](https://github.com/quay/quay/issues/2435))

<a name="v3.9.3"></a>
## [v3.9.3] - 2023-10-10
### Quota
- [a4a23414f](https://github.com/quay/quay/commit/a4a23414f83a6878cce866686e9fcaf48b56dc8e): prevent tag creation on rejected manifest (PROJQUAY-3906) ([#2282](https://github.com/quay/quay/issues/2282))
### [Redhat-3.9] Build(Deps)
- [db00f7f77](https://github.com/quay/quay/commit/db00f7f7713071879a10f86d4d5b0707962dfe19): bump cypress from 10.10.0 to 12.17.4 in /web ([#2308](https://github.com/quay/quay/issues/2308))
### [Redhat-3.9] Chore
- [30132066e](https://github.com/quay/quay/commit/30132066e32a462489dd5c0466e2c1efe43b387c): remove husky ([#2307](https://github.com/quay/quay/issues/2307))
### [Redhat-3.9] Reconfigure
- [8b47d3fdd](https://github.com/quay/quay/commit/8b47d3fdd580737ca9a676ffbbfe3cdf3e451d21): Remove ca-bundle.crt and service-ca.crt (PROJQUAY-5233) ([#2257](https://github.com/quay/quay/issues/2257))

<a name="v3.9.2"></a>
## [v3.9.2] - 2023-09-19
### [Redhat-3.9] Api
- [a7555f481](https://github.com/quay/quay/commit/a7555f4813a62cf2e88a5b7fb58828ad6fe11303): fix duplicate robot accounts (PROJQUAY-5931) ([#2198](https://github.com/quay/quay/issues/2198))
### [Redhat-3.9] Georeplication
- [7152164c8](https://github.com/quay/quay/commit/7152164c87b816a02b2d2689a0329f146a552e38): Enqueue blobs for replication on manifest list pushes (PROJQUAY-5256) ([#2232](https://github.com/quay/quay/issues/2232))

<a name="v3.9.1"></a>
## [v3.9.1] - 2023-08-30
### Build(Deps)
- [7d19eac7a](https://github.com/quay/quay/commit/7d19eac7a0bdfb649f2be1f7de29f9e0d723d86b): bump certifi from 2022.12.7 to 2023.7.22 ([#2062](https://github.com/quay/quay/issues/2062))
- [d3b05d4b8](https://github.com/quay/quay/commit/d3b05d4b8757fab82321e57db4065c682e0d0cda): bump reportlab from 3.5.55 to 3.6.13 (PROJQUAY-5691) ([#2056](https://github.com/quay/quay/issues/2056))
### Chore
- [dc67d473e](https://github.com/quay/quay/commit/dc67d473e7a3820e90d71708793721e62f416667): v3.9.1 changelog bump (PROJQUAY-5937) ([#2154](https://github.com/quay/quay/issues/2154))
- [ea71ac151](https://github.com/quay/quay/commit/ea71ac151b10bc2f64f94d5a579e6c4fe3134b76): Bump pushgateway to 1.6.0 (PROJQUAY-5874) ([#2058](https://github.com/quay/quay/issues/2058))
- [0b3c93f0e](https://github.com/quay/quay/commit/0b3c93f0e5a2f08f5e2d05266cb927a71076e248): Add build dependency for reportlab ([#2137](https://github.com/quay/quay/issues/2137))
- [a2e23e68d](https://github.com/quay/quay/commit/a2e23e68d1058c88924ddba34c74144532845afb): Add build dependencies for lxml 4.9.2 ([#2136](https://github.com/quay/quay/issues/2136))
- [e8acc54fb](https://github.com/quay/quay/commit/e8acc54fb01b1745a25e74c20ba4dec2254c3441): fix build of PyYAML on linux/ppc64le ([#2114](https://github.com/quay/quay/issues/2114))
### [Redhat-3.9] Chore
- [2032ffa74](https://github.com/quay/quay/commit/2032ffa742492c96050f4f3f710c5780f6195a53): pull changes for s390x from master ([#2107](https://github.com/quay/quay/issues/2107))
### [Redhat-3.9] Storage
- [a6776d940](https://github.com/quay/quay/commit/a6776d940c497c75948e436504d2ae2f065fe41f): adding maximum_chunk_size_gb storage option (PROJQUAY-2679) ([#2191](https://github.com/quay/quay/issues/2191))
### [Redhat-3.9] Ui
- [a659db25e](https://github.com/quay/quay/commit/a659db25ec67a2237205ebb3c4a33c20cf61adf4): Robot Accounts tab fixes (PROJQUAY-5914) ([#2135](https://github.com/quay/quay/issues/2135))
- [7f54e7659](https://github.com/quay/quay/commit/7f54e76599eec683633e16514a390ec9db61129c): displaying quota totals on user namespaces (PROJQUAY-5581) ([#2128](https://github.com/quay/quay/issues/2128))

<a name="v3.9.0"></a>
## [v3.9.0] - 2023-08-07
### API/UI
- [5c3429692](https://github.com/quay/quay/commit/5c342969203e28124818407a97cf078aba6a47f6): Filtering of tags API through query parameter (PROJQUAY-5362) ([#1839](https://github.com/quay/quay/issues/1839))
### Api
- [b911d480c](https://github.com/quay/quay/commit/b911d480cf801dbef929338f8458ee38c9780b78): allow manifests to be pulled by digest (PROJQUAY-5467) ([#1877](https://github.com/quay/quay/issues/1877))
- [84abdba07](https://github.com/quay/quay/commit/84abdba07616ffabb2afb42673ec0bf2cf5badd0): Allow setting multiple CORS_ORIGIN (PROJQUAY-5213) ([#1791](https://github.com/quay/quay/issues/1791))
### Arch
- [434c193b9](https://github.com/quay/quay/commit/434c193b9408367fe1800f7e9a01e92ef59a6e86): Map aarch64 to arm64 in ARCH variable ([#1602](https://github.com/quay/quay/issues/1602))
- [d08298bc6](https://github.com/quay/quay/commit/d08298bc60858ac6b2c07387116f03d439188d31): add ppc64le support to quay (PROJQUAY-4595) ([#1535](https://github.com/quay/quay/issues/1535))
### Auth
- [d34e9399a](https://github.com/quay/quay/commit/d34e9399af9e02f4beb7ed59cc8ff7124ecfece2): Adding wraps to user namespace decorator (PROJQUAY-4694) ([#1607](https://github.com/quay/quay/issues/1607))
- [ea90cc4f2](https://github.com/quay/quay/commit/ea90cc4f26a625f4d228dae9cd362be8c0cc9ce9): Speed up permissions loading (PROJQUAY-4004) ([#1566](https://github.com/quay/quay/issues/1566))
### Billing
- [2d949b3b2](https://github.com/quay/quay/commit/2d949b3b2e5ac76c1415350cb908a942e89b85c4): allow changing subscription on empty stripe_id (PROJQUAY-5413) ([#1857](https://github.com/quay/quay/issues/1857))
- [e7a7b4a05](https://github.com/quay/quay/commit/e7a7b4a05003ed59f4ae7e1c5df9265d31a6b822): fallback to cards api if paymentmethod is not set (PROJQUAY-5129) ([#1826](https://github.com/quay/quay/issues/1826))
- [89725309b](https://github.com/quay/quay/commit/89725309be8f73c5041513bd2d70adb5db4a24d7): update Stripe checkout to support 3DS (PROJQUAY-5129) ([#1818](https://github.com/quay/quay/issues/1818))
- [d05c32b9d](https://github.com/quay/quay/commit/d05c32b9d11fd268b86198e2c62cc19179649f0a): update default subscription payment behavior ([#1778](https://github.com/quay/quay/issues/1778))
### Build
- [47141afc8](https://github.com/quay/quay/commit/47141afc83a511bbd103aca82109071153d14687): disable push to backup repo for quayio-frontend (PROJQUAY-5229) ([#1834](https://github.com/quay/quay/issues/1834))
- [b7d95a180](https://github.com/quay/quay/commit/b7d95a180a56f08064b1662b6c5c30f4a07673cd): Add template for deploying quayio frontend in console (PROJQUAY-5229) ([#1835](https://github.com/quay/quay/issues/1835))
- [05e3773b7](https://github.com/quay/quay/commit/05e3773b741289111d2590d0f1d909fd23c38166): Add build scripts for quay.io frontend (PROJQUAY-5229) ([#1833](https://github.com/quay/quay/issues/1833))
### Build(Deps)
- [f8146c2de](https://github.com/quay/quay/commit/f8146c2de847254bae690de9d3e099006142fbed): bump config-tool to v0.1.21 ([#2051](https://github.com/quay/quay/issues/2051)) ([#2057](https://github.com/quay/quay/issues/2057))
- [f0e97152c](https://github.com/quay/quay/commit/f0e97152cde66cf4f6b02ba189d081545c0f8a5c): bump pypdf2 from 1.27.6 to 1.27.9 ([#2052](https://github.com/quay/quay/issues/2052))
- [debc5b4e3](https://github.com/quay/quay/commit/debc5b4e3fbfd1803123559063fd52ac7e8cd743): bump requests from 2.27.1 to 2.31.0 ([#1985](https://github.com/quay/quay/issues/1985))
- [117c5a860](https://github.com/quay/quay/commit/117c5a86065608e7a819454181d4c6ab9d3fc5d0): bump dns-packet from 5.3.1 to 5.4.0 in /web ([#1771](https://github.com/quay/quay/issues/1771))
- [a4384dbd8](https://github.com/quay/quay/commit/a4384dbd8640ae76d9c877f18fb0e217c4830584): bump decode-uri-component from 0.2.0 to 0.2.2 in /web ([#1684](https://github.com/quay/quay/issues/1684))
- [4455df844](https://github.com/quay/quay/commit/4455df84440fd1b71a3a4f663d867fed14387ff7): bump loader-utils from 1.4.0 to 1.4.2 in /web ([#1685](https://github.com/quay/quay/issues/1685))
- [443635629](https://github.com/quay/quay/commit/443635629e1d34487afb746c2d5dcd99e16a79d7): bump json5 from 1.0.1 to 1.0.2 in /web ([#1699](https://github.com/quay/quay/issues/1699))
- [774efe376](https://github.com/quay/quay/commit/774efe37657ae804e325a4f6ea0bd27e36aa763e): bump oauthlib from 3.2.1 to 3.2.2 ([#1738](https://github.com/quay/quay/issues/1738))
- [50b14fe82](https://github.com/quay/quay/commit/50b14fe8278c829f3a1df7494a3fd333162b9dca): bump pillow from 9.0.1 to 9.3.0 ([#1633](https://github.com/quay/quay/issues/1633))
- [f42497f95](https://github.com/quay/quay/commit/f42497f95f8e666bb3276434ee131114f922db93): reduce CVEs in dependencies and runtime environment (PROJQUAY-4777) ([#1644](https://github.com/quay/quay/issues/1644))
- [972cab147](https://github.com/quay/quay/commit/972cab147bfcc763be1106c69cfde771b8e663eb): bump certifi from 2019.11.28 to 2022.12.7 ([#1665](https://github.com/quay/quay/issues/1665))
- [70473f000](https://github.com/quay/quay/commit/70473f000b8f93acd3c15a0cde6dd2a837a4fc3f): bump wheel from 0.35.1 to 0.38.1 ([#1690](https://github.com/quay/quay/issues/1690))
- [0dd53edf1](https://github.com/quay/quay/commit/0dd53edf15ea7bfb836255be12b8ba1e0ce9f6f3): bump setuptools from 63.4.0 to 65.5.1 ([#1691](https://github.com/quay/quay/issues/1691))
- [42f46c93c](https://github.com/quay/quay/commit/42f46c93c12453bd34ceff3de26c5cf23518d1da): bump express from 4.17.1 to 4.18.2 ([#1664](https://github.com/quay/quay/issues/1664))
- [6473166d0](https://github.com/quay/quay/commit/6473166d0e9ab498977c99caa2ad8f9926dffcc5): bump decode-uri-component from 0.2.0 to 0.2.2 ([#1656](https://github.com/quay/quay/issues/1656))
- [d9352f0e9](https://github.com/quay/quay/commit/d9352f0e9f80b1394b61dfe55e3218ac211b1f2f): bump protobuf from 3.15.0 to 3.18.3 ([#1541](https://github.com/quay/quay/issues/1541))
### Builders
- [7c72e3132](https://github.com/quay/quay/commit/7c72e3132e49b82279fdc3dff47db9a1c5391acc): Update scope for gitlab to include write access (PROJQUAY-5181) ([#1785](https://github.com/quay/quay/issues/1785))
- [890e2ce94](https://github.com/quay/quay/commit/890e2ce9412af7f74616a29d0fd5b023ffd8f0c9): Add scopes to the oauth call to gitlab for build trigger (PROJQUAY-5181) ([#1784](https://github.com/quay/quay/issues/1784))
### Buildman
- [1a60cbe7f](https://github.com/quay/quay/commit/1a60cbe7fbdd391f073035d94596bbad8f8c0842): add SLO metric that calculates build success (PROJQUAY-4486) ([#1609](https://github.com/quay/quay/issues/1609))
- [ea67af5a0](https://github.com/quay/quay/commit/ea67af5a04753df2e06007394d58bbc0667acba4): add SLO metric for time spent in queue for build jobs (PROJQUAY-4487) ([#1575](https://github.com/quay/quay/issues/1575))
- [9a11e4760](https://github.com/quay/quay/commit/9a11e4760e809a4cc4ac893382ec7d2654e26a87): allow fallback on non-exception build failures (PROJQUAY-4609) ([#1605](https://github.com/quay/quay/issues/1605))
### Chore
- [44db77ba6](https://github.com/quay/quay/commit/44db77ba6c3acd1f3b1a946c01c73749c3f15914): Reformat python scripts in config-tool
- [9351d03a6](https://github.com/quay/quay/commit/9351d03a63f6f3eb6e16e7324cb9420b69794fc6): Merge config-tool/.github into .github
- [bb4a9c9d1](https://github.com/quay/quay/commit/bb4a9c9d184ff3563aeed6e390f7b949e6a7f4b2): Rename github.com/quay/config-tool to github.com/quay/quay/config-tool
- [09d5ab466](https://github.com/quay/quay/commit/09d5ab4664f0d74fcd9ebc11f745ea134fdd3ede): Use config-tool from this repo
- [3298995a7](https://github.com/quay/quay/commit/3298995a79cde7dba03645c4593bd11699d6c0c7): Do not require ticket for build(deps-dev) ([#2081](https://github.com/quay/quay/issues/2081))
- [1c85c563b](https://github.com/quay/quay/commit/1c85c563b9db80e2d2b1aee583492e7afe9ba590): use isinstance to check instance type ([#2070](https://github.com/quay/quay/issues/2070))
- [0429d7969](https://github.com/quay/quay/commit/0429d79696c5a716cb05d5bbe82d68c9435445be): Move config-tool into its own directory
- [95a51576d](https://github.com/quay/quay/commit/95a51576d52e4762de76eeb4db483c44ab6e13f0): Fix regexp in pull_request_linting.yaml ([#2054](https://github.com/quay/quay/issues/2054))
- [49efb78ce](https://github.com/quay/quay/commit/49efb78ce39e5980fcbf106e6a2c81f7e89e0a4a): Use stable Cython ([#2025](https://github.com/quay/quay/issues/2025))
- [24b5fed01](https://github.com/quay/quay/commit/24b5fed01cddcf6fa5e00956e27653bcd8198ada): Use conventional-commit-checker-action for Jira check (PROJQUAY-5672) ([#2023](https://github.com/quay/quay/issues/2023))
- [97c5a7226](https://github.com/quay/quay/commit/97c5a7226043ce3c4283f02580ea97bf8420651d): Bump PyYAML ([#2022](https://github.com/quay/quay/issues/2022))
- [e3c6e2573](https://github.com/quay/quay/commit/e3c6e2573cfa8136039af531c79bcf5ae4524c86): Use latest go-toolset for config-tool ([#2020](https://github.com/quay/quay/issues/2020))
- [cc4bb0cc8](https://github.com/quay/quay/commit/cc4bb0cc8eb59a19e4b326f3adcd8ea91c153d73): Use buildx v0.11.0-rc2 ([#1960](https://github.com/quay/quay/issues/1960)) ([#1971](https://github.com/quay/quay/issues/1971))
- [ef31a8202](https://github.com/quay/quay/commit/ef31a82021e5a2d3ee64e1aa203636145d93c02e): v3.9.0 changelog bump (PROJQUAY-5065) ([#1944](https://github.com/quay/quay/issues/1944))
- [6a664d8cb](https://github.com/quay/quay/commit/6a664d8cb0a569c78d922eef24e5e02ba6df38a3): update ppc64le builder ([#1904](https://github.com/quay/quay/issues/1904))
- [8e326f278](https://github.com/quay/quay/commit/8e326f278c02546ee17bfc9b677b232566d86087): Use external builders ([#1898](https://github.com/quay/quay/issues/1898))
- [42c9ebc45](https://github.com/quay/quay/commit/42c9ebc45cfe5b402c5c5ed831c399d570342fe6): Delete outdated k8 manifests (PROJQUAY-5490) ([#1880](https://github.com/quay/quay/issues/1880))
- [53e439427](https://github.com/quay/quay/commit/53e439427287029e221c625691346b1c0b12aaa0): Remove Docker Build jobs (PROJQUAY-5519) ([#1888](https://github.com/quay/quay/issues/1888))
- [d49dbd151](https://github.com/quay/quay/commit/d49dbd1515b3a17d21127b881461d333045552a5): Update db data for UI tests ([#1874](https://github.com/quay/quay/issues/1874))
- [80602e042](https://github.com/quay/quay/commit/80602e0421fc164ae358006a82ef5c6469479f04): Fix UI tests (PROJQUAY-5424) ([#1858](https://github.com/quay/quay/issues/1858))
- [8a235155c](https://github.com/quay/quay/commit/8a235155ca9e111c3d811f2f808230a50720473d): Remove cachito magic for PyPDF2 ([#1838](https://github.com/quay/quay/issues/1838))
- [b4418062f](https://github.com/quay/quay/commit/b4418062f93ddf45e1c1aad0a77b0b2193f1d2ef): Ensure use of HTTP 1.1 when proxying storage (PROJQUAY-5140) ([#1825](https://github.com/quay/quay/issues/1825))
- [fa50c70ed](https://github.com/quay/quay/commit/fa50c70ed0cb86fa67141f6a34c772aa8bd154c0): Simplify base image (PROJQUAY-4837) ([#1709](https://github.com/quay/quay/issues/1709))
- [0ef6c67a9](https://github.com/quay/quay/commit/0ef6c67a9e5d4f2cf69702eea09e4c5880811d8c): Fixes for local-dev-up-with-clair ([#1819](https://github.com/quay/quay/issues/1819))
- [58e0958c6](https://github.com/quay/quay/commit/58e0958c67b7872c2fef676b5fc8eabc61a31fa1): Pin distribution-spec conformance tests ([#1809](https://github.com/quay/quay/issues/1809))
- [a8bf1c98c](https://github.com/quay/quay/commit/a8bf1c98cfa5525e3e89aa1542240f24cfe756b0): Downgrade cryptography to 3.3.2 (PROJQUAY-5120) ([#1803](https://github.com/quay/quay/issues/1803))
- [e4df71025](https://github.com/quay/quay/commit/e4df710253889eacef0e2e985331c2c425e75d28): Add setuptools-rust as a build dependency ([#1788](https://github.com/quay/quay/issues/1788))
- [4d1989cc8](https://github.com/quay/quay/commit/4d1989cc8d0d2fa6e7aeaed92b0cf8a868e48abe): Bump pyOpenSSL and cryptography (PROJQUAY-5120) ([#1777](https://github.com/quay/quay/issues/1777))
- [b73407395](https://github.com/quay/quay/commit/b7340739594da8ca7d2c522837ed2bf293bbecc3): Bump Authlib (PROJQUAY-5120) ([#1773](https://github.com/quay/quay/issues/1773))
- [8b14160ce](https://github.com/quay/quay/commit/8b14160cea357018abb711c25b7c169bb9f8eabf): Bump config-tool to 1.15 (PROJQUAY-3643) ([#1763](https://github.com/quay/quay/issues/1763))
- [61913f86f](https://github.com/quay/quay/commit/61913f86f83d54c1c7303c973db761f1c4a23791): bump config-tool version to latest (PROJQUAY-5048) ([#1754](https://github.com/quay/quay/issues/1754))
- [ab78f63d0](https://github.com/quay/quay/commit/ab78f63d08594348427742a405be3b322ca714a9): Remove appr dependencies (PROJQUAY-4992) ([#1728](https://github.com/quay/quay/issues/1728))
- [9cc94feb5](https://github.com/quay/quay/commit/9cc94feb5b37d634ea81e71dc8c60308982a7044): remove yapf (PROJQUAY-4865) ([#1693](https://github.com/quay/quay/issues/1693))
- [4efa48e3e](https://github.com/quay/quay/commit/4efa48e3e074512b5938f38281b122b2e8c76a37): Use GitHub Actions cache for Docker Build jobs (PROJQUAY-4970) ([#1710](https://github.com/quay/quay/issues/1710))
- [ff498b398](https://github.com/quay/quay/commit/ff498b39812379c611f49621feae492dbb2f5297): v3.8.1 changelog bump (PROJQUAY-4716) ([#1721](https://github.com/quay/quay/issues/1721))
- [6e8e2d2fe](https://github.com/quay/quay/commit/6e8e2d2fe71bb243f448f4b07e7e99d5865d0e15): remove deprecated appr code (PROJQUAY-4992) ([#1718](https://github.com/quay/quay/issues/1718))
- [6c4544449](https://github.com/quay/quay/commit/6c45444496c104fa29165934ce8aac43840acfb3): Update Dockerfile to reduce size of image (PROJQUAY-4837) ([#1675](https://github.com/quay/quay/issues/1675)) ([#1681](https://github.com/quay/quay/issues/1681))
- [589fbb498](https://github.com/quay/quay/commit/589fbb49892c674637bf78f8004e1f4805de1822): Update Dockerfile to reduce size of image (PROJQUAY-4837) ([#1675](https://github.com/quay/quay/issues/1675))
- [cdb52ed02](https://github.com/quay/quay/commit/cdb52ed023c8222f2eeb95a1c71c403a06655ed8): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1557](https://github.com/quay/quay/issues/1557))
### Chore: V3.7.10 Changelog Bump (Https
- [612a65379](https://github.com/quay/quay/commit/612a65379d261931786a5a8540b2373afcbb9561): //issues.redhat.com/browse/PROJQUAY-4627) ([#1591](https://github.com/quay/quay/issues/1591))
### Chore: V3.7.11 Changelog Bump (Https
- [a2aa6397a](https://github.com/quay/quay/commit/a2aa6397af6a12ab10b8a985e75ab7c67d9f19fb): //issues.redhat.com/browse/PROJQUAY-4790) ([#1650](https://github.com/quay/quay/issues/1650))
### Chore: V3.7.9 Changelog Bump (Https
- [2ec6405a1](https://github.com/quay/quay/commit/2ec6405a15f6d2b8f3a827ca511ae8195e38942e): //issues.redhat.com/browse/PROJQUAY-4478) ([#1568](https://github.com/quay/quay/issues/1568))
### Cleanup
- [304087f9c](https://github.com/quay/quay/commit/304087f9c911071b083d87fce798b12d52f9ed0d): Remove old validation code (PROJQUAY-4606) ([#1562](https://github.com/quay/quay/issues/1562))
### Config
- [4ebad4dcd](https://github.com/quay/quay/commit/4ebad4dcd8b4d7562171e5c7f56ee133305cb932): Updating Cosign SBOM Media Types on Quay (PROJQUAY-4591) ([#1554](https://github.com/quay/quay/issues/1554))
### Config
- [6eeb45b7c](https://github.com/quay/quay/commit/6eeb45b7c003d582d43cba88f46ecca16d2fc1aa): Set feature flag default for new vulnerability notifications to True ([#1995](https://github.com/quay/quay/issues/1995))
- [9a7239e87](https://github.com/quay/quay/commit/9a7239e8746c2f0c7ec6af28105c777d9d6b5341): updating quota defaults (PROJQUAY-5546) ([#1901](https://github.com/quay/quay/issues/1901))
- [34a6e5fea](https://github.com/quay/quay/commit/34a6e5fea85e13bd00da5e4b8729d6adf6e59f70): clean upload folder by default (PROJQUAY-4395) ([#1731](https://github.com/quay/quay/issues/1731))
- [6bbfdf5e7](https://github.com/quay/quay/commit/6bbfdf5e78e37eeafb3f422253785cf0ddc590a7): Remove whitespace from config (PROJQUAY-4666) ([#1596](https://github.com/quay/quay/issues/1596))
- [ff8043dd8](https://github.com/quay/quay/commit/ff8043dd85732aa96ac7d90218a4ef416ef56cea): Add conftest mediatypes to default Quay configuration (PROJQUAY-4614) ([#1567](https://github.com/quay/quay/issues/1567))
### Cors
- [98d89a1fc](https://github.com/quay/quay/commit/98d89a1fcef2c7ffdec3bfda5ea86f2e9c4261f6): check for request_origin being set (PROJQUAY-5213) ([#1811](https://github.com/quay/quay/issues/1811))
- [017c4f0ba](https://github.com/quay/quay/commit/017c4f0ba1f28acdb22924f3f660f2dbbe4a98ff): Adding missing method type (PROJQUAY-4800) ([#1651](https://github.com/quay/quay/issues/1651))
### Deploy
- [d72b1bb3d](https://github.com/quay/quay/commit/d72b1bb3dc8b0c01be567417dc004c414db8b74d): Allow for dynamic service names (PROJQUAY-5103) ([#1759](https://github.com/quay/quay/issues/1759))
- [aa78a8c80](https://github.com/quay/quay/commit/aa78a8c80faea723cb7503bfbeb0137b47477525): add value for empty annotation (PROJQUAY-3860) ([#1755](https://github.com/quay/quay/issues/1755))
- [a0ea7d7bf](https://github.com/quay/quay/commit/a0ea7d7bf645f20315cbe521fe01f34f58b98086): add annotation for disabling DVO check (PROJQUAY-3680) ([#1753](https://github.com/quay/quay/issues/1753))
- [633cfaec4](https://github.com/quay/quay/commit/633cfaec40b1be7ac1f335fef5691e0eef34146d): fix units in slo panel (PROJQUAY-4956) ([#1749](https://github.com/quay/quay/issues/1749))
- [b39876d5e](https://github.com/quay/quay/commit/b39876d5e685e2121ca33f307436ad401275cc91): change push-pull panel (PROJQUAY-4956) ([#1735](https://github.com/quay/quay/issues/1735))
- [f3f608f22](https://github.com/quay/quay/commit/f3f608f22c82e0af2aa76ac50bb3fdbde7b9e00e): change slo dashboard (PROJQUAY-5026) ([#1732](https://github.com/quay/quay/issues/1732))
- [ea0f6f024](https://github.com/quay/quay/commit/ea0f6f02488c854512aa57f3e73d7a5b03b5ebed): update slo dashboard (PROJQUAY-4488) ([#1712](https://github.com/quay/quay/issues/1712))
- [b0b35184f](https://github.com/quay/quay/commit/b0b35184f94dbe337aa6c54c94c1d07df2f3ef68): add weight to anti-affinity (PROJQUAY-3684) ([#1711](https://github.com/quay/quay/issues/1711))
- [45a40d4d6](https://github.com/quay/quay/commit/45a40d4d6a6ee98f07605dc9cc71a238ba059768): add podAntiAffinity to deployment (PROJQUAY-3684) ([#1700](https://github.com/quay/quay/issues/1700))
- [a6177291c](https://github.com/quay/quay/commit/a6177291c1ff2af207a6f18812a471133fe3bb16): add panel to dashboard (PROJQUAY-4486) ([#1698](https://github.com/quay/quay/issues/1698))
- [b69f3f36a](https://github.com/quay/quay/commit/b69f3f36af0f3a7f80e57cd291b6b523576634ee): fix api panels in dashboard (PROJQUAY-4485) ([#1668](https://github.com/quay/quay/issues/1668))
- [cc5c3c799](https://github.com/quay/quay/commit/cc5c3c7996d9a498d890ea124fffb878551519ba): update grafana dashboard (PROJQUAY-4484) ([#1655](https://github.com/quay/quay/issues/1655))
- [ad4c13d71](https://github.com/quay/quay/commit/ad4c13d713f1022ba571e21580417b23ed86905f): Add deployment manifests for CloudFlare (PROJQUAY-3512) ([#1604](https://github.com/quay/quay/issues/1604))
### Feat
- [be1bddfd6](https://github.com/quay/quay/commit/be1bddfd6a5bcedec411bb0140c6f153a4d044b3): Allow action logs to be forwarded to Splunk (PROJQUAY-4993) ([#1764](https://github.com/quay/quay/issues/1764))
### Fix
- [80cd9c332](https://github.com/quay/quay/commit/80cd9c332492bf29fd8139c8abfeef4c4ff9b6f5): Pass CONTAINER_RUNTIME to quay-builder (PROJQUAY-5910) ([#2105](https://github.com/quay/quay/issues/2105))
### Geo-Rep
- [0e08328b1](https://github.com/quay/quay/commit/0e08328b1d4ca9a7361aade8a1e190f99cbc4223): Initialize features from config in util script (PROJQUAY-5627) ([#1967](https://github.com/quay/quay/issues/1967))
- [958196757](https://github.com/quay/quay/commit/958196757f63b70391562b09e922959a04c35c84): Add util script to remove geo-rep location and corresponding image locations (PROJQUAY-4995) ([#1943](https://github.com/quay/quay/issues/1943))
### Georep
- [b5b7aabef](https://github.com/quay/quay/commit/b5b7aabefa4b261e40b840fe7836b5c08bad544e): Add error handling for remove location script (PROJQUAY-5878) ([#2094](https://github.com/quay/quay/issues/2094))
### Healthcheck
- [2dd0d3e24](https://github.com/quay/quay/commit/2dd0d3e248d5dc23097f65a283661ef5972edd05): fix invalid Exception attribute (PROJQUAY-5047) ([#1782](https://github.com/quay/quay/issues/1782))
### Ldap
- [b2a5b3abb](https://github.com/quay/quay/commit/b2a5b3abb73fd7846a3d8061a02b71c76133ce50): Don't convert dashes to underscores in usernames (PROJQUAY-5253) ([#1808](https://github.com/quay/quay/issues/1808))
### Locking
- [780bca5ee](https://github.com/quay/quay/commit/780bca5eeb4b72ba1517134874fc853d7045f381): change log severity (PROJQUAY-5221) ([#1820](https://github.com/quay/quay/issues/1820))
### Login
- [c5ea9fa16](https://github.com/quay/quay/commit/c5ea9fa16924b865822f902811e3d10d74743047): Use dedicated mailing list for export compliance email (PROJQUAY-4844) ([#1730](https://github.com/quay/quay/issues/1730))
- [68844dbf5](https://github.com/quay/quay/commit/68844dbf5e6fbfe814b0c917a3026efc3f982639): Re-raise the export compliance exception on RHSSO (prod) (PROJQUAY-4844) ([#1726](https://github.com/quay/quay/issues/1726))
- [f2b70c503](https://github.com/quay/quay/commit/f2b70c50316c8c6fe24496e1060b8327006aed9f): Re-raise the export compliance exception on RHSSO (PROJQUAY-4844) ([#1725](https://github.com/quay/quay/issues/1725))
- [cb590f9a6](https://github.com/quay/quay/commit/cb590f9a636ccc09daf8a62479c646a2c1246c9d): Add error message for exprot compliance hold (PROJQUAY-4844) ([#1715](https://github.com/quay/quay/issues/1715))
- [442bb1689](https://github.com/quay/quay/commit/442bb1689dc42b919b6472e65a31ef8346c9cf1c): Use the correct username for export compliance (PROJQUAY-4844) ([#1696](https://github.com/quay/quay/issues/1696))
- [5bd242640](https://github.com/quay/quay/commit/5bd2426400d46f350b97755974cdc2e9dfc4588b): Add subject in debug logs for export compliance (PROJQUAY-4844) ([#1695](https://github.com/quay/quay/issues/1695))
### Logs
- [0c2f4c922](https://github.com/quay/quay/commit/0c2f4c9224e7d72fcf978c0f51bfaa44a9359319): Add autologin to splunk's connect() to allow retries (PROJQUAY-5621) ([#1957](https://github.com/quay/quay/issues/1957))
- [171f9cc14](https://github.com/quay/quay/commit/171f9cc14c182bd4d928964cbcea1504b2cc9449): ssl_ca_path should be optional (PROJQUAY-4993) ([#1920](https://github.com/quay/quay/issues/1920))
- [490a6b2ce](https://github.com/quay/quay/commit/490a6b2ce8d4fd24147f39a04ca8339a94772cce): Add SSL cert support and test coverage for splunk logging (PROJQUAY-4993) ([#1878](https://github.com/quay/quay/issues/1878))
- [41cd8330d](https://github.com/quay/quay/commit/41cd8330d0e7be8941776dc4e06957017f5fa605): add audit log events for login/logout to Quay (PROJQUAY-2344) ([#1866](https://github.com/quay/quay/issues/1866))
- [37e4990b0](https://github.com/quay/quay/commit/37e4990b075ab7268d2707e032f4022093b1e76d): Add audit logs for organization and user namespace activities (PROJQUAY-3482) ([#1846](https://github.com/quay/quay/issues/1846))
- [ed86a102c](https://github.com/quay/quay/commit/ed86a102ce0c619033714e0afe30a71a331465f4): validate date range is within configuration (PROJQUAY-4959) ([#1707](https://github.com/quay/quay/issues/1707))
- [1bd016fda](https://github.com/quay/quay/commit/1bd016fda56c1a7bd0940e6a204476c5777198b7): Add repository information for build audit logs (PROJQUAY-4726) ([#1705](https://github.com/quay/quay/issues/1705))
- [33451ca96](https://github.com/quay/quay/commit/33451ca96e3996a7107d8645dcdec178cda420cc): audit logs on manual build triggers and build cancellations (PROJQUAY-4726) ([#1682](https://github.com/quay/quay/issues/1682))
- [fe2b89d65](https://github.com/quay/quay/commit/fe2b89d6563df35dbe8c6cb891d7cd9f5d90df8d): create action logs on proxy cache config creation/deletion (PROJQUAY-4718) ([#1625](https://github.com/quay/quay/issues/1625))
### Marketplace
- [de8c48fa2](https://github.com/quay/quay/commit/de8c48fa28130f425acc962b739b7ced9a667009): fixing allowed repo count (PROJQUAY-5513) ([#1891](https://github.com/quay/quay/issues/1891))
- [c35394691](https://github.com/quay/quay/commit/c3539469105386150fad2e2163e8afefb3fd26d3): fix path to api cert (PROJQUAY-5409) ([#1870](https://github.com/quay/quay/issues/1870))
- [0a1c7fb22](https://github.com/quay/quay/commit/0a1c7fb22e0ff1261bb49f1c4dc12125d78c2f6d): add reconciler (PROJQUAY-5320) ([#1817](https://github.com/quay/quay/issues/1817))
### Nginx
- [056b6fca3](https://github.com/quay/quay/commit/056b6fca306dc7cbc2a16bc55e92703e195dba43): Minor update to fix toggling issue on Safari (PROJQUAY-4527) ([#1670](https://github.com/quay/quay/issues/1670))
### Oci/Index.Py
- [e262f062b](https://github.com/quay/quay/commit/e262f062b7155a0d35a442ddfc2b3340f0f0bbe5): support docker schema2 sub-manifest types ([#1649](https://github.com/quay/quay/issues/1649))
### Permissions
- [16e532110](https://github.com/quay/quay/commit/16e53211082e007f7704abe7f8f0df9d8f8a8b2b): lazy-load superuser permissions (PROJQUAY-5117) ([#1761](https://github.com/quay/quay/issues/1761))
### Pg
- [133437f23](https://github.com/quay/quay/commit/133437f23146f707058c902dad3150218e4850e6): Add warning log when Postgres version less than 13 ([#218](https://github.com/quay/quay/issues/218))
### Proxy
- [ba29a40b8](https://github.com/quay/quay/commit/ba29a40b80f637aecabb264062488b63c5157bc4): allowing expiring tags with timemachine set to 0 (PROJQUAY-5558) ([#1907](https://github.com/quay/quay/issues/1907))
- [e349762d7](https://github.com/quay/quay/commit/e349762d780c67803e8e2e740178fda7db0b6656): Allow anonymous pulls from registries (PROJQUAY-5273) ([#1906](https://github.com/quay/quay/issues/1906))
### Quay
- [dcf5a377a](https://github.com/quay/quay/commit/dcf5a377a93c2d16bd2400747106adfd88a25982): Cloudfront multi domain (PROJQUAY-4506) ([#1598](https://github.com/quay/quay/issues/1598))
### Quay UI
- [3a90e1b43](https://github.com/quay/quay/commit/3a90e1b433111224b151932c3403af08e3b1bbad): Creating new username for accounts that login via SSO (PROJQUAY-5289) ([#1831](https://github.com/quay/quay/issues/1831))
### Quota
- [6cf0a3531](https://github.com/quay/quay/commit/6cf0a3531b7e5538266d11b12a158b8b11d12f67): calculating registry size (PROJQUAY-5476) ([#1879](https://github.com/quay/quay/issues/1879))
- [cf5090115](https://github.com/quay/quay/commit/cf50901159c5d232bc61c6c3ff142668a9d92651): moving resetting of child manifest temporary tags to delete endpoint (PROJQUAY-5512) ([#1894](https://github.com/quay/quay/issues/1894))
- [e6f2dc335](https://github.com/quay/quay/commit/e6f2dc3354de47d4f3542e77c1b91be6a144dc7b): excluding robots from quota total (PROJQUAY-5469) ([#1871](https://github.com/quay/quay/issues/1871))
- [a2c379d47](https://github.com/quay/quay/commit/a2c379d47c905e5e6649d3a68bd39459e559df58): Include blob deduplication in totals (PROJQUAY-3942) ([#1751](https://github.com/quay/quay/issues/1751))
### Registry
- [23b39720d](https://github.com/quay/quay/commit/23b39720d1062fa917926e0f52c14fc886101605): add option to ignore unknown mediatypes (PROJQUAY-5018) ([#1750](https://github.com/quay/quay/issues/1750))
### Repomirror
- [ff66a93eb](https://github.com/quay/quay/commit/ff66a93eb7c1b466b2dffd5e62187d7824e6ccad): Add default value for `REPO_MIRROR_ROLLBACK`to config (PROJQUAY-4296) ([#1786](https://github.com/quay/quay/issues/1786))
- [15ea8350d](https://github.com/quay/quay/commit/15ea8350db3dd3321801b9b7b8fed8ba252a5b30): Use skopeo list-tags to get repo tags (PROJQUAY-2179) ([#1427](https://github.com/quay/quay/issues/1427))
### Revert "Chore
- [fe4f7593e](https://github.com/quay/quay/commit/fe4f7593eafe890dff68fc2628485b487c4cb645): Use stable Cython ([#2025](https://github.com/quay/quay/issues/2025))" ([#2042](https://github.com/quay/quay/issues/2042))
- [209299fc8](https://github.com/quay/quay/commit/209299fc80897f7a7d4b1bf15e047064d40021f9): Bump PyYAML ([#2022](https://github.com/quay/quay/issues/2022))" ([#2041](https://github.com/quay/quay/issues/2041))
- [04358d26a](https://github.com/quay/quay/commit/04358d26af974da57b627ab186137a091668fff7): Update Dockerfile to reduce size of image (PROJQUAY-4837) ([#1675](https://github.com/quay/quay/issues/1675))" ([#1678](https://github.com/quay/quay/issues/1678))
- [e4e00f706](https://github.com/quay/quay/commit/e4e00f706a065eeb5fd889a0c2273efa07cd7fb5): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1557](https://github.com/quay/quay/issues/1557))" ([#1642](https://github.com/quay/quay/issues/1642))
### Revert "Secscan
- [5e4ae6495](https://github.com/quay/quay/commit/5e4ae6495a41fd770ea3a986a66d5100e3ab2e75): add metric for scan results (PROJQUAY-4488) ([#1674](https://github.com/quay/quay/issues/1674))" ([#1714](https://github.com/quay/quay/issues/1714))
### Scripts
- [facb4b1e5](https://github.com/quay/quay/commit/facb4b1e5b45eafb25e7f3ae0cbdf90e21a38550): push to ecr backup when building quay.io (PROJQUAY-3273) ([#1578](https://github.com/quay/quay/issues/1578))
### Secscan
- [c3fc3a82a](https://github.com/quay/quay/commit/c3fc3a82ab3280d6df51fcbb955f197a55e39ebe): send notifications for new indexes (PROJQUAY-4659) ([#1813](https://github.com/quay/quay/issues/1813))
- [4aa84a528](https://github.com/quay/quay/commit/4aa84a528c7ad47993c0e8ee123053a48a388644): fix string to int conversion (PROJQUAY-4395) ([#1736](https://github.com/quay/quay/issues/1736))
- [e1985942a](https://github.com/quay/quay/commit/e1985942a6eab3b553c35364bcbe365dd4538d72): handle non backfilled layers_compressed_size (PROJQUAY-4395) ([#1734](https://github.com/quay/quay/issues/1734))
- [d84b67c73](https://github.com/quay/quay/commit/d84b67c73ca6d86d0301d90943f79f683c8dad2e): add scan metric (PROJQUAY-4488) ([#1719](https://github.com/quay/quay/issues/1719))
- [80fdb9246](https://github.com/quay/quay/commit/80fdb92462ee31a1b56785a7e495c254da16a764): add config to limit manifests with layer size too large to index (PROJQUAY-4957) ([#1733](https://github.com/quay/quay/issues/1733))
- [709487b36](https://github.com/quay/quay/commit/709487b36306fb7721b5cfde0a7648dc83a6bb83): add timeout to indexing requests ([#1727](https://github.com/quay/quay/issues/1727))
- [8f9d6c944](https://github.com/quay/quay/commit/8f9d6c9447b3e8dc8d0b94dad4417b5bbeb41ff4): add metric for scan results (PROJQUAY-4488) ([#1674](https://github.com/quay/quay/issues/1674))
- [84786b9c6](https://github.com/quay/quay/commit/84786b9c6fcf851c2beeb04e1c61683ec22dd46f): Correct links (PROJQUAY-2164) ([#1552](https://github.com/quay/quay/issues/1552))
- [98801bfd3](https://github.com/quay/quay/commit/98801bfd3e8cb0b81f83cbbcac0346302eef7b8c): Generate key to reduce vulnerabilities (PROJQUAY-4562) ([#1547](https://github.com/quay/quay/issues/1547))
### Secscan_model
- [375782470](https://github.com/quay/quay/commit/37578247088bc86e80f33f106d8aac5177b488f0): attempt urldecoding `fixed_in_version` (PROJQUAY-5886) ([#2063](https://github.com/quay/quay/issues/2063))
### Security
- [95a593252](https://github.com/quay/quay/commit/95a5932528cde8937a21cf88fe45a5664c44489f): Change error messages in UI during LDAP login (PROJQUAY-4845) ([#1767](https://github.com/quay/quay/issues/1767))
### Storage
- [638883798](https://github.com/quay/quay/commit/63888379812908c52c22d951b794af04545835b2): add option to validate all configured storages (PROJQUAY-5074) ([#1752](https://github.com/quay/quay/issues/1752))
- [0ae31c6eb](https://github.com/quay/quay/commit/0ae31c6ebcbc1441a18e33eb2e3c8be1c1e90d81): Add MultiCDN storage provider (PROJQUAY-5048) ([#1747](https://github.com/quay/quay/issues/1747))
- [f4d9dda27](https://github.com/quay/quay/commit/f4d9dda27d59df582b73d0a57122cae335123799): Add **kwargs to get_direct_download_url for CloudFlare storage (PROJQUAY-3512) ([#1594](https://github.com/quay/quay/issues/1594))
- [407355691](https://github.com/quay/quay/commit/407355691ba593ca9a26ffd9be48cd4826c89669): Add Cloudflare as a CDN provider for an S3 backed storage (PROJQUAY-3699) ([#1294](https://github.com/quay/quay/issues/1294))
### Storagereplication
- [c0efc7520](https://github.com/quay/quay/commit/c0efc75207a50cf6d168fe16bc887ff43c834d8b): add retry logic without exhausting queue retries (PROJQUAY-4793) ([#1832](https://github.com/quay/quay/issues/1832))
- [2e5f25726](https://github.com/quay/quay/commit/2e5f25726aae04c6527a2c8a5399d3e6ab03cf7a): sleep on unexpected exception for retry (PROJQUAY-4792) ([#1792](https://github.com/quay/quay/issues/1792))
### Superuser
- [9adf2d8cf](https://github.com/quay/quay/commit/9adf2d8cf05303668362d176ac655e9969408116): paginate user's list (PROJQUAY-4297) ([#1881](https://github.com/quay/quay/issues/1881))
- [c505a6bae](https://github.com/quay/quay/commit/c505a6bae8c93c4bead3acffc189c4d5e5bfef96): paginating superuser organization list (PROJQUAY-4297) ([#1876](https://github.com/quay/quay/issues/1876))
### Superusers
- [45d00a6b8](https://github.com/quay/quay/commit/45d00a6b8ff9989e893c656a3e71ad7cf09d144f): gives superusers access to team invite api (PROJQUAY-4765) ([#1694](https://github.com/quay/quay/issues/1694))
- [64ec15605](https://github.com/quay/quay/commit/64ec15605c6dd8d3e1d66442c97a4511c6d22d04): grant superusers additinonal org permissions (PROJQUAY-4687) ([#1613](https://github.com/quay/quay/issues/1613))
### Tox
- [5f43b3f81](https://github.com/quay/quay/commit/5f43b3f81e1e6047ebab21357ed2facf6980fa5b): allow /bin/sh (PROJQUAY-5092) ([#1757](https://github.com/quay/quay/issues/1757))
### UI
- [5198db574](https://github.com/quay/quay/commit/5198db57445487a32adcaa066d4acb2ae422de9b): Robot Accounts page perms fix (PROJQUAY-5487) ([#2088](https://github.com/quay/quay/issues/2088))
- [8c21856b7](https://github.com/quay/quay/commit/8c21856b716c9a4279fdf32d3d0ba5290c9479a2): Delete normal user org by super user (PROJQUAY-5639) ([#2008](https://github.com/quay/quay/issues/2008))
- [98a0f8bb4](https://github.com/quay/quay/commit/98a0f8bb4d7a79be95310544c37647baaf0b0ac2): Fixing failing tests ([#1890](https://github.com/quay/quay/issues/1890))
- [c014b6af0](https://github.com/quay/quay/commit/c014b6af03d98a29538ef2f0dd534f2e8a3d4c23): Adding functionality to update organization settings (PROJQUAY-5402) ([#1864](https://github.com/quay/quay/issues/1864))
- [7be6c3d22](https://github.com/quay/quay/commit/7be6c3d22780f4b6811bb3853a271753e2a7021c): Fix visibility of organization and user settings on new UI (PROJQUAY-5500) ([#1882](https://github.com/quay/quay/issues/1882))
- [e6d834f23](https://github.com/quay/quay/commit/e6d834f23d562f7e00f2e63c2d91590870a7a410): Fixing repository name for nested repos (PROJQUAY-5446) ([#1873](https://github.com/quay/quay/issues/1873))
- [37723b964](https://github.com/quay/quay/commit/37723b964cca099b334962df90b4115bc1ae026b): Removing Cancel button from Robot account credentials modal (PROJQUAY-5426) ([#1867](https://github.com/quay/quay/issues/1867))
- [c6f35b3d2](https://github.com/quay/quay/commit/c6f35b3d25cf99f2517cf478e4cc9e5ee55119d9): Removing isHidden from Tab as incompatible with console dot (PROJQUAY-4553) ([#1863](https://github.com/quay/quay/issues/1863))
- [dcd192d52](https://github.com/quay/quay/commit/dcd192d5249e77ccb99c09c86a3a0475172e2bc1): Using organizationName variable and using isHidden to hide tabs (PROJQUAY-4553) ([#1862](https://github.com/quay/quay/issues/1862))
- [d20fd5e74](https://github.com/quay/quay/commit/d20fd5e7468912d6b741aa4594549e1f335e75b6): Robot token fetch & regenerate fix for user namespace (PROJQUAY-5419) ([#1860](https://github.com/quay/quay/issues/1860))
- [22d28f9fc](https://github.com/quay/quay/commit/22d28f9fcdea157d503c36bcac307535f92a3973): Filtering security report vulnerabilities (PROJQUAY-5401) ([#1861](https://github.com/quay/quay/issues/1861))
- [1634f8176](https://github.com/quay/quay/commit/1634f8176b6fe3e7115eaef280aad11817d530e8): Fixing Teams search in Create Robot Wizard (PROJQUAY-5403) ([#1859](https://github.com/quay/quay/issues/1859))
- [b95a4f6aa](https://github.com/quay/quay/commit/b95a4f6aaae9fc9c7ad9ac68dfe4779de13a01f2): Replacing FilterInput with SearchInput in repo search for create robot account wizard (PROJQUAY-5403) ([#1851](https://github.com/quay/quay/issues/1851))
- [155165d6d](https://github.com/quay/quay/commit/155165d6dae4332fd653611dcef22985ffb5e3ef): Replacing FilterInput with SearchInput in Robot accounts page (PROJQUAY-5404) ([#1849](https://github.com/quay/quay/issues/1849))
- [2616bf9b9](https://github.com/quay/quay/commit/2616bf9b9a2ca4075c471c72372f97c4b27c548d): Replacing useRecoil with useState for robot account search (PROJQUAY-5404) ([#1848](https://github.com/quay/quay/issues/1848))
- [d9b9f60c5](https://github.com/quay/quay/commit/d9b9f60c59e741bca7316bf3228c88375d5d553f): Check if org is user for robot creation (PROJQUAY-5398) ([#1847](https://github.com/quay/quay/issues/1847))
- [71cfdca08](https://github.com/quay/quay/commit/71cfdca0879cacbf9affe036b1724776ddf0b406): Fixing repoDetails not defined error ([#1837](https://github.com/quay/quay/issues/1837))
- [60181dae0](https://github.com/quay/quay/commit/60181dae0313ca4023bfe7e4076acf551a3b1ca4): Fix redirection to user/org page (PROJQUAY-4667) ([#1623](https://github.com/quay/quay/issues/1623))
### Ui
- [74d6d8274](https://github.com/quay/quay/commit/74d6d82748df7fc9b5dcb5f1e712fd3be1b7b38f): updating quota size format (PROJQUAY-5471) ([#1886](https://github.com/quay/quay/issues/1886))
- [a681a0b71](https://github.com/quay/quay/commit/a681a0b71da9c1147caa146af8b94d48e63fb909): Fix search in bulk delete of robot accounts (PROJQUAY-5355) ([#1868](https://github.com/quay/quay/issues/1868))
- [0029b8b4a](https://github.com/quay/quay/commit/0029b8b4ae2c44c01ca58b6df2022262dba1cedf): update survey link to new survey (PROJQUAY-5432) ([#1865](https://github.com/quay/quay/issues/1865))
- [93de65397](https://github.com/quay/quay/commit/93de653973c8463eabe8dbeb8ca463a6801dfbbd): Hide organization settings when user is not admin (PROJQUAY-4053) ([#1829](https://github.com/quay/quay/issues/1829))
- [be1424ca3](https://github.com/quay/quay/commit/be1424ca3a1150ec10b5940ffc369ac9abdf10db): Adding option to permanently delete tags past time machine window (PROJQUAY-5303) ([#1853](https://github.com/quay/quay/issues/1853))
- [64e4e3270](https://github.com/quay/quay/commit/64e4e32704181b398129f318b555b1dd0840e6b9): fix last modified date on repo list (PROJQUAY-5408) ([#1854](https://github.com/quay/quay/issues/1854))
- [f22da92e6](https://github.com/quay/quay/commit/f22da92e6b773125f0dbfd5b08bdb9f13886ede9): use route location instead of window.location (PROJQUAY-5392) ([#1844](https://github.com/quay/quay/issues/1844))
- [19259c1cb](https://github.com/quay/quay/commit/19259c1cb0cf9ca0ceb0397b842f4d37089b3266): Refresh auth token for plugin flow on 401 (PROJQUAY-5390) ([#1843](https://github.com/quay/quay/issues/1843))
- [717db76ca](https://github.com/quay/quay/commit/717db76ca20907f74e4eac04c8692c55960f6102): Use the correct endpoint for plugin (PROJQUAY-3203) ([#1842](https://github.com/quay/quay/issues/1842))
- [2db3b186f](https://github.com/quay/quay/commit/2db3b186f9e2bb60251d15fd5b3b7cba90851045): add support for exposing quay UI as a dynamic plugin (PROJQUAY-3203) ([#1799](https://github.com/quay/quay/issues/1799))
- [0e3221e4f](https://github.com/quay/quay/commit/0e3221e4f3c7d9d3c5d86d25ac072b89f52faa3d): Merge quay-ui into quay (PROJQUAY-5315) ([#1827](https://github.com/quay/quay/issues/1827))
- [85218f111](https://github.com/quay/quay/commit/85218f1112677a0af59810859950353465e72456): Hot fix billing information (PROJQUAY-0000) ([#1679](https://github.com/quay/quay/issues/1679))
- [b8cf8932c](https://github.com/quay/quay/commit/b8cf8932cf34c738160a290a9b337018d9daf26b): Repository settings feature flag (PROJQUAY-4565) ([#1677](https://github.com/quay/quay/issues/1677))
- [1a2bb4a4e](https://github.com/quay/quay/commit/1a2bb4a4e918c032bb16a61c4045fcabef886494): Remove add_analytics script from Dockerfile (PROJQUAY-4582) ([#1669](https://github.com/quay/quay/issues/1669))
- [74d8a515f](https://github.com/quay/quay/commit/74d8a515f882db7b5a5ac59c8f4e0399a60f4e34): Remove FEATURE_UI_V2 from analytics scripts (PROJQUAY-4582) ([#1658](https://github.com/quay/quay/issues/1658))
- [c71fd10bc](https://github.com/quay/quay/commit/c71fd10bc2e3a96a41d518fa2e9b8d1b38e8d882): Add script for adobe analytics for quay.io in angular UI (PROJQUAY-4582) ([#1654](https://github.com/quay/quay/issues/1654))
- [8211b774b](https://github.com/quay/quay/commit/8211b774bc8cebd36d923b3710ad7b70711a889f): Show UI toggle on quay.io only to redhat users (PROJQUAY-4804) ([#1653](https://github.com/quay/quay/issues/1653))
- [bc5bc22b1](https://github.com/quay/quay/commit/bc5bc22b1d8bbdeaa841d956661dd4d58073911d): Add script for adobe analytics for quay.io (PROJQUAY-4582) ([#1648](https://github.com/quay/quay/issues/1648))
- [963720190](https://github.com/quay/quay/commit/963720190386460b073782c090319894b3b3936b): Fix font size in superuser page (PROJQUAY-4407) ([#1553](https://github.com/quay/quay/issues/1553))
### Users
- [dba302b5f](https://github.com/quay/quay/commit/dba302b5f162b7800f676cf4789cc4e40898f240): default to true if LDAP_RESTRICTED_USER_FILTER is not set (PROJQUAY-4776) ([#1645](https://github.com/quay/quay/issues/1645))
- [b128936b5](https://github.com/quay/quay/commit/b128936b504dbe0f2083d1784d884cb877db9c97): fix behavior when using ldap and restricted user whitelist is set (PROJQUAY-4767) ([#1640](https://github.com/quay/quay/issues/1640))
- [7cd55ea0c](https://github.com/quay/quay/commit/7cd55ea0cd4a3fc7a995a26be51e8709bc1785be): fix create repo on push on orgs for restricted users (PROJQUAY-4732) ([#1634](https://github.com/quay/quay/issues/1634))
- [0caa4203e](https://github.com/quay/quay/commit/0caa4203eccc21895a5e84322e68db18d5ad959f): prevent CREATE_NAMESPACE_ON_PUSH is restricted (PROJQUAY-4702) ([#1621](https://github.com/quay/quay/issues/1621))
- [8fc03857c](https://github.com/quay/quay/commit/8fc03857cbd3cde85217138389fc08dbecfc2b53): when set, grant superusers repository permissions. ([#1620](https://github.com/quay/quay/issues/1620))
- [ef8ad2c3e](https://github.com/quay/quay/commit/ef8ad2c3e1efec3719ed6ceb249acf9b7b617fd9): prevent creating repo on push for restricted users (PROJQUAY-4706) ([#1614](https://github.com/quay/quay/issues/1614))
- [c84067a4d](https://github.com/quay/quay/commit/c84067a4d6a1a4442c13f841aab9cd448857db37): add restricted users' filter (PROJQUAY-1245) ([#1551](https://github.com/quay/quay/issues/1551))
### Util
- [230fd24f3](https://github.com/quay/quay/commit/230fd24f3d3bb6b899442dfc6be1ffde8e30bc2c): Reading new UI feedback form url from config parameter (PROJQUAY-5463) ([#1902](https://github.com/quay/quay/issues/1902))
- [3035f46f5](https://github.com/quay/quay/commit/3035f46f569bc46cd59ec1c7b63fe2cba35d0e04): Clean up and adding make target to install pre-commit hooks(PROJQUAY-000) ([#1587](https://github.com/quay/quay/issues/1587))
- [e8e5d5d90](https://github.com/quay/quay/commit/e8e5d5d90461cca38a4367be603ecdbb2fce956c): Adding git pre-commit checks (PROJQUAY-4658) ([#1585](https://github.com/quay/quay/issues/1585))
### [Redhat-3.9] Api
- [1239477f5](https://github.com/quay/quay/commit/1239477f546e2be0ccebbc10712701d2d207dd4f): Adding ignore timezone flag when parsing datetime (PROJQUAY-5360) ([#2079](https://github.com/quay/quay/issues/2079))
- [2afab1c67](https://github.com/quay/quay/commit/2afab1c67473cfa7cfa16878705b55c905b20625): add permanently delete tag usage log (PROJQUAY-5496) ([#1926](https://github.com/quay/quay/issues/1926))
### [Redhat-3.9] Authentication(LDAP)
- [6be4d052f](https://github.com/quay/quay/commit/6be4d052ff8a841d35dbfd69fe7bfdf674302ace): allow LDAP referrals to not be followed (PROJQUAY-5291)  ([#1922](https://github.com/quay/quay/issues/1922))
### [Redhat-3.9] Build(Deps)
- [648f9571e](https://github.com/quay/quay/commit/648f9571e3a241be638929c66b2012f78a2ee201): bump golang.org/x/net (PROJQUAY-5339) ([#2093](https://github.com/quay/quay/issues/2093))
### [Redhat-3.9] Oci
- [0f8fd65d2](https://github.com/quay/quay/commit/0f8fd65d2ccd0c1a4248aab20a25bbdb5c92367a): Allow optional components in the image config to be set to "null" (PROJQUAY-5634) ([#1964](https://github.com/quay/quay/issues/1964))
### [Redhat-3.9] Pagination
- [81dc79668](https://github.com/quay/quay/commit/81dc79668c5223deb9edeaf5710cc9ef30bd5b78): Fixing paginate for /api/v1/superuser/logs API (PROJQUAY-5360) ([#2011](https://github.com/quay/quay/issues/2011))
### [Redhat-3.9] Storage
- [313a95444](https://github.com/quay/quay/commit/313a95444b010159ddef3ce7446279852b177441): make cloudfront_distribution_org_overrides optional (PROJQUAY-5788) ([#2009](https://github.com/quay/quay/issues/2009))
### [Redhat-3.9] UI
- [b1bab0b93](https://github.com/quay/quay/commit/b1bab0b93dc734d5fd7b537030289540c7ed9bf3): Replace time to wait with event waits in cypress tests ([#2078](https://github.com/quay/quay/issues/2078))
### [Redhat-3.9] Ui
- [fcdb292a4](https://github.com/quay/quay/commit/fcdb292a47653c97291f703da3c24ad756c5628e): display sizes as base 2  (PROJQUAY-5524) ([#1970](https://github.com/quay/quay/issues/1970))
### Pull Requests
- Merge pull request [#2069](https://github.com/quay/quay/issues/2069) from dmage/merge-config-tool-3.9


<a name="v3.8.15"></a>
## [v3.8.15] - 2024-01-24
### Reconfigure
- [2d3512139](https://github.com/quay/quay/commit/2d35121397f1b369fc2dde79f7631f79527cbfaa): Add auth to comit to operator endpoint (PROJQUAY-6598) ([#2631](https://github.com/quay/quay/issues/2631))

<a name="v3.8.14"></a>
## [v3.8.14] - 2023-11-02
### [Redhat-3.8] Build(Deps)
- [d4df6b532](https://github.com/quay/quay/commit/d4df6b532238371107f2a05e34adb6c39e078cb2): bump golang.org/x/net from 0.13.0 to 0.17.0 (PROJQUAY-6208) ([#2447](https://github.com/quay/quay/issues/2447))

<a name="v3.8.13"></a>
## [v3.8.13] - 2023-10-10

<a name="v3.8.12"></a>
## [v3.8.12] - 2023-09-06
### Build(Deps)
- [8340f7071](https://github.com/quay/quay/commit/8340f707143c3f59df83a49560668ff08df88df9): bump pypdf2 from 1.27.6 to 1.27.9 ([#2055](https://github.com/quay/quay/issues/2055))
### Chore
- [1302e11ab](https://github.com/quay/quay/commit/1302e11ab32d88280cb05e473b0871db42a32f70): fix build of PyYAML on linux/ppc64le ([#2113](https://github.com/quay/quay/issues/2113))
### [Redhat-3.8] Chore
- [44fce9e9a](https://github.com/quay/quay/commit/44fce9e9a0b2310504b19385a0cd93fb497f1433): pull changes for s390x from master ([#2112](https://github.com/quay/quay/issues/2112))

<a name="v3.8.11"></a>
## [v3.8.11] - 2023-08-07
### Azure
- [63ed3d953](https://github.com/quay/quay/commit/63ed3d95399a32d511001b71042b74b469b6cf63): Remove parsing of error response (PROJQUAY-3718) ([#167](https://github.com/quay/quay/issues/167))
### Build(Deps)
- [3791ff6a5](https://github.com/quay/quay/commit/3791ff6a559389eec5c26584c4a82e44a10029af): bump decode-uri-component in /pkg/lib/editor ([#192](https://github.com/quay/quay/issues/192))
- [3b1c7dba2](https://github.com/quay/quay/commit/3b1c7dba22de00226fc07801625ff0f718fa1a59): bump socket.io-parser in /pkg/lib/editor ([#213](https://github.com/quay/quay/issues/213))
- [7c252e50c](https://github.com/quay/quay/commit/7c252e50c34d2865461771932712f886199c3f69): bump minimist and karma in /pkg/lib/editor ([#210](https://github.com/quay/quay/issues/210))
### Builders
- [72307569e](https://github.com/quay/quay/commit/72307569e76cf89bcef4d5d3b154e1311981754d): Log errors for Github and Bitbucket trigger validation (PROJQUAY-3125) ([#144](https://github.com/quay/quay/issues/144))
### Certs
- [0cb8bde0f](https://github.com/quay/quay/commit/0cb8bde0f8b63f807d18f0a9f584d476cac73f12): Load certs with both extra_ca_cert_ and extra_ca_certs/ prefix (PROJQUAY-3593)
### Chore
- [e43ee92aa](https://github.com/quay/quay/commit/e43ee92aa09b8f1988e3da9964d65e00e1332493): Use latest go-toolset for config-tool
- [0befa36a0](https://github.com/quay/quay/commit/0befa36a0486b2d6320179bbadfd8aed43919640): Reformat python scripts in config-tool
- [78f27f816](https://github.com/quay/quay/commit/78f27f816b196a972edd1d1dc5502db38e3290e8): Merge config-tool/.github into .github
- [a785405e8](https://github.com/quay/quay/commit/a785405e8959adfdf0893f7b7cd180f58eb0b849): Rename github.com/quay/config-tool to github.com/quay/quay/config-tool
- [b57d88c0f](https://github.com/quay/quay/commit/b57d88c0fc96ea00290a921efa115889a9ec7cd9): Use config-tool from this repo
- [29e28da61](https://github.com/quay/quay/commit/29e28da617e38b03e147155b0eedb8ad7a068529): Move config-tool into its own directory
- [65ea29ad5](https://github.com/quay/quay/commit/65ea29ad58e7e63233e4f72cffd0b13d33ae1146): use isinstance to check instance type ([#2084](https://github.com/quay/quay/issues/2084))
- [5fb076952](https://github.com/quay/quay/commit/5fb076952e16b1bd5f97421a4d8eb5502699d996): Fix regexp in pull_request_linting.yaml ([#2083](https://github.com/quay/quay/issues/2083))
- [aea7ba030](https://github.com/quay/quay/commit/aea7ba03089a775edd06620cf8f7913069cfe992): Use conventional-commit-checker-action for Jira check (PROJQUAY-5672) ([#2082](https://github.com/quay/quay/issues/2082))
- [2fae683a5](https://github.com/quay/quay/commit/2fae683a533659558080e8952be22fa28701e024): v3.8.11 changelog bump (PROJQUAY-5869) ([#2038](https://github.com/quay/quay/issues/2038))
- [cb82a4681](https://github.com/quay/quay/commit/cb82a4681b62e706596ab8a3c01b7c08207dce7a): Bump dependencies (PROJQUAY-5630) ([#211](https://github.com/quay/quay/issues/211))
- [9a562abec](https://github.com/quay/quay/commit/9a562abeca116f5c38a7d343b84bc3eac44779f3): Use buildx v0.11.0-rc2 ([#1960](https://github.com/quay/quay/issues/1960)) ([#2013](https://github.com/quay/quay/issues/2013))
- [290ebbe2c](https://github.com/quay/quay/commit/290ebbe2c04f338dca04b29b533d17e50449624e): Create Quay PR from the same push event
- [11cc59614](https://github.com/quay/quay/commit/11cc596145b5732c7704bda2bb88bca3c98f0233): Use DEPLOY_PAT so that GitHub reacts on new tags
- [4b95f4ddd](https://github.com/quay/quay/commit/4b95f4dddee665d870fe1b5fdf25221725d28cbd): Create PR against Quay for new tags ([#212](https://github.com/quay/quay/issues/212))
- [77b91045c](https://github.com/quay/quay/commit/77b91045cc58716cdb47cd8f17c67110a4b6be9f): Bump http-swagger (PROJQUAY-3643) ([#198](https://github.com/quay/quay/issues/198))
### Ci
- [202973a1b](https://github.com/quay/quay/commit/202973a1b1bf516ae46792ee50775dadf21b713c): Update golang version in CI (PROJQUAY-1605)
### Config
- [509884f6e](https://github.com/quay/quay/commit/509884f6e01b3175b09515188dce7eb2e6ddb68e): Allow download of unvalidated config (PROJQUAY-1925)
### Configtool
- [a1c33a95b](https://github.com/quay/quay/commit/a1c33a95b2c9f495fde520b50307b3f1efc33e25): Add option to override Azure endpoint (PROJQUAY-891) ([#164](https://github.com/quay/quay/issues/164))
### Configvalidation
- [e7fef0e80](https://github.com/quay/quay/commit/e7fef0e80385a6a06a32d3d009e37311936320fa): load only certificates (PROJQUAY-2416) ([#118](https://github.com/quay/quay/issues/118))
### Defaults
- [250e355a3](https://github.com/quay/quay/commit/250e355a3004fefaf5136e4a46280d5f9c1902dc): Add defaults for nested repos and init users (PROJQUAY-2425) ([#130](https://github.com/quay/quay/issues/130))
### Deploy
- [5f9333ce0](https://github.com/quay/quay/commit/5f9333ce08793c186bc1adeee34e8ea3806538fb): use PAT for creating PR on quay repo (PROJQUAY-5048) ([#207](https://github.com/quay/quay/issues/207))
- [11481cd2f](https://github.com/quay/quay/commit/11481cd2f208ff17d14e31c71d10bb63bc6eea89): fix release.yaml quote (PROJQUAY-5048) ([#206](https://github.com/quay/quay/issues/206))
- [28b4036ca](https://github.com/quay/quay/commit/28b4036cae86184ff079fb1c8823f6e400809d74): Create a PR against quay for every release (PROJQUAY-5048) ([#204](https://github.com/quay/quay/issues/204))
- [58f85e46d](https://github.com/quay/quay/commit/58f85e46d95c2e87938c6d1f43c48f32f38d392c): Add workflow to auto release on push (PROJQUAY-5048) ([#200](https://github.com/quay/quay/issues/200))
### Docs
- [589a932b5](https://github.com/quay/quay/commit/589a932b50791df416329fe65d456bf2897eda00): Add documentation for TLS usage (PROJQUAY-4558) ([#188](https://github.com/quay/quay/issues/188))
- [31de43f6c](https://github.com/quay/quay/commit/31de43f6ccc005e6d5009aefdf935f98fe1834fe): Remove link from example .env file
### Editor
- [408c05355](https://github.com/quay/quay/commit/408c05355202e5e325190614c76d65421992cdf5): Remove BITTORRENT_FILENAME_PEPPER from generated config
- [fd0a2762c](https://github.com/quay/quay/commit/fd0a2762c9d6dfe07877d0d152d9ed378034351b): Remove certs from ui scope on select external-tls (PROJQUAY-2528) ([#127](https://github.com/quay/quay/issues/127))
- [0f77b0b41](https://github.com/quay/quay/commit/0f77b0b41c07c860991f196c0b3cfb525a0894dc): Add logic to allow managing/unmanaging of RepoMirror from ui ([#126](https://github.com/quay/quay/issues/126))
- [ef304b75d](https://github.com/quay/quay/commit/ef304b75d280dead30aac42edbe025d6e5aee32b): Add sslmode=verify-full when Postgres cert uploaded (PROJQUAY-2200) ([#111](https://github.com/quay/quay/issues/111))
### Fix
- [6ea08094f](https://github.com/quay/quay/commit/6ea08094fc436f01ddafa2ef9d7680069eb425b9): Pass CONTAINER_RUNTIME to quay-builder (PROJQUAY-5910) ([#2106](https://github.com/quay/quay/issues/2106))
### Frontend
- [a24d87083](https://github.com/quay/quay/commit/a24d870839f27e6138dfdc1703ea36b49226db2e): Set default USERFILES_LOCATION to a valid storage
### Go
- [372289ada](https://github.com/quay/quay/commit/372289ada43db9cf3e2fd10eca3f482b14677c3a): Update golang to version 1.16 (PROJQUAY-1605) ([#176](https://github.com/quay/quay/issues/176))
### Href
- [0d37fb030](https://github.com/quay/quay/commit/0d37fb03055ba891dc89ede742c9fd5becb49c7f): Fix broken link (PROJQUAY-2449) ([#114](https://github.com/quay/quay/issues/114))
### Ldap
- [acc374823](https://github.com/quay/quay/commit/acc3748236b3123fa3ab55faf1d5061eb5d4293c): Remove validation check for users (PROJQUAY-2343) ([#142](https://github.com/quay/quay/issues/142))
### Merge Branch 'FileUploads' Of Https
- [d9dbde226](https://github.com/quay/quay/commit/d9dbde226d12736bcd8b97cf5724bd7f993a60ee): //github.com/quay/config-tool into fileUploads
- [3680dc279](https://github.com/quay/quay/commit/3680dc2798139f03ba205f524d0f81b078706b94): //github.com/quay/config-tool into fileUploads
- [986719579](https://github.com/quay/quay/commit/986719579ccd98710c0c282d26185d88ec4a0e6c): //github.com/quay/config-tool into fileUploads
- [c0e312760](https://github.com/quay/quay/commit/c0e312760248a6adf570b1774d1bbd8276635807): //github.com/quay/config-tool into fileUploads
### Merge Branch 'Master' Of Github.Com
- [0b3e24024](https://github.com/quay/quay/commit/0b3e240243d47db799a00fb0428e50bf83357c92): quay/config-tool
### Merge Branch 'Master' Of Https
- [276308ddc](https://github.com/quay/quay/commit/276308ddcfe4f516db1013c137a7cc3ae1911ece): //github.com/quay/config-tool
- [dce89b564](https://github.com/quay/quay/commit/dce89b5642172325e39bbe3c225949906975aafd): //github.com/quay/config-tool
- [adedb28ab](https://github.com/quay/quay/commit/adedb28ab7fc0e3da59cc25c87413c32dc63f3dd): //github.com/quay/config-tool
### Redis
- [ac69360b8](https://github.com/quay/quay/commit/ac69360b84422c2f9830df11033ad39df42ded0a): Increase Redis timeout from 3 seconds to 10 seconds
### S3validation
- [b40c62ce7](https://github.com/quay/quay/commit/b40c62ce7dd4715f77a074a5affe3dc0ab3b58ff): Pass token during ec2 role auth (PROJQUAY-2983) ([#153](https://github.com/quay/quay/issues/153))
### Securityscanner
- [1a4e817bf](https://github.com/quay/quay/commit/1a4e817bf3f8cbbc2baeb8aa69cf84be7dabcba3): validate introspection endpoint (PROJQUAY-1610)
### Setup
- [92c968765](https://github.com/quay/quay/commit/92c9687656cdf9fcf878ff0553665c89918ef61b): Add ALLOWED_OCI_ARFICAT_TYPES to generated config (PROJQUAY-1032) ([#110](https://github.com/quay/quay/issues/110))
### Smtp
- [764673d2d](https://github.com/quay/quay/commit/764673d2d2152aab600480a07b672bb3d7041e9f): Use TLS certs when connecting to smpt (PROJQUAY-1605) ([#175](https://github.com/quay/quay/issues/175))
### Ssl
- [89755418f](https://github.com/quay/quay/commit/89755418fd08b06682a45bc1d3530e1552fbee94): re-enable .key file loading (PROJQUAY-2511) ([#123](https://github.com/quay/quay/issues/123))
### Storage
- [bbdefcb8e](https://github.com/quay/quay/commit/bbdefcb8eace5dfaf9c5c9f891d47268c4740700): Add CloudFlare and MultiCDN config validation (PROJQUAY-5048) ([#199](https://github.com/quay/quay/issues/199))
- [c5a1a7c0c](https://github.com/quay/quay/commit/c5a1a7c0ccb56c4b432c63d947a1a37a7bde3205): Do not require a storage_path in Distributed Storage Configuration ([#133](https://github.com/quay/quay/issues/133))
### Tls
- [ca5a42804](https://github.com/quay/quay/commit/ca5a4280493c5ee9d99d97f3095fa399b2f98fc1): Set external tls termination flag to false when internal (PROJQUAY-2428) ([#124](https://github.com/quay/quay/issues/124))
### Tlscomponent
- [ddc1b3de8](https://github.com/quay/quay/commit/ddc1b3de8124fc4f922663a949d8dd2c2e10fdc5): changing option message for custom tls (PROJQUAY-2428) ([#117](https://github.com/quay/quay/issues/117))
### Ui
- [761467604](https://github.com/quay/quay/commit/76146760493870bfc8b9860ad901e91ddcf3ad78): Show extra_ca_cert_ prefix (PROJQUAY-3318) ([#158](https://github.com/quay/quay/issues/158))
### Validation
- [4c0a37a4a](https://github.com/quay/quay/commit/4c0a37a4a2c44723ac5fd07d9e1f44577e2c9d66): calls to gcs should always be secure (PROJQUAY-2722) ([#131](https://github.com/quay/quay/issues/131))
- [04973cc13](https://github.com/quay/quay/commit/04973cc13ba89142100898fb4ed827a9452189e5): fix postgres root cert validation (PROJQUAY-2414) ([#113](https://github.com/quay/quay/issues/113))
### Validator
- [c4a3b5db3](https://github.com/quay/quay/commit/c4a3b5db3771b0f32b5ad0c3a6e19723ed028124): Fix database.pem path in config.yaml (PROJQIUAY-4222) ([#181](https://github.com/quay/quay/issues/181))
- [75c713c7e](https://github.com/quay/quay/commit/75c713c7ef7b08f59c7dff649e5c87efba580452): Use user provided endpoint for Gitlab and Github OAuth validations (PROJQUAY-2560) ([#168](https://github.com/quay/quay/issues/168))
- [3bfe148b9](https://github.com/quay/quay/commit/3bfe148b909e59132be99b9b329e07561d730720): Check for IAM role when aws keys missing. (PROJQUAY-1626) ([#109](https://github.com/quay/quay/issues/109))
### Validators
- [f4fd536fc](https://github.com/quay/quay/commit/f4fd536fc38dae19bd1baac6eb32d24f7ca5af4a): Remove cloudfront API calls that may not be included in policy (PROJQUAY-0000)
### [PROJQUAY-1149] Fix: Use Mysql+Pymysql
- [8cac4e770](https://github.com/quay/quay/commit/8cac4e7702a26c2d74b919a27db606c3398bfdc9): // for MySQL DB_URI
### [Redhat-3.8] Api
- [177ac5da6](https://github.com/quay/quay/commit/177ac5da64c763177d85d4a84ae78947741ab5a0): Adding ignore timezone flag when parsing datetime (PROJQUAY-5360) ([#2080](https://github.com/quay/quay/issues/2080))
### [Redhat-3.8] Build(Deps)
- [aa8996f14](https://github.com/quay/quay/commit/aa8996f147a44eb63eb14a6868a165a0cbe0632b): bump golang.org/x/net (PROJQUAY-5339) ([#2095](https://github.com/quay/quay/issues/2095))
### [Redhat-3.8] Pagination
- [7abedb68a](https://github.com/quay/quay/commit/7abedb68a4e46d773085d32938e3fac7e340f9e6): Fixing paginate for /api/v1/superuser/logs API (PROJQUAY-5360) ([#2010](https://github.com/quay/quay/issues/2010))
### [Redhat-3.8] Secscan_model
- [0f134d35b](https://github.com/quay/quay/commit/0f134d35b0e3a67ee6a1175d2fd0cd46ce935dac): attempt urldecoding fixed_in_version (PROJQUAY-5886) ([#2066](https://github.com/quay/quay/issues/2066))
### Pull Requests
- Merge pull request [#2092](https://github.com/quay/quay/issues/2092) from dmage/merge-config-tool-3.8
- Merge pull request [#108](https://github.com/quay/quay/issues/108) from quay/PROJQUAY-1998
- Merge pull request [#107](https://github.com/quay/quay/issues/107) from quay/PROJQUAY-1815
- Merge pull request [#104](https://github.com/quay/quay/issues/104) from syed/add-redis-ssl
- Merge pull request [#106](https://github.com/quay/quay/issues/106) from quay/loggin_refactor
- Merge pull request [#105](https://github.com/quay/quay/issues/105) from quay/scram_fix
- Merge pull request [#100](https://github.com/quay/quay/issues/100) from alecmerdler/PROJQUAY-1610
- Merge pull request [#99](https://github.com/quay/quay/issues/99) from quay/PROJQUAY-1963
- Merge pull request [#98](https://github.com/quay/quay/issues/98) from quay/PROJQUAY-1964
- Merge pull request [#97](https://github.com/quay/quay/issues/97) from quay/ensure_mail_tls_fips
- Merge pull request [#95](https://github.com/quay/quay/issues/95) from thomasmckay/1925-config-download
- Merge pull request [#93](https://github.com/quay/quay/issues/93) from alecmerdler/oidc-tls-client
- Merge pull request [#90](https://github.com/quay/quay/issues/90) from kleesc/set-correct-userfiles-location-default
- Merge pull request [#87](https://github.com/quay/quay/issues/87) from thomasmckay/1633-secret-key
- Merge pull request [#83](https://github.com/quay/quay/issues/83) from alecmerdler/PROJQUAY-1577
- Merge pull request [#80](https://github.com/quay/quay/issues/80) from quay/aioi_gen
- Merge pull request [#82](https://github.com/quay/quay/issues/82) from quay/PROJQUAY-1561
- Merge pull request [#78](https://github.com/quay/quay/issues/78) from quay/PROJQUAY-1270
- Merge pull request [#77](https://github.com/quay/quay/issues/77) from quay/PROJQUAY-1262
- Merge pull request [#76](https://github.com/quay/quay/issues/76) from quay/PROJQUAY-541
- Merge pull request [#74](https://github.com/quay/quay/issues/74) from quay/vendor
- Merge pull request [#72](https://github.com/quay/quay/issues/72) from alecmerdler/PROJQUAY-1306
- Merge pull request [#70](https://github.com/quay/quay/issues/70) from quay/oidc
- Merge pull request [#69](https://github.com/quay/quay/issues/69) from quay/mail_validate
- Merge pull request [#68](https://github.com/quay/quay/issues/68) from quay/swiftV3
- Merge pull request [#67](https://github.com/quay/quay/issues/67) from quay/fix_file_input
- Merge pull request [#66](https://github.com/quay/quay/issues/66) from quay/remove_boolean_omitempty
- Merge pull request [#65](https://github.com/quay/quay/issues/65) from quay/fix_modals
- Merge pull request [#64](https://github.com/quay/quay/issues/64) from quay/swift_validation
- Merge pull request [#63](https://github.com/quay/quay/issues/63) from quay/ldap_query
- Merge pull request [#62](https://github.com/quay/quay/issues/62) from quay/feature_sign
- Merge pull request [#61](https://github.com/quay/quay/issues/61) from quay/cert_port
- Merge pull request [#60](https://github.com/quay/quay/issues/60) from quay/cloudfront
- Merge pull request [#59](https://github.com/quay/quay/issues/59) from quay/dbssl
- Merge pull request [#58](https://github.com/quay/quay/issues/58) from quay/fixjs
- Merge pull request [#56](https://github.com/quay/quay/issues/56) from quay/ldap
- Merge pull request [#55](https://github.com/quay/quay/issues/55) from quay/checkBucket
- Merge pull request [#54](https://github.com/quay/quay/issues/54) from alecmerdler/PROJQUAY-1156
- Merge pull request [#53](https://github.com/quay/quay/issues/53) from BillDett/PROJQUAY-1202
- Merge pull request [#52](https://github.com/quay/quay/issues/52) from quay/switchTLS
- Merge pull request [#51](https://github.com/quay/quay/issues/51) from quay/tls_timeout
- Merge pull request [#50](https://github.com/quay/quay/issues/50) from quay/azure
- Merge pull request [#49](https://github.com/quay/quay/issues/49) from quay/time_machine
- Merge pull request [#48](https://github.com/quay/quay/issues/48) from thomasmckay/1198-deprecated
- Merge pull request [#47](https://github.com/quay/quay/issues/47) from quay/storage_fix
- Merge pull request [#46](https://github.com/quay/quay/issues/46) from quay/cert_fix
- Merge pull request [#45](https://github.com/quay/quay/issues/45) from quay/fix_mail
- Merge pull request [#41](https://github.com/quay/quay/issues/41) from kurtismullins/PROJQUAY-1149
- Merge pull request [#44](https://github.com/quay/quay/issues/44) from quay/gitlab_endpoint
- Merge pull request [#43](https://github.com/quay/quay/issues/43) from quay/tar2
- Merge pull request [#42](https://github.com/quay/quay/issues/42) from quay/clean_dev_env
- Merge pull request [#40](https://github.com/quay/quay/issues/40) from quay/storage_fix
- Merge pull request [#39](https://github.com/quay/quay/issues/39) from quay/debug
- Merge pull request [#38](https://github.com/quay/quay/issues/38) from quay/super_users
- Merge pull request [#37](https://github.com/quay/quay/issues/37) from quay/setup_add_vars
- Merge pull request [#36](https://github.com/quay/quay/issues/36) from quay/clair_setup
- Merge pull request [#29](https://github.com/quay/quay/issues/29) from quay/security_scanner_psk
- Merge pull request [#34](https://github.com/quay/quay/issues/34) from quay/omitempty
- Merge pull request [#35](https://github.com/quay/quay/issues/35) from quay/warn_no_mount
- Merge pull request [#33](https://github.com/quay/quay/issues/33) from quay/cert_load_cli
- Merge pull request [#30](https://github.com/quay/quay/issues/30) from quay/add_nullfix_to_api
- Merge pull request [#31](https://github.com/quay/quay/issues/31) from quay/postgres_pg_check
- Merge pull request [#32](https://github.com/quay/quay/issues/32) from alecmerdler/PROJQUAY-1107
- Merge pull request [#28](https://github.com/quay/quay/issues/28) from quay/tls
- Merge pull request [#27](https://github.com/quay/quay/issues/27) from quay/localstorage_fix
- Merge pull request [#26](https://github.com/quay/quay/issues/26) from quay/chi_migration
- Merge pull request [#24](https://github.com/quay/quay/issues/24) from alecmerdler/distributedstorage-proxy
- Merge pull request [#23](https://github.com/quay/quay/issues/23) from alecmerdler/PROJQUAY-909
- Merge pull request [#14](https://github.com/quay/quay/issues/14) from thomasmckay/npm
- Merge pull request [#21](https://github.com/quay/quay/issues/21) from alecmerdler/distributedstorage-unmarshal
- Merge pull request [#19](https://github.com/quay/quay/issues/19) from alecmerdler/PROJQUAY-1064
- Merge pull request [#18](https://github.com/quay/quay/issues/18) from quay/repo_mirror
- Merge pull request [#16](https://github.com/quay/quay/issues/16) from alecmerdler/PROJQUAY-909
- Merge pull request [#17](https://github.com/quay/quay/issues/17) from alecmerdler/PROJQUAY-1029
- Merge pull request [#15](https://github.com/quay/quay/issues/15) from quay/remove-hardcoded-conf-path
- Merge pull request [#13](https://github.com/quay/quay/issues/13) from quay/fileUploads
- Merge pull request [#11](https://github.com/quay/quay/issues/11) from josephschorr/config-editor
- Merge pull request [#10](https://github.com/quay/quay/issues/10) from alecmerdler/pull-request-template
- Merge pull request [#9](https://github.com/quay/quay/issues/9) from alecmerdler/fix-json-tags-hostsettings
- Merge pull request [#8](https://github.com/quay/quay/issues/8) from alecmerdler/distributedstorage-omitempty
- Merge pull request [#7](https://github.com/quay/quay/issues/7) from alecmerdler/dbconnectionargs-omitempty
- Merge pull request [#6](https://github.com/quay/quay/issues/6) from alecmerdler/json-tags
- Merge pull request [#5](https://github.com/quay/quay/issues/5) from alecmerdler/distributedstorage-fieldgroup
- Merge pull request [#4](https://github.com/quay/quay/issues/4) from alecmerdler/securityscanner-typefix
- Merge pull request [#3](https://github.com/quay/quay/issues/3) from quay/remove_validate_dep
- Merge pull request [#2](https://github.com/quay/quay/issues/2) from quay/remove_validate_dep
- Merge pull request [#1](https://github.com/quay/quay/issues/1) from quay/new_schema


<a name="v3.8.10"></a>
## [v3.8.10] - 2023-06-23
### Chore
- [d1e2d0f12](https://github.com/quay/quay/commit/d1e2d0f12925464fcd4b7b249963d2372720f53f): v3.8.10 changelog bump (PROJQUAY-5677) ([#1991](https://github.com/quay/quay/issues/1991))
### Db
- [a7cfd6eee](https://github.com/quay/quay/commit/a7cfd6eeeed5f8081beb4251745b9057de8f9a2a): handle readonly mode when updating repo size cache (PROJQUAY-4854) ([#1930](https://github.com/quay/quay/issues/1930))

<a name="v3.8.9"></a>
## [v3.8.9] - 2023-06-07
### Chore
- [45487213a](https://github.com/quay/quay/commit/45487213a2a55dc29eca624663dc3c1bd3ebf1c7): v3.8.9 changelog bump (PROJQUAY-5607) ([#1946](https://github.com/quay/quay/issues/1946))
- [3747f70e5](https://github.com/quay/quay/commit/3747f70e52259b4b415aaff87b40767c84d4e3a0): update ppc64le builder ([#1911](https://github.com/quay/quay/issues/1911))
- [b80166b02](https://github.com/quay/quay/commit/b80166b02352e035e3b90c6fd69b586a703d2f94): Use external builders ([#1910](https://github.com/quay/quay/issues/1910))
### Proxy
- [47d50900b](https://github.com/quay/quay/commit/47d50900bdfd38c76f2f9f2ce5fbfb8e45ae6755): Allow anonymous pulls from registries (PROJQUAY-5273) ([#1908](https://github.com/quay/quay/issues/1908))
### Superuser
- [540cf0f88](https://github.com/quay/quay/commit/540cf0f88997e81919b4438c426c0e64fd2c71be): paginate user's list (PROJQUAY-4297) ([#1881](https://github.com/quay/quay/issues/1881)) ([#1909](https://github.com/quay/quay/issues/1909))
### [Redhat-3.8] Superuser
- [9c198c698](https://github.com/quay/quay/commit/9c198c6981c3c67a1a9604195ebda363a8b41dd8): paginating superuser organization list (PROJQUAY-4297) ([#1896](https://github.com/quay/quay/issues/1896))

<a name="v3.8.8"></a>
## [v3.8.8] - 2023-05-17
### Chore
- [9c27dadc7](https://github.com/quay/quay/commit/9c27dadc754587157a13d45823eb6a8df207ad3c): v3.8.8 changelog bump (PROJQUAY-5514) ([#1889](https://github.com/quay/quay/issues/1889))
- [517d3b35a](https://github.com/quay/quay/commit/517d3b35a1e6dbfcb56b57e5d5c5ea4710216dc3): Remove cachito magic for PyPDF2 ([#1885](https://github.com/quay/quay/issues/1885))
### Storagereplication
- [1cc45a7b3](https://github.com/quay/quay/commit/1cc45a7b325d65b5f9738e4e17491b236bb1a0cb): add retry logic without exhausting queue retries (PROJQUAY-4793) ([#1884](https://github.com/quay/quay/issues/1884))

<a name="v3.8.7"></a>
## [v3.8.7] - 2023-04-26
### Chore
- [d60d6e42a](https://github.com/quay/quay/commit/d60d6e42ab6fab375574cbcdb6ef8d19158f6e4e): v3.8.7 changelog bump (PROJQUAY-5352) ([#1836](https://github.com/quay/quay/issues/1836))
- [3db022180](https://github.com/quay/quay/commit/3db022180a41138a7f84994830064640f2846564): Ensure use of HTTP 1.1 when proxying storage (PROJQUAY-5140) We were not enforcing the use of `HTTP 1.1` when storage proxy was concerned. This causes problems in certain complex scenarios. ([#1828](https://github.com/quay/quay/issues/1828))

<a name="v3.8.6"></a>
## [v3.8.6] - 2023-04-12
### Build(Deps)
- [f218831c5](https://github.com/quay/quay/commit/f218831c5162f5159b26e7787cf65f0d617bb90d): bump certifi from 2019.11.28 to 2022.12.7 ([#1823](https://github.com/quay/quay/issues/1823))
### Chore
- [12b0bc236](https://github.com/quay/quay/commit/12b0bc236bea594024427d2aa66756bc8484fb8b): v3.8.6 changelog bump (PROJQUAY-5279) ([#1824](https://github.com/quay/quay/issues/1824))
- [7761140e2](https://github.com/quay/quay/commit/7761140e24a2bc537567f48f2b8e63d88d514e30): Pin distribution-spec conformance tests ([#1816](https://github.com/quay/quay/issues/1816))
### Storagereplication
- [3809d7ff4](https://github.com/quay/quay/commit/3809d7ff428d8342a4acad55a7fef46ff04d8a83): sleep on unexpected exception for retry (PROJQUAY-4792) ([#1810](https://github.com/quay/quay/issues/1810))

<a name="v3.8.5"></a>
## [v3.8.5] - 2023-03-21
### Build(Deps)
- [c38bbef98](https://github.com/quay/quay/commit/c38bbef98cb6338f784130f1ee6ffdaa701138bd): bump setuptools from 63.4.0 to 65.5.1 ([#1797](https://github.com/quay/quay/issues/1797))
- [e4a562b58](https://github.com/quay/quay/commit/e4a562b58bc111bcf4a6faca0511f97d1a96a84d): reduce CVEs in dependencies and runtime environment (PROJQUAY-4777) ([#1644](https://github.com/quay/quay/issues/1644)) ([#1795](https://github.com/quay/quay/issues/1795))
### Chore
- [9ca883899](https://github.com/quay/quay/commit/9ca883899ebdf7af66957b542b0fcf6f483cd24c): v3.8.5 changelog bump (PROJQUAY-5228) ([#1805](https://github.com/quay/quay/issues/1805))
- [5695cbf9d](https://github.com/quay/quay/commit/5695cbf9dd28d5bf23a34209394e1ce54eecb697): Downgrade cryptography to 3.3.2 (PROJQUAY-5120) ([#1804](https://github.com/quay/quay/issues/1804))
- [5af451df5](https://github.com/quay/quay/commit/5af451df5af503201e1c71a011a14e98cfead890): Add setuptools-rust as a build dependency ([#1798](https://github.com/quay/quay/issues/1798))
- [7e2eab2e9](https://github.com/quay/quay/commit/7e2eab2e9a6c8e558c232b1aa7bad09ccfd57eeb): backport requirements.txt changes (PROJQUAY-4777) ([#1781](https://github.com/quay/quay/issues/1781))
### [Redhat-3.8] Chore
- [54799d696](https://github.com/quay/quay/commit/54799d6963e6ca4d22d62561ec9effed8b470b30): Bump pyOpenSSL and cryptography (PROJQUAY-5120) ([#1796](https://github.com/quay/quay/issues/1796))
### [Redhat-3.8] Security
- [3b38e8593](https://github.com/quay/quay/commit/3b38e85935d1142e0af15bdc35f76a920d4e76cc): Change error messages in UI during LDAP login (PROJQUAY-4845) ([#1801](https://github.com/quay/quay/issues/1801))

<a name="v3.8.4"></a>
## [v3.8.4] - 2023-03-10
### Chore
- [abc58174e](https://github.com/quay/quay/commit/abc58174e562709245069c12b0b6df4e8e10507d): v3.8.4 changelog bump (PROJQUAY-5148) ([#1780](https://github.com/quay/quay/issues/1780))
- [4b29cd5b4](https://github.com/quay/quay/commit/4b29cd5b42dd8bcad4729bbc9b5db05399b2ff58): Bump Authlib (PROJQUAY-5120) ([#1776](https://github.com/quay/quay/issues/1776))
### Healthcheck
- [9858a0d86](https://github.com/quay/quay/commit/9858a0d86d889e6335fa75816344b2c65fc0a608): fix invalid Exception attribute (PROJQUAY-5047) ([#1783](https://github.com/quay/quay/issues/1783))
### Permissions
- [0caa7786e](https://github.com/quay/quay/commit/0caa7786ec529fc01bcfa3fe9f3672a75906386e): lazy-load superuser permissions (PROJQUAY-5117) ([#1779](https://github.com/quay/quay/issues/1779))
### Storage
- [1c191a2f1](https://github.com/quay/quay/commit/1c191a2f106edc06a7ed34d60b333e75097886a0): add option to validate all configured storages (PROJQUAY-5074) ([#1768](https://github.com/quay/quay/issues/1768))
### Tox
- [cd2cc5c37](https://github.com/quay/quay/commit/cd2cc5c37ae2fb42b3c7fa8bb15e8952a1e78fbd): allow /bin/sh (PROJQUAY-5092) ([#1769](https://github.com/quay/quay/issues/1769))

<a name="v3.8.3"></a>
## [v3.8.3] - 2023-02-28
### Chore
- [02caa532c](https://github.com/quay/quay/commit/02caa532c7e90f49cddba218426187e1ae1faef0): v3.8.3 changelog bump (PROJQUAY-5062) ([#1766](https://github.com/quay/quay/issues/1766))

<a name="v3.8.2"></a>
## [v3.8.2] - 2023-02-07
### Build(Deps)
- [53ca62b86](https://github.com/quay/quay/commit/53ca62b867d65b0c854173a79eb0caee5f35a2a2): bump oauthlib from 3.2.1 to 3.2.2 ([#1742](https://github.com/quay/quay/issues/1742))
- [1ab53c385](https://github.com/quay/quay/commit/1ab53c38512cb1dc3ef72000ff17289d65f909ef): bump pillow from 9.0.1 to 9.3.0 ([#1739](https://github.com/quay/quay/issues/1739))
### Chore
- [7547f6f5b](https://github.com/quay/quay/commit/7547f6f5b686bc582f40dd2f5428c88075fa2262): Remove appr dependencies (PROJQUAY-4992) ([#1743](https://github.com/quay/quay/issues/1743))
- [ce694e04e](https://github.com/quay/quay/commit/ce694e04eacbe03db4bf54a445007b55cc70a5a8): remove deprecated appr code (PROJQUAY-4992) ([#1729](https://github.com/quay/quay/issues/1729))
### Config
- [08fae2eeb](https://github.com/quay/quay/commit/08fae2eeb23b68ed7d23cc97562644845fb52b7b): clean upload folder by default (PROJQUAY-4395) ([#1741](https://github.com/quay/quay/issues/1741))
### Logs
- [8c5629061](https://github.com/quay/quay/commit/8c56290617f4075d79bf8455833d76d909b4ff14): Add repository information for build audit logs (PROJQUAY-4726) ([#1720](https://github.com/quay/quay/issues/1720))

<a name="v3.8.1"></a>
## [v3.8.1] - 2023-01-24
### Chore
- [136e97349](https://github.com/quay/quay/commit/136e973499fc9d9714367dcdfec493e7b45101c2): v3.8.1 changelog bump (PROJQUAY-4716) ([#1723](https://github.com/quay/quay/issues/1723))
### Chore: V3.7.11 Changelog Bump (Https
- [8238c7550](https://github.com/quay/quay/commit/8238c75504590de4a33f6ecbf8c663139d837a07): //issues.redhat.com/browse/PROJQUAY-4790) ([#1722](https://github.com/quay/quay/issues/1722))
### Cors
- [8f4cae044](https://github.com/quay/quay/commit/8f4cae0449af54699b557025fa43227f5b9012c3): Adding missing method type (PROJQUAY-4800) ([#1660](https://github.com/quay/quay/issues/1660))
### Logs
- [c722d6df8](https://github.com/quay/quay/commit/c722d6df81c94c3605444f0962ec9cbee1affb67): audit logs on manual build triggers and build cancellations (PROJQUAY-4726) ([#1701](https://github.com/quay/quay/issues/1701))
### Nginx
- [006779bdb](https://github.com/quay/quay/commit/006779bdb23e2a10c8e258021e33040e2db387d1): Minor update to fix toggling issue on Safari (PROJQUAY-4527) ([#1673](https://github.com/quay/quay/issues/1673))
### Oci/Index.Py
- [d7371d1e6](https://github.com/quay/quay/commit/d7371d1e6919cbe932e0bd4ae5534252857516cd): support docker schema2 sub-manifest types ([#1661](https://github.com/quay/quay/issues/1661))
### Superusers
- [68ec05790](https://github.com/quay/quay/commit/68ec05790fd7b1b6521221f636a82b2e89386a8b): gives superusers access to team invite api (PROJQUAY-4765) ([#1702](https://github.com/quay/quay/issues/1702))
### UI
- [013f96fd5](https://github.com/quay/quay/commit/013f96fd59dc1ebf0f6cc0ac7d538cf4e4e2379d): Fix redirection to user/org page (PROJQUAY-4667) ([#1659](https://github.com/quay/quay/issues/1659))
### Ui
- [3a3daeb5d](https://github.com/quay/quay/commit/3a3daeb5d7c61502eb591c5a4f76caec5ff86227): Repository settings feature flag (PROJQUAY-4565) ([#1689](https://github.com/quay/quay/issues/1689))
- [95f3064cd](https://github.com/quay/quay/commit/95f3064cd5b66b9c408f07c8297514279de41a24): Remove add_analytics script from Dockerfile (PROJQUAY-4582) ([#1672](https://github.com/quay/quay/issues/1672))

<a name="v3.8.0"></a>
## [v3.8.0] - 2022-11-26
### Api
- [2b3c3cc58](https://github.com/quay/quay/commit/2b3c3cc58482b94e83ad4b5483a5a4de7bdee6b4): feature to limit org creation to superusers (PROJQUAY-1245) ([#1516](https://github.com/quay/quay/issues/1516))
- [aefddd36d](https://github.com/quay/quay/commit/aefddd36dd0540709f391a86485a8afb2a57e85a): add OPTIONS method to /config request (PROJQUAY-4276) ([#1476](https://github.com/quay/quay/issues/1476))
- [d37dd766a](https://github.com/quay/quay/commit/d37dd766accdaa8c2af5c465af2fd6f2948ed990): fix CORS headers, use concat instead of extend (PROJQUAY-4163) ([#1445](https://github.com/quay/quay/issues/1445))
- [871c43eaf](https://github.com/quay/quay/commit/871c43eaf37ea44da13308e06b2e2f9c543fc5dd): handle missing tag on DELETE tag api ([#1444](https://github.com/quay/quay/issues/1444))
- [bf99e7185](https://github.com/quay/quay/commit/bf99e718513b41e67ee2963e220d93e59e4acac5): Update werkzeug to 1.0.0 and add valid CORS methods (PROJQUAY-4163) ([#1443](https://github.com/quay/quay/issues/1443))
### Arch
- [0f0cc408d](https://github.com/quay/quay/commit/0f0cc408d0120abe93541d1554e74312d0592c49): Map aarch64 to arm64 in ARCH variable ([#1606](https://github.com/quay/quay/issues/1606))
### Auth
- [734f7f9da](https://github.com/quay/quay/commit/734f7f9da388a404d9fe45f60ee51d5a19f16b13): Adding wraps to user namespace decorator (PROJQUAY-4694) ([#1608](https://github.com/quay/quay/issues/1608))
- [3ae26f5e9](https://github.com/quay/quay/commit/3ae26f5e983ed3b4e62a4d57526940ca92c33551): Speed up permissions loading (PROJQUAY-4004) ([#1582](https://github.com/quay/quay/issues/1582))
- [6ed0bcded](https://github.com/quay/quay/commit/6ed0bcdedc9a0cb4a84197006602ba39c7f965ec): allow rs384 in jwt (PROJQUAY-4148) ([#1449](https://github.com/quay/quay/issues/1449))
### Billing
- [78896aa0c](https://github.com/quay/quay/commit/78896aa0ceaa244e41988f5991c677a29e4ce263): fix new private repo count (PROJQUAY-4208) ([#1463](https://github.com/quay/quay/issues/1463))
- [177789798](https://github.com/quay/quay/commit/177789798139779d6e46032f595ddc2adfcbaf0f): add new larger stripe plan (PROJQUAY-4208) ([#1462](https://github.com/quay/quay/issues/1462))
### Bug
- [ee5ff7141](https://github.com/quay/quay/commit/ee5ff7141f1096a2d6c79020df23791c8cd64e8a): Increase column size in logentry3 table (PROJQUAY-4305) ([#1510](https://github.com/quay/quay/issues/1510))
- [9209cf759](https://github.com/quay/quay/commit/9209cf7596d21719d4797c0caf8677cbc2347a1f): Fix schema discovery on basic auth (PROJQUAY-4362) ([#1498](https://github.com/quay/quay/issues/1498))
### Build(Deps)
- [9a1de19f9](https://github.com/quay/quay/commit/9a1de19f975800e2a4bbe384d87b8ceab416aa7e): bump angular and [@types](https://github.com/types)/angular ([#1451](https://github.com/quay/quay/issues/1451))
- [0c62c0ee0](https://github.com/quay/quay/commit/0c62c0ee02920408fc8fa57b3580fef48a9d4ccf): bump terser from 4.3.4 to 4.8.1 ([#1452](https://github.com/quay/quay/issues/1452))
- [0f2ebdafc](https://github.com/quay/quay/commit/0f2ebdafc58867af6fac9168ed6348178ac63d45): bump moment from 2.29.2 to 2.29.4 ([#1442](https://github.com/quay/quay/issues/1442))
### Builders
- [b8d3e1740](https://github.com/quay/quay/commit/b8d3e17406c546ca60789ce41c11f12e49dea9cb): Add cacert's to build agent (PROJQUAY-3819) ([#1398](https://github.com/quay/quay/issues/1398))
- [d11d45f20](https://github.com/quay/quay/commit/d11d45f208bc3c78f852bab0cb7686aa6f125c62): Send notifications on build completion (PROJQUAY-3614) ([#1346](https://github.com/quay/quay/issues/1346))
- [1d2e55b63](https://github.com/quay/quay/commit/1d2e55b63d906d949de792fd5b9481a6dd42568b): Set imagePullPolicy to always (PROJQUAY-3507) ([#1330](https://github.com/quay/quay/issues/1330))
- [3a63fd718](https://github.com/quay/quay/commit/3a63fd718788b4a0f733c1a29b8e0992083d0884): Add dnsPolicy option (PROJQUAY-3755) ([#1305](https://github.com/quay/quay/issues/1305))
### Buildman
- [e3b170ea3](https://github.com/quay/quay/commit/e3b170ea3f35920afee9c2c2d32c8dbf40c9bd9d): fix type when getting ec2 ami ([#1328](https://github.com/quay/quay/issues/1328))
### Bump
- [b21400b90](https://github.com/quay/quay/commit/b21400b90d46ff1d6a989c2b3008769420bbd608): Bump to redeploy Quay pods to reflect new endpoint (PROJQUAY-2056) ([#1327](https://github.com/quay/quay/issues/1327))
### CI
- [e566560fe](https://github.com/quay/quay/commit/e566560fee3ab584e9eccb612925d830facbb142): Commenting arm docker build (PROJQUAY-0000) ([#1522](https://github.com/quay/quay/issues/1522))
### Chore
- [f4828fde5](https://github.com/quay/quay/commit/f4828fde5cecac46f898d88037b41a1e6e2bee6b): Add georeplication variable check (PROJQUAY-4363) ([#1499](https://github.com/quay/quay/issues/1499))
- [8e1fba484](https://github.com/quay/quay/commit/8e1fba48420087eadaf57ed6892780e44a767cdf): Fix startup script ([#1402](https://github.com/quay/quay/issues/1402))
- [cf52f5e37](https://github.com/quay/quay/commit/cf52f5e3716009e87d251d71a7057343b81d33e6): Use Python 3.9 ([#1382](https://github.com/quay/quay/issues/1382))
- [5eaf0584d](https://github.com/quay/quay/commit/5eaf0584dbc87d7eeb135de63bbea4c7d40a1fa0): Run mypy as CI job ([#1363](https://github.com/quay/quay/issues/1363))
- [13f8e0c4b](https://github.com/quay/quay/commit/13f8e0c4b3ac6b48503cadb8c191832f499e61c0): Rebuild quay image if requirements.txt is changed ([#1342](https://github.com/quay/quay/issues/1342))
### Chore: V3.6.8 Changelog Bump (Https
- [f69b1309a](https://github.com/quay/quay/commit/f69b1309a01d3e4d73dddc2d829e7e188b6bb04e): //issues.redhat.com/browse/PROJQUAY-3990) ([#1419](https://github.com/quay/quay/issues/1419))
### Chore: V3.6.9 Changelog Bump (Https
- [b44df459a](https://github.com/quay/quay/commit/b44df459aaa511a5e44f8b427e9b6a8feda501ee): //issues.redhat.com/browse/PROJQUAY-4192) ([#1466](https://github.com/quay/quay/issues/1466))
### Chore: V3.7.0 Changelog Bump (Https
- [e85372d00](https://github.com/quay/quay/commit/e85372d00586217dd8ec1f4b808c6d2534dea28e): //issues.redhat.com/browse/PROJQUAY-2411) ([#1337](https://github.com/quay/quay/issues/1337))
### Chore: V3.7.1 Changelog Bump (Https
- [e76db133f](https://github.com/quay/quay/commit/e76db133fcd62b07f6c99c420410ef9eca12dd73): //issues.redhat.com/browse/PROJQUAY-3836) ([#1372](https://github.com/quay/quay/issues/1372))
### Chore: V3.7.10 Changelog Bump (Https
- [9f3c1699b](https://github.com/quay/quay/commit/9f3c1699bef1a489c2817babd618056a792405c2): //issues.redhat.com/browse/PROJQUAY-4627) ([#1593](https://github.com/quay/quay/issues/1593))
### Chore: V3.7.3 Changelog Bump (Https
- [a55c63e71](https://github.com/quay/quay/commit/a55c63e7117438c483c78cd17c60e0491ab498cd): //issues.redhat.com/browse/PROJQUAY-3989) ([#1420](https://github.com/quay/quay/issues/1420))
### Chore: V3.7.4 Changelog Bump (Https
- [a52799830](https://github.com/quay/quay/commit/a52799830235ae67162e35e8cc6ddcca999343a2): //issues.redhat.com/browse/PROJQUAY-4050) ([#1446](https://github.com/quay/quay/issues/1446))
### Chore: V3.7.5 Changelog Bump (Https
- [cc26275d9](https://github.com/quay/quay/commit/cc26275d999ebac469c1cc80211ea3f3fd3c7652): //issues.redhat.com/browse/PROJQUAY-4172) ([#1458](https://github.com/quay/quay/issues/1458))
### Chore: V3.7.6 Changelog Bump (Https
- [e1a14f5c5](https://github.com/quay/quay/commit/e1a14f5c53b18f8db967131572c43b7588ad51aa): //issues.redhat.com/browse/PROJQUAY-4237) ([#1480](https://github.com/quay/quay/issues/1480))
### Chore: V3.7.7 Changelog Bump (Https
- [fcdd0e12b](https://github.com/quay/quay/commit/fcdd0e12bf299bcf362799d1ffe8051ceb90ce71): //issues.redhat.com/browse/PROJQUAY-4286) ([#1508](https://github.com/quay/quay/issues/1508))
### Chore: V3.7.8 Changelog Bump (Https
- [292d33f29](https://github.com/quay/quay/commit/292d33f2922df5e3cdae72d839a537c3d7fa5df6): //issues.redhat.com/browse/PROJQUAY-4385) ([#1517](https://github.com/quay/quay/issues/1517))
### Chore: V3.7.9 Changelog Bump (Https
- [6438a8c64](https://github.com/quay/quay/commit/6438a8c64938d51212904817a296a57f5c3cd536): //issues.redhat.com/browse/PROJQUAY-4478) ([#1570](https://github.com/quay/quay/issues/1570))
### Ci
- [07c8a75fa](https://github.com/quay/quay/commit/07c8a75fa18ab4da5abad2ede24347419656c793): Check arm64 builds in CI (PROJQUAY-4038) ([#1431](https://github.com/quay/quay/issues/1431))
### Cleanup
- [eb2cda160](https://github.com/quay/quay/commit/eb2cda160ed10204f1228e7f7917339710c3642f): Remove old validation code (PROJQUAY-4606) ([#1586](https://github.com/quay/quay/issues/1586))
### Conf/Nginx
- [f45c68ebf](https://github.com/quay/quay/commit/f45c68ebf2635eeadbaeaf11ce5df9e215ae62d1): mark beginning of string in oauth location match ([#1550](https://github.com/quay/quay/issues/1550))
### Dev
- [d3cc640fe](https://github.com/quay/quay/commit/d3cc640fef64d673ae0c8ff9aef84aad13562c45): Update Clair for dev (PROJQUAY-4461) ([#1528](https://github.com/quay/quay/issues/1528))
- [04af141a4](https://github.com/quay/quay/commit/04af141a49fa231157d91f20f04ab498e307228d): Add pre-commit script to run black (PROJQUAY-4039) ([#1432](https://github.com/quay/quay/issues/1432))
### Doc
- [34cd7d091](https://github.com/quay/quay/commit/34cd7d09188cabe90af78ed6ef7b3cb048cfe309): update Instructions for Deploying on OpenShift ([#1537](https://github.com/quay/quay/issues/1537))
### Dockerfile
- [f0f31e0b7](https://github.com/quay/quay/commit/f0f31e0b7a864c5322c6d7981d9f4afa4ad8e8e3): use nodejs ubi8 image to build frontends ([#1355](https://github.com/quay/quay/issues/1355))
### Export Compliance
- [adf709568](https://github.com/quay/quay/commit/adf709568eb84a473b2924b1e5adedf457c86813): Fetching quay user data from federated login username (PROJQUAY-0000) ([#1530](https://github.com/quay/quay/issues/1530))
### Fix
- [12e7c8fcb](https://github.com/quay/quay/commit/12e7c8fcb0e9c2bcb3b839a21b9dbe4e4025c683): support oci image indexes that don't specify a mediaType (PROJQUAY-4254) ([#1469](https://github.com/quay/quay/issues/1469))
- [f2c4375f6](https://github.com/quay/quay/commit/f2c4375f657a39a141ae0ed540659b1c50baeb93): enable non-admins to cache images via pull-thru (PROJQUAY-3806) ([#1366](https://github.com/quay/quay/issues/1366))
### GUI
- [020b3abea](https://github.com/quay/quay/commit/020b3abea2f8be15568f2e4e7f5de125e8c23298): Show how to pull an image using podman pull ([#1332](https://github.com/quay/quay/issues/1332))
### Healthcheck
- [c36945b83](https://github.com/quay/quay/commit/c36945b8361caf65ba294bc56722b5c6296b5035): Use db_kwargs in health check (PROJQUAY-4222) ([#1507](https://github.com/quay/quay/issues/1507))
### Init
- [e1745a9b1](https://github.com/quay/quay/commit/e1745a9b13dcb0648091fa61a96cb076750d6590): fix bash path before appending certs (PROJQUAY-3881) ([#1359](https://github.com/quay/quay/issues/1359))
- [8786ef2ef](https://github.com/quay/quay/commit/8786ef2efd78baee88d2354279fe9499f552873a): ensure a newline is present before appending certs (PROJQUAY-3881) ([#1356](https://github.com/quay/quay/issues/1356))
- [16d9a2ce4](https://github.com/quay/quay/commit/16d9a2ce41f2990911c7e18d8b41a6e1e3b41ae0): ensure a newline is present before appending certs (PROJQUAY-3881) ([#1352](https://github.com/quay/quay/issues/1352))
### Logs
- [33dde3069](https://github.com/quay/quay/commit/33dde30693287cf42cf259152578ef7b81395a2c): create action logs on proxy cache config creation/deletion (PROJQUAY-4718) ([#1636](https://github.com/quay/quay/issues/1636))
### Makefile
- [692e3cee2](https://github.com/quay/quay/commit/692e3cee29132af1035ba66fa32404f0f9e2e857): use non-standard port for postgres test container ([#1485](https://github.com/quay/quay/issues/1485))
- [fd4e7723f](https://github.com/quay/quay/commit/fd4e7723f34f11d085cb7951c6eab084efe39d65): use variable to tell postgres test target which tests to run ([#1475](https://github.com/quay/quay/issues/1475))
### Mirror
- [679380b99](https://github.com/quay/quay/commit/679380b99f67ad852db522360df6eadf3296c38b): Rollback failed tags (PROJQUAY-4322) ([#1496](https://github.com/quay/quay/issues/1496))
- [30298699f](https://github.com/quay/quay/commit/30298699fc45b8d713c5ba70a49495c0037d96b2): Default mirror rollback to false (PROJQUAY-4296) ([#1490](https://github.com/quay/quay/issues/1490))
- [14c8d1398](https://github.com/quay/quay/commit/14c8d13984ff2e1c8be0357592d942740ef51090): Pass command output to a tempfile instead of pipe (PROJQUAY-3145) ([#1417](https://github.com/quay/quay/issues/1417))
### Mirroring
- [26a334f5d](https://github.com/quay/quay/commit/26a334f5d8bc82ebfcae12081818979865b45409): fix mirror claims for multiple processes (PROJQUAY-3982) ([#1433](https://github.com/quay/quay/issues/1433))
### Nginx
- [30bf40506](https://github.com/quay/quay/commit/30bf40506909db74cedb52212897074ad7228589): mark beginning of string in location match ([#1546](https://github.com/quay/quay/issues/1546))
### Oauth
- [5f49ffc2d](https://github.com/quay/quay/commit/5f49ffc2d0658a70d1784b7bac7cb98dfcf77166): fix oauth token generation when using dangerous scopes (PROJQUAY-4042) ([#1457](https://github.com/quay/quay/issues/1457))
- [922a82a3d](https://github.com/quay/quay/commit/922a82a3d945002dd2d259d2d7950614249ef382): Add the code param to the oauthrize.html template (PROJQUAY-3648) ([#1362](https://github.com/quay/quay/issues/1362))
### PROJQUAY-3750
- [ac6a8d2f8](https://github.com/quay/quay/commit/ac6a8d2f8b93bcff032d3b2dfc57e07432a96709): support registries that do not return a digest header ([#1310](https://github.com/quay/quay/issues/1310))
### Proxy Cache
- [342a50eb1](https://github.com/quay/quay/commit/342a50eb1f9c7a12a2afdeff6762939069c82def): respect CREATE_PRIVATE_REPO_ON_PUSH flag (PROJQUAY-3743) ([#1426](https://github.com/quay/quay/issues/1426))
### Pull-Thru
- [d029a4652](https://github.com/quay/quay/commit/d029a4652deb763105af0db9ffa05cbf2b6b2343): bump expiration of all parent manifest lists on pull ([#1336](https://github.com/quay/quay/issues/1336))
### Quay
- [7c566ad4f](https://github.com/quay/quay/commit/7c566ad4f3879e08ed82955a14122cd2a2e1f269): Exporting image.oci package to Quay module (PROJQUAY-0000) ([#1548](https://github.com/quay/quay/issues/1548))
### Quayio
- [b49fd45ee](https://github.com/quay/quay/commit/b49fd45ee646d53c0789d79c60c87a7fb5ae8ec8): Redirect user to billing page when starting free trial (PROJQUAY-4130) ([#1439](https://github.com/quay/quay/issues/1439))
### Quota
- [a0df89500](https://github.com/quay/quay/commit/a0df895005bcd3e53847046f69f6a7add87c88fd): Fix calculating org size (PROJQUAY-3889) ([#1391](https://github.com/quay/quay/issues/1391))
- [f28b35cc3](https://github.com/quay/quay/commit/f28b35cc311dae94671cc6bce4b11abc9a68e917): Fix join on caching repo size (PROJQUAY-3889) ([#1378](https://github.com/quay/quay/issues/1378))
- [9d8ff6b1c](https://github.com/quay/quay/commit/9d8ff6b1c109fdc285298d32ec2a83069bd90556): address possible integrity exception if computing size concurrently (PROJQUAY-3752) ([#1303](https://github.com/quay/quay/issues/1303))
### Quota
- [f90e5e3dc](https://github.com/quay/quay/commit/f90e5e3dcef4bb312e31aaf5a4ce536e81e3e424): Configuring Quota for user panel(PROJQUAY-3767) ([#1334](https://github.com/quay/quay/issues/1334))
- [1e4871eca](https://github.com/quay/quay/commit/1e4871eca27ea1878937a49fb2974401c5963512): Add Cache To Tag Delete (PROJQUAY-3828) ([#1345](https://github.com/quay/quay/issues/1345))
### Quota Management
- [59d586c4c](https://github.com/quay/quay/commit/59d586c4c6294ceceb214d2fa1a8fb7e164081c8): Adding default quota check for image push (PROJQUAY-3789) ([#1316](https://github.com/quay/quay/issues/1316))
### Quota UI
- [a0bd9aca3](https://github.com/quay/quay/commit/a0bd9aca3efe42c30a45b28f6f2b79d7829250d2): Show quota consumption in whole numbers on super user organizations panel (PROJQUAY-3974) ([#1383](https://github.com/quay/quay/issues/1383))
- [587cceb33](https://github.com/quay/quay/commit/587cceb3386d4b01dbe4b84a74cbf3fde60e82b6): Adding Overall storage consumption for Super users panel page (PROJQUAY-3639) ([#1307](https://github.com/quay/quay/issues/1307))
### Registry
- [c04d0a644](https://github.com/quay/quay/commit/c04d0a644d07e9f3195ef3543df951fe75cfdd95): correctly bump tag expiration when tag changes upstream (PROJQUAY-3976) ([#1479](https://github.com/quay/quay/issues/1479))
### Requirements.Txt
- [46cd48dd9](https://github.com/quay/quay/commit/46cd48dd9febb0b894b2192d10ce649ce5da9bee): bump flask-restful from 0.3.7 to 0.3.9 ([#1375](https://github.com/quay/quay/issues/1375))
### Revert "Chore
- [51ebfc22d](https://github.com/quay/quay/commit/51ebfc22d24d520691d1ee52b16a1c5c7d8ff995): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1557](https://github.com/quay/quay/issues/1557))" ([#1643](https://github.com/quay/quay/issues/1643))
### Rhsso
- [0fdf96a2d](https://github.com/quay/quay/commit/0fdf96a2d178c3d499ce7f53b5ff8a50e581cd91): Add checks for e-mail blocked in export screen (PROJQUAY-2056) ([#1333](https://github.com/quay/quay/issues/1333))
### Schema1
- [b2dbdcd79](https://github.com/quay/quay/commit/b2dbdcd79813bbe2b1c205c8f6a6a5616851cba9): Generate kid in the correct format (PROJQUAY-3486) ([#1208](https://github.com/quay/quay/issues/1208))
### Secscan
- [44462faf6](https://github.com/quay/quay/commit/44462faf68bf215c4316f30ca9f5164157263827): Generate key to reduce vulnerabilities (PROJQUAY-4562) ([#1577](https://github.com/quay/quay/issues/1577))
- [5291daf8f](https://github.com/quay/quay/commit/5291daf8fe22218995eb37e4ef6f8b3a481bdd2b): Don't delete manifest security status on error (PROJQUAY-4060) ([#1434](https://github.com/quay/quay/issues/1434))
- [5471d3cbc](https://github.com/quay/quay/commit/5471d3cbcb4d4f923d1b1007677f20118eec8f6f): deprecate support for Clair V2 (PROJQUAY-2837) ([#951](https://github.com/quay/quay/issues/951))
- [776dbd90d](https://github.com/quay/quay/commit/776dbd90d5d898776dff1a9a87d933bdfbc9a7b2): update https proxy scheme ([#1340](https://github.com/quay/quay/issues/1340))
### Sso
- [ca70a501c](https://github.com/quay/quay/commit/ca70a501c6095ef2953fb37c032cdfec624dddd8): Handle edge case for stage sso only users (PROJQUAY-2056) ([#1326](https://github.com/quay/quay/issues/1326))
- [42f09298c](https://github.com/quay/quay/commit/42f09298c453133da73bb4b9b363fb2ffed4b928): Fix debug statement (PROJQUAY-2056) ([#1325](https://github.com/quay/quay/issues/1325))
- [f6e754b56](https://github.com/quay/quay/commit/f6e754b561a0ebf356d34d6d56ca3f9f539eb4f1): Use trusted cert from extra_ca_certs directory (PROJQUAY-2056) ([#1324](https://github.com/quay/quay/issues/1324))
- [0826ac0e4](https://github.com/quay/quay/commit/0826ac0e4e6da68dab99a9746e09c5181b2e516b): Use requests client in screening call (PROJQUAY-2056) ([#1321](https://github.com/quay/quay/issues/1321))
- [4e739d30b](https://github.com/quay/quay/commit/4e739d30bf6be74b5094012ab5aae91865a59ef7): Update mount path for export compliance certificate (PROJQUAY-2056) ([#1320](https://github.com/quay/quay/issues/1320))
- [2c3e26a32](https://github.com/quay/quay/commit/2c3e26a322501aef73d887fc2346ef7e1610fdff): Add test for RHSSO OAuth service (PROJQUAY-2056) ([#1317](https://github.com/quay/quay/issues/1317))
### Storage
- [475646900](https://github.com/quay/quay/commit/47564690071c02a6f7d5cf7b5ac1c9a102ab7523): handle KeyError we sometimes get from aws ([#1543](https://github.com/quay/quay/issues/1543))
- [a101553cb](https://github.com/quay/quay/commit/a101553cb1bae22cdf4b16e37a3a3a2bc8645e48): return S3 url only for ip ranges in the same region (PROJQUAY-4498) ([#1539](https://github.com/quay/quay/issues/1539))
- [e6be9fc43](https://github.com/quay/quay/commit/e6be9fc43a04c2770b82927b939f9347f270b7cb): Add username field to requests on CloudFront (PROJQUAY-3511) ([#1486](https://github.com/quay/quay/issues/1486))
- [56b16b70c](https://github.com/quay/quay/commit/56b16b70cca1ff0f5f51dd2fb47852027d66eef6): optimize large azure chunked upload (PROJQUAY-3753) ([#1387](https://github.com/quay/quay/issues/1387))
### Superusers
- [acb4b5095](https://github.com/quay/quay/commit/acb4b509582a6abe04dc6c5feecad3aff8666e6d): grant superusers additinonal org permissions (PROJQUAY-4687) ([#1615](https://github.com/quay/quay/issues/1615))
### Task
- [eb3081368](https://github.com/quay/quay/commit/eb308136836ccbe64bbaf143ef67330e72a5010e): remove obsolete logrotate.conf file (PROJQUAY-4364) ([#1500](https://github.com/quay/quay/issues/1500))
### UI
- [ba2aa54d3](https://github.com/quay/quay/commit/ba2aa54d3fc081c052d65c899b49f67dd6ca3ada): Superuser user panel settings icon permissions fix (PROJQUAY-3905) ([#1364](https://github.com/quay/quay/issues/1364))
- [c93661e9d](https://github.com/quay/quay/commit/c93661e9d51a645b43760db83b20f8b9c8041d3c): Show settings icon for super user under Superuser Users Panel (PROJQUAY-3905) ([#1358](https://github.com/quay/quay/issues/1358))
### Ui
- [4dd1e1e01](https://github.com/quay/quay/commit/4dd1e1e01bfffd4b0598ffb653db262413d44204): Fix font size in superuser page (PROJQUAY-4407) ([#1555](https://github.com/quay/quay/issues/1555))
- [5f1fdbc59](https://github.com/quay/quay/commit/5f1fdbc59ff491dcef1531d69fb1393df26f8ffc): Support on Old UI to switch to New UI (PROJQUAY-4124) ([#1504](https://github.com/quay/quay/issues/1504))
- [b1d13d162](https://github.com/quay/quay/commit/b1d13d1622f5df33c561a81ad317b647e6b43524): Remove trial from larger plans for quay.io (PROJQUAY-4197) ([#1459](https://github.com/quay/quay/issues/1459))
- [7cbf0ffd7](https://github.com/quay/quay/commit/7cbf0ffd7d3bf3c6de1943af2f638f4eb90b038c): Remove trial from larger plans for quay.io (PROJQUAY-4197) ([#1455](https://github.com/quay/quay/issues/1455))
- [1a016efc8](https://github.com/quay/quay/commit/1a016efc80220c7c62b723ce62a4044d7d8b9a24): Add CSRF and token endpoint and public config endpoint (PROJQUAY-3865) ([#1323](https://github.com/quay/quay/issues/1323))
- [d9dbbd88d](https://github.com/quay/quay/commit/d9dbbd88dbb9a1da95ef46195bcfb5458db6a7b8): basic support for cosign in the UI (PROJQUAY-3965) ([#1380](https://github.com/quay/quay/issues/1380))
### User
- [1e136d6dd](https://github.com/quay/quay/commit/1e136d6dd0fec70cb6e4cbd442ef1768aab1592d): Added function to fetch users public repositories count (PROJQUAY-0000) ([#1540](https://github.com/quay/quay/issues/1540))
### Users
- [80617b93e](https://github.com/quay/quay/commit/80617b93ef6b9b3628352de57fd98a6e14b02637): default to true if LDAP_RESTRICTED_USER_FILTER is not set (PROJQUAY-4776) ([#1646](https://github.com/quay/quay/issues/1646))
- [52c3ab1d5](https://github.com/quay/quay/commit/52c3ab1d5bf5142af20121fe3737fd366dc6682d): fix behavior when using ldap and restricted user whitelist is set (PROJQUAY-4767) ([#1641](https://github.com/quay/quay/issues/1641))
- [4390bbccd](https://github.com/quay/quay/commit/4390bbccd00868bd9f672168b7e5ff8238147128): fix create repo on push on orgs for restricted users (PROJQUAY-4732) ([#1635](https://github.com/quay/quay/issues/1635))
- [5592ae69a](https://github.com/quay/quay/commit/5592ae69a59703c186519e6e9caf303d94ed5871): prevent CREATE_NAMESPACE_ON_PUSH is restricted (PROJQUAY-4702) ([#1624](https://github.com/quay/quay/issues/1624))
- [c4595fbbc](https://github.com/quay/quay/commit/c4595fbbca77cdc935e6e247551d4876335fc7ec): when set, grant superusers repository permissions. ([#1622](https://github.com/quay/quay/issues/1622))
- [f6ee8ac3a](https://github.com/quay/quay/commit/f6ee8ac3aa1bd0186fa9582dbbb9a9eb6abdb920): prevent creating repo on push for restricted users (PROJQUAY-4706) ([#1616](https://github.com/quay/quay/issues/1616))
- [33a322c26](https://github.com/quay/quay/commit/33a322c26ebc49978ebe61dd140c1399bdd928b8): add restricted users' filter (PROJQUAY-1245) ([#1599](https://github.com/quay/quay/issues/1599))
- [14e87bd41](https://github.com/quay/quay/commit/14e87bd41e393032576fd23daf4801ea5f7def22): fix missing references in ldap for superusers ([#1542](https://github.com/quay/quay/issues/1542))
- [070f464b1](https://github.com/quay/quay/commit/070f464b149695b79d837fd781bd72aadde5753e): superuser group in federated identity provider (PROJQUAY-3924) ([#1464](https://github.com/quay/quay/issues/1464))
### V2auth
- [fd9a6b2e6](https://github.com/quay/quay/commit/fd9a6b2e606db6d20bb079f4c3a942e176f83a0c): Check for user before creating org (PROJQUAY-3766) ([#1315](https://github.com/quay/quay/issues/1315))
### [Redhat-3.8] Arch
- [2e6f9b1e7](https://github.com/quay/quay/commit/2e6f9b1e747db123a8237fcda9ab679ba761e5cd): add ppc64le support to quay (PROJQUAY-4595) ([#1558](https://github.com/quay/quay/issues/1558))
### [Redhat-3.8] Chore
- [48f9a952c](https://github.com/quay/quay/commit/48f9a952cedf16e1a031a1fb7f2f188bc0def3d4): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1584](https://github.com/quay/quay/issues/1584))
### [Redhat-3.8] Config
- [4a2d7b40c](https://github.com/quay/quay/commit/4a2d7b40c1f61005b2ea3055a18675c5677ab753): Updating Cosign SBOM Media Types on Quay (PROJQUAY-4591) ([#1565](https://github.com/quay/quay/issues/1565))
### [Redhat-3.8] Repomirror
- [55cb0ba1a](https://github.com/quay/quay/commit/55cb0ba1a3d21f1c5db4e2f05298a494e0411316): Use skopeo list-tags to get repo tags (PROJQUAY-2179) ([#1559](https://github.com/quay/quay/issues/1559))

<a name="v3.7.14"></a>
## [v3.7.14] - 2023-09-06

<a name="v3.7.13"></a>
## [v3.7.13] - 2023-07-13
### Chore
- [2d151a70e](https://github.com/quay/quay/commit/2d151a70e00fe96b6717c236e407123629682f66): v3.7.13 changelog bump (PROJQUAY-5815) ([#2014](https://github.com/quay/quay/issues/2014))

<a name="v3.7.12"></a>
## [v3.7.12] - 2023-06-05
### Chore
- [578e047a0](https://github.com/quay/quay/commit/578e047a05800a12ea7ddbd284ea6d08e11a8ddc): v3.7.12 changelog bump ( PROJQUAY-5599) ([#1937](https://github.com/quay/quay/issues/1937))
- [b57937a52](https://github.com/quay/quay/commit/b57937a524510f340e7bb62bcea36c8791091bc4): Remove appr dependencies (PROJQUAY-4992) ([#1936](https://github.com/quay/quay/issues/1936))
- [bb0544db4](https://github.com/quay/quay/commit/bb0544db4f62b0bd027dc630ee22cba641f344f2): Pin distribution-spec conformance tests ([#1919](https://github.com/quay/quay/issues/1919))
- [96bc0decf](https://github.com/quay/quay/commit/96bc0decf7aaad89f3c5661296b14e6e48b0f0ef): remove deprecated appr code (PROJQUAY-4992) ([#1746](https://github.com/quay/quay/issues/1746))
### Superuser
- [65de5d3b8](https://github.com/quay/quay/commit/65de5d3b85aa4ae46f9bcfe389872a84cfacf693): paginate user's list (PROJQUAY-4297) ([#1881](https://github.com/quay/quay/issues/1881)) ([#1923](https://github.com/quay/quay/issues/1923))
### Tox
- [c3e5912c3](https://github.com/quay/quay/commit/c3e5912c32b83814966b6ce0dd1abf5203e62317): allow /bin/sh (PROJQUAY-5092) ([#1918](https://github.com/quay/quay/issues/1918))
### [Redhat-3.7] Oci
- [7c22f8e34](https://github.com/quay/quay/commit/7c22f8e346a24f947d746d5d5f1b35404f1f9bc1): Create workflow for OCI Conformance (PROJQUAY-2812) ([#1744](https://github.com/quay/quay/issues/1744))
### [Redhat-3.7] Superuser
- [f5f0ea905](https://github.com/quay/quay/commit/f5f0ea905b4185a0db9106f7eddf755f707a1819): lowering page limit (PROJQUAY-5178) ([#1912](https://github.com/quay/quay/issues/1912)) ([#1925](https://github.com/quay/quay/issues/1925))
- [4cbde7e25](https://github.com/quay/quay/commit/4cbde7e25d9120d4b635aaca46fd59c78913ee3b): paginating superuser organization list (PROJQUAY-4297) ([#1895](https://github.com/quay/quay/issues/1895))

<a name="v3.7.11"></a>
## [v3.7.11] - 2022-12-01
### Chore: V3.7.11 Changelog Bump (Https
- [5b1d1f670](https://github.com/quay/quay/commit/5b1d1f6706ef860760264d5dc1c5a84dbb467951): //issues.redhat.com/browse/PROJQUAY-4790) ([#1652](https://github.com/quay/quay/issues/1652))
### Revert "Chore
- [f61ba5117](https://github.com/quay/quay/commit/f61ba51171ef58c8caaffdfbfba4f27efa564c7c): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1557](https://github.com/quay/quay/issues/1557))" ([#1647](https://github.com/quay/quay/issues/1647))

<a name="v3.7.10"></a>
## [v3.7.10] - 2022-10-25
### Auth
- [b619da308](https://github.com/quay/quay/commit/b619da308de62272eae9d85c9c9d357188c19ff0): Speed up permissions loading (PROJQUAY-4004) ([#1581](https://github.com/quay/quay/issues/1581))
### Chore: V3.7.10 Changelog Bump (Https
- [59937c6db](https://github.com/quay/quay/commit/59937c6dbf896cc6b01e5b295f8d17449284c0c1): //issues.redhat.com/browse/PROJQUAY-4627) ([#1592](https://github.com/quay/quay/issues/1592))
### Secscan
- [128f12557](https://github.com/quay/quay/commit/128f1255766fa2fb1a0c72a09fa030871383511d): Generate key to reduce vulnerabilities (PROJQUAY-4562) ([#1576](https://github.com/quay/quay/issues/1576))
### [Redhat-3.7] Chore
- [72e382c82](https://github.com/quay/quay/commit/72e382c827879dd2c794d217eab5738cd48f862a): Add server side assembly of chunked metadata for RADOSGW driver (PROJQUAY-4592) ([#1583](https://github.com/quay/quay/issues/1583))

<a name="v3.7.9"></a>
## [v3.7.9] - 2022-10-17
### Chore: V3.7.9 Changelog Bump (Https
- [f65a235e5](https://github.com/quay/quay/commit/f65a235e541b44566b3e013977ae9e1bc610ff74): //issues.redhat.com/browse/PROJQUAY-4478) ([#1569](https://github.com/quay/quay/issues/1569))
### Storage
- [4d44be98c](https://github.com/quay/quay/commit/4d44be98c62b5511a4e2c4f40bad5dde2baa65e1): handle KeyError we sometimes get from aws ([#1544](https://github.com/quay/quay/issues/1544))

<a name="v3.7.8"></a>
## [v3.7.8] - 2022-09-12
### Chore: V3.7.7 Changelog Bump (Https
- [40b023fd3](https://github.com/quay/quay/commit/40b023fd3ac3e10b075c5a5031850770eb7617a7): //issues.redhat.com/browse/PROJQUAY-4286) ([#1509](https://github.com/quay/quay/issues/1509))
### Chore: V3.7.8 Changelog Bump (Https
- [53f866ccb](https://github.com/quay/quay/commit/53f866ccbc21c04a4a93e524c72a0995e819de25): //issues.redhat.com/browse/PROJQUAY-4385) ([#1518](https://github.com/quay/quay/issues/1518))
### Healthcheck
- [7a10c7b6a](https://github.com/quay/quay/commit/7a10c7b6afce623bcfba4df35d1837ced33a1d0a): Use db_kwargs in health check (PROJQUAY-4222) ([#1511](https://github.com/quay/quay/issues/1511))
### [Redhat-3.7] Bug
- [1f5f04751](https://github.com/quay/quay/commit/1f5f0475176a2c00d5b3d7b1adac281f2565f555): Increase column size in logentry3 table (PROJQUAY-4305) ([#1512](https://github.com/quay/quay/issues/1512))
- [94f1795e6](https://github.com/quay/quay/commit/94f1795e6deaa1120686a4c525b5728d38412f9f): Fix schema discovery on basic auth (PROJQUAY-4362) ([#1505](https://github.com/quay/quay/issues/1505))
### [Redhat-3.7] Ci
- [117a7ebd4](https://github.com/quay/quay/commit/117a7ebd49ae49b266329306fcbcbca8242418eb): Update release workflow to use new release action (PROJQUAY-4444) ([#1527](https://github.com/quay/quay/issues/1527))

<a name="v3.7.7"></a>
## [v3.7.7] - 2022-08-29
### Mirror
- [72a4d353f](https://github.com/quay/quay/commit/72a4d353fb171b1747f864edc09ae6987818ad1d): Rollback failed tags (PROJQUAY-4322) ([#1501](https://github.com/quay/quay/issues/1501))
- [21931a639](https://github.com/quay/quay/commit/21931a639fb05b8a5b195af45b8dfcac808817d1): Default mirror rollback to false (PROJQUAY-4296) ([#1491](https://github.com/quay/quay/issues/1491))
### Registry
- [b7f3434a3](https://github.com/quay/quay/commit/b7f3434a38f15f6e76779a7837055c63dc816dd2): correctly bump tag expiration when tag changes upstream ([#1484](https://github.com/quay/quay/issues/1484))

<a name="v3.7.6"></a>
## [v3.7.6] - 2022-08-15
### Chore: V3.7.6 Changelog Bump (Https
- [01b30c2d6](https://github.com/quay/quay/commit/01b30c2d6fabd5ca5837321c0ac65de20419008a): //issues.redhat.com/browse/PROJQUAY-4237) ([#1480](https://github.com/quay/quay/issues/1480)) ([#1481](https://github.com/quay/quay/issues/1481))
### Fix
- [dc17f537d](https://github.com/quay/quay/commit/dc17f537d434f19f3b4993135b65b7e7cd381d2d): support oci image indexes that don't specify a mediaType (PROJQUAY-4254) ([#1472](https://github.com/quay/quay/issues/1472))
### Proxy Cache
- [f3910e3c5](https://github.com/quay/quay/commit/f3910e3c50bb88394028e9924783d36d855615b1): respect CREATE_PRIVATE_REPO_ON_PUSH flag (PROJQUAY-3743) ([#1470](https://github.com/quay/quay/issues/1470))

<a name="v3.7.5"></a>
## [v3.7.5] - 2022-07-26
### Auth
- [f435b9e6d](https://github.com/quay/quay/commit/f435b9e6d4c7a84e7853aeebdbc06d5eda4a3bee): allow rs384 in jwt (PROJQUAY-4148) ([#1450](https://github.com/quay/quay/issues/1450))
### Chore: V3.7.4 Changelog Bump (Https
- [10edbe6df](https://github.com/quay/quay/commit/10edbe6df195edfb2b6cbb096ceb71501bf26c93): //issues.redhat.com/browse/PROJQUAY-4050) ([#1446](https://github.com/quay/quay/issues/1446)) ([#1447](https://github.com/quay/quay/issues/1447))
### Chore: V3.7.5 Changelog Bump (Https
- [564f3f0cf](https://github.com/quay/quay/commit/564f3f0cf1d9a1c058293e27259c955a8489cd6a): //issues.redhat.com/browse/PROJQUAY-4172) ([#1460](https://github.com/quay/quay/issues/1460))
### Mirroring
- [eb20c9610](https://github.com/quay/quay/commit/eb20c9610339611ddeb93f80d958521a1c761073): fix mirror claims for multiple processes (PROJQUAY-3982) ([#1453](https://github.com/quay/quay/issues/1453))

<a name="v3.7.4"></a>
## [v3.7.4] - 2022-07-07
### Builders
- [92d694aa2](https://github.com/quay/quay/commit/92d694aa216317a16a81bae4fe56c29242ab1cf6): Add cacert's to build agent (PROJQUAY-3819) ([#1398](https://github.com/quay/quay/issues/1398)) ([#1436](https://github.com/quay/quay/issues/1436))
### Mirror
- [c53541544](https://github.com/quay/quay/commit/c53541544d6fd18c4c52f524eb3ed1bad3c776ce): Pass command output to a tempfile instead of pipe (PROJQUAY-3145) ([#1437](https://github.com/quay/quay/issues/1437))

<a name="v3.7.3"></a>
## [v3.7.3] - 2022-06-28
### Chore: V3.7.3 Changelog Bump (Https
- [50f24e2f1](https://github.com/quay/quay/commit/50f24e2f1d423ca5622d3af07c1ef6c6f40a4887): //issues.redhat.com/browse/PROJQUAY-3989) ([#1420](https://github.com/quay/quay/issues/1420)) ([#1421](https://github.com/quay/quay/issues/1421))
### Storage
- [34765df70](https://github.com/quay/quay/commit/34765df70943253ff7d1445364466bbe5e7534d6): optimize large azure chunked upload (PROJQUAY-3753) ([#1408](https://github.com/quay/quay/issues/1408))
### [Redhat-3.7] Ui
- [992bfa1f3](https://github.com/quay/quay/commit/992bfa1f3769fe984c8d16dab680f981fc7c2188): basic support for cosign in the UI (PROJQUAY-3965) ([#1414](https://github.com/quay/quay/issues/1414))

<a name="v3.7.2"></a>
## [v3.7.2] - 2022-06-22
### Builders
- [ec8da07c2](https://github.com/quay/quay/commit/ec8da07c2eee80a78deef94db23e60e734b2195a): Send notifications on build completion (PROJQUAY-3614) ([#1367](https://github.com/quay/quay/issues/1367))
### Chore: V3.7.1 Changelog Bump (Https
- [ece9d54f4](https://github.com/quay/quay/commit/ece9d54f41bd30d6a43d6b1ec33426ed41e02494): //issues.redhat.com/browse/PROJQUAY-3836) ([#1373](https://github.com/quay/quay/issues/1373))
### Chore: V3.7.2 Changelog Bump (Https
- [78814ef22](https://github.com/quay/quay/commit/78814ef22fd5828dc0e105c9fb3c06734557e2b4): //issues.redhat.com/browse/PROJQUAY-3932) ([#1406](https://github.com/quay/quay/issues/1406))
### Fix
- [6090bd05a](https://github.com/quay/quay/commit/6090bd05a7368a7cbf8afbfd4818f78d7fab43bf): enable non-admins to cache images via pull-thru (PROJQUAY-3806) ([#1366](https://github.com/quay/quay/issues/1366)) ([#1379](https://github.com/quay/quay/issues/1379))
### GUI
- [5487b269f](https://github.com/quay/quay/commit/5487b269f2d4c02f2a2e0188db9ff2e464b012f0): Show how to pull an image using podman pull ([#1377](https://github.com/quay/quay/issues/1377))
### Quota
- [af28e832d](https://github.com/quay/quay/commit/af28e832d82cecc88be7482ac045c5145397d115): Fix calculating org size (PROJQUAY-3889) ([#1393](https://github.com/quay/quay/issues/1393))
- [058b9d34c](https://github.com/quay/quay/commit/058b9d34ceaa1014bced26e2a18d6a3af44490e0): Fix join on caching repo size (PROJQUAY-3889) ([#1381](https://github.com/quay/quay/issues/1381))
### Requirements.Txt
- [c0cdee4e6](https://github.com/quay/quay/commit/c0cdee4e6c5583fcad833372dfb06094aaa6ea81): bump flask-restful from 0.3.7 to 0.3.9 ([#1376](https://github.com/quay/quay/issues/1376))
### UI
- [abbbe4add](https://github.com/quay/quay/commit/abbbe4addc42aec757cf2d7d52790c0ab8fab9c3): Superuser user panel settings icon permissions fix (PROJQUAY-3905) ([#1368](https://github.com/quay/quay/issues/1368))
### [Redhat-3.7] Quota UI
- [179a7dbfb](https://github.com/quay/quay/commit/179a7dbfb09834ab39802f75886b2add032a352f): Show quota consumption in whole numbers on super user organizations panel (PROJQUAY-3974) ([#1386](https://github.com/quay/quay/issues/1386))

<a name="v3.7.1"></a>
## [v3.7.1] - 2022-06-06
### Init
- [e37960f25](https://github.com/quay/quay/commit/e37960f258638266c55c7c1d6659da7f818c3d1f): fix bash path before appending certs (PROJQUAY-3881) ([#1360](https://github.com/quay/quay/issues/1360))
- [cba35f91b](https://github.com/quay/quay/commit/cba35f91be47eee17c4715620e239a3934b9ba82): ensure a newline is present before appending certs (PROJQUAY-3881) ([#1357](https://github.com/quay/quay/issues/1357))
- [c12274106](https://github.com/quay/quay/commit/c122741063bdf4fac9d7e1d7deecc9c076ba23b1): ensure a newline is present before appending certs (PROJQUAY-3881) ([#1354](https://github.com/quay/quay/issues/1354))
### Pull-Thru
- [a7ffd5c7e](https://github.com/quay/quay/commit/a7ffd5c7ec4179cc6aba7fbf8ac3690ed43ab0a2): bump expiration of all parent manifest lists on pull (PROJQUAY-3818) ([#1343](https://github.com/quay/quay/issues/1343))
### [Redhat-3.7] Quota
- [abe1528da](https://github.com/quay/quay/commit/abe1528da8fed94fd4ecaa950f0bc567400b58b3): Configuring Quota for user panel(PROJQUAY-3767) ([#1353](https://github.com/quay/quay/issues/1353))
- [0cafea97d](https://github.com/quay/quay/commit/0cafea97d869fb953ffa28df18c60b3fcb2abb3d): Add Cache To Tag Delete (PROJQUAY-3828) ([#1347](https://github.com/quay/quay/issues/1347))
### [Redhat-3.7] UI
- [5de7b6ce4](https://github.com/quay/quay/commit/5de7b6ce4cfe703fc7f259dee837dc6ea22341a7): Show settings icon for super user under Superuser Users Panel (PROJQUAY-3905) ([#1361](https://github.com/quay/quay/issues/1361))

<a name="v3.7.0"></a>
## [v3.7.0] - 2022-05-23
### API
- [2dca65f9c](https://github.com/quay/quay/commit/2dca65f9cef56581457535b70683ec93bcde2876): Removing internal only decorator from exposed Super user endpoints ([#1271](https://github.com/quay/quay/issues/1271))
### Api
- [896a3aab3](https://github.com/quay/quay/commit/896a3aab3a8109cf2e8899aadd865d4d77927719): update the quota api so that it's more consistent with the other apis endpoints (PROJQUAY-2936) ([#1221](https://github.com/quay/quay/issues/1221))
- [02dfc63f4](https://github.com/quay/quay/commit/02dfc63f42eff253571fbe6da8d48adf48660202): fully deprecate image api endpoints (PROJQUAY-3418) ([#1164](https://github.com/quay/quay/issues/1164))
### App.Py
- [b4600553b](https://github.com/quay/quay/commit/b4600553b9327032149a52c5efc58a9da3e99ee7): filter proxy cache login details from debug logs ([#1268](https://github.com/quay/quay/issues/1268))
### Auth
- [6effd4cde](https://github.com/quay/quay/commit/6effd4cdec250bedb9a36b810dfec3519b61ed7b): Add state to the oauthorize redirect (PROJQUAY-3648) ([#1301](https://github.com/quay/quay/issues/1301))
- [edb4e7216](https://github.com/quay/quay/commit/edb4e72166cb1c557dfcad27533226fa75827f9b): Add state to the oauthorize page (PROJQUAY-3648) ([#1292](https://github.com/quay/quay/issues/1292))
- [2219d5aed](https://github.com/quay/quay/commit/2219d5aed22f28546df28fac4a4c7d0cc783f9d6): Add state to the Oauth code response (PROJQUAY-3139) ([#1124](https://github.com/quay/quay/issues/1124))
- [0033f9b85](https://github.com/quay/quay/commit/0033f9b851502bd474d8ddd3faf4e5d78f43f9ca): Fix oauth code flow (PROJQUAY-781) ([#1044](https://github.com/quay/quay/issues/1044))
### Billing
- [8da53e972](https://github.com/quay/quay/commit/8da53e972047cec9a4339189112fe9b9272e3bb8): use BytesIO when rendering invoice (PROJQUAY-3267) ([#1174](https://github.com/quay/quay/issues/1174))
- [259da89cb](https://github.com/quay/quay/commit/259da89cb64c85166f7bcd4b13ef007934e4c032): Remove type hints for FakeStripe (PROJQUAY-2777) ([#974](https://github.com/quay/quay/issues/974))
- [8d0aa9ffe](https://github.com/quay/quay/commit/8d0aa9ffedb7d8148e890badf5c0bd86f4ef6e40): Remove annotations for type hints in billing (PROJQUAY-2777) ([#973](https://github.com/quay/quay/issues/973))
### Blobuploadcleanupworker
- [f35f3f137](https://github.com/quay/quay/commit/f35f3f137cd5d1e4594438e0db5c498651f1a396): Add BLOBUPLOAD_DELETION_DATE_THRESHOLD (PROJQUAY-2915) ([#1022](https://github.com/quay/quay/issues/1022))
- [22282dae0](https://github.com/quay/quay/commit/22282dae093fc8f8bee543b1fa33e7f3c9c6b618): Add cleanup for orphaned blobs (PROJQUAY-2313) ([#967](https://github.com/quay/quay/issues/967))
### Build
- [443b8d50a](https://github.com/quay/quay/commit/443b8d50a9300a850473457deedc45c942116ebd): Update pyrsistent to fix Dockerfile.deploy (PROJQUAY-3125) ([#1079](https://github.com/quay/quay/issues/1079))
- [fba69d939](https://github.com/quay/quay/commit/fba69d939ec336c5fc46a9e5f5cfd9ee3b2ee38e): Add required setup.cfg for downstream build (PROJQUAY-2713) ([#946](https://github.com/quay/quay/issues/946)) ([#993](https://github.com/quay/quay/issues/993))
- [eb668cad6](https://github.com/quay/quay/commit/eb668cad6622cc902bf1b88506dc0a8fc6d9f921): Use a configtool tag in the Dockerfile instead of master (PROJQUAY-2777) ([#972](https://github.com/quay/quay/issues/972))
- [78f8081a0](https://github.com/quay/quay/commit/78f8081a0a53dd07096adc2545c9254112df3921): Use a configtool tag in the Dockerfile instead of master (PROJQUAY-2777) ([#971](https://github.com/quay/quay/issues/971))
- [a347d3167](https://github.com/quay/quay/commit/a347d3167dece3078a119203137bf4230f8c01e5): Update backup base image name (PROJQUAY-2372) ([#965](https://github.com/quay/quay/issues/965))
- [d2f4efd84](https://github.com/quay/quay/commit/d2f4efd8428c6d7da6fd3038eaff6c15d57b05a1): Remove the image archive in post-deploy  (PROJQUAY-2372) ([#963](https://github.com/quay/quay/issues/963))
- [af2eeaa61](https://github.com/quay/quay/commit/af2eeaa61770adf69011369bb2efc86d3878165b): Use docker-archive for post-deploy script  (PROJQUAY-2372) ([#962](https://github.com/quay/quay/issues/962))
- [e8cf6339c](https://github.com/quay/quay/commit/e8cf6339c31e76df608cab074f5acc3ee5f12095): Add docker-save to push images via skopeo on rhel-8 (PROJQUAY-2372) ([#960](https://github.com/quay/quay/issues/960))
- [d8b0e9490](https://github.com/quay/quay/commit/d8b0e949005e6f78dd1368a55c578ac1fecc6091): Add docker-save to push images via skopeo on rhel-8 (PROJQUAY-2372) ([#959](https://github.com/quay/quay/issues/959))
- [759a83fab](https://github.com/quay/quay/commit/759a83fabfd64ec18554120fe74718599727fcd3): use Dockerfile for building quay app-sre (PROJQUAY-2373) ([#926](https://github.com/quay/quay/issues/926))
### Build(Deps)
- [4ee715c9e](https://github.com/quay/quay/commit/4ee715c9e8c27ea37a5229f9b64cf264a36817bd): bump is-my-json-valid from 2.16.0 to 2.20.6 ([#1058](https://github.com/quay/quay/issues/1058))
- [b009590c4](https://github.com/quay/quay/commit/b009590c4f7f83e01adec3d26fb62d0149375710): bump ajv from 6.10.2 to 6.12.6 ([#1112](https://github.com/quay/quay/issues/1112))
- [4176c498f](https://github.com/quay/quay/commit/4176c498f50b20f382953a649dfd67efd25a17ad): bump moment from 2.17.1 to 2.29.2 ([#1236](https://github.com/quay/quay/issues/1236))
- [723fd5991](https://github.com/quay/quay/commit/723fd59918a30a073aadd3ea70f1a01964d7f8df): bump url-parse from 1.5.8 to 1.5.9 ([#1168](https://github.com/quay/quay/issues/1168))
- [4b4f16e1b](https://github.com/quay/quay/commit/4b4f16e1b4bb24bea0a9e0d848baaab481de2e44): bump url-parse from 1.5.6 to 1.5.8 ([#1151](https://github.com/quay/quay/issues/1151))
- [49c56aa1c](https://github.com/quay/quay/commit/49c56aa1c5c7e009df842d5f2825d7d9b357d58c): bump url-parse from 1.5.2 to 1.5.6 ([#1125](https://github.com/quay/quay/issues/1125))
- [c96d1fbc1](https://github.com/quay/quay/commit/c96d1fbc1903aef8e28eae90afa9216e57ccebee): bump protobuf from 3.12.2 to 3.15.0 ([#1110](https://github.com/quay/quay/issues/1110))
- [102705c94](https://github.com/quay/quay/commit/102705c9469a6c5624308a31b78d10cb17a00ddd): bump pillow from 8.3.2 to 9.0.0 ([#1059](https://github.com/quay/quay/issues/1059))
- [e7e093b0a](https://github.com/quay/quay/commit/e7e093b0a6c863930594eb4aad1db48289860bc9): bump qs from 6.3.1 to 6.3.3 ([#1086](https://github.com/quay/quay/issues/1086))
- [889566305](https://github.com/quay/quay/commit/889566305bc613d521c0e1d773f9773db32a5d30): bump y18n from 3.2.1 to 3.2.2 ([#1080](https://github.com/quay/quay/issues/1080))
- [21f3538f4](https://github.com/quay/quay/commit/21f3538f4eb939c39c217726670288b6b745669e): bump python-ldap from 3.2.0 to 3.4.0 ([#1002](https://github.com/quay/quay/issues/1002))
- [ae516d848](https://github.com/quay/quay/commit/ae516d8481a601a58cc86bf323a607991b7b36c2): bump reportlab from 3.5.34 to 3.5.55 ([#978](https://github.com/quay/quay/issues/978))
- [288f31bbf](https://github.com/quay/quay/commit/288f31bbfbced3850836ba155b602ab54d872c7d): bump pip from 20.2.3 to 21.1 ([#977](https://github.com/quay/quay/issues/977))
- [8eab6366c](https://github.com/quay/quay/commit/8eab6366cdcfa273da88ab6fcd0c94681b24fb74): bump babel from 2.8.0 to 2.9.1 ([#944](https://github.com/quay/quay/issues/944))
- [663730203](https://github.com/quay/quay/commit/663730203b6f7d00076051d6e83e99b9b71f04a8): bump url-parse from 1.4.0 to 1.5.2 ([#873](https://github.com/quay/quay/issues/873))
- [299fa6d95](https://github.com/quay/quay/commit/299fa6d958ef79f33d590268368425339467905a): bump pillow from 8.3.1 to 8.3.2 ([#882](https://github.com/quay/quay/issues/882))
- [b64953439](https://github.com/quay/quay/commit/b6495343942ccd32a3227a2dd0d6646d80772d8b): bump path-parse from 1.0.5 to 1.0.7 ([#870](https://github.com/quay/quay/issues/870))
### Builders
- [5cf6d99c3](https://github.com/quay/quay/commit/5cf6d99c3b10e6eb848458ef2c865e95631c66d9): Add dnsPolicy option (PROJQUAY-3755) ([#1306](https://github.com/quay/quay/issues/1306))
- [9557cb9ab](https://github.com/quay/quay/commit/9557cb9abbabc3f16b2d39484bd65267a0119473): Set default kubernetesPodman image (PROJQUAY-3586) ([#1245](https://github.com/quay/quay/issues/1245))
- [d8ae686f9](https://github.com/quay/quay/commit/d8ae686f9b0992ffe73cccf945bd7a359a8a5acc): Persist build pod when DEBUG is true (PROJQUAY-3710) ([#1297](https://github.com/quay/quay/issues/1297))
- [88e86eb11](https://github.com/quay/quay/commit/88e86eb11e5095c83ce7b50716c357034dbc0273): Set backoffLimit to 1 (PROJQUAY-3587) ([#1246](https://github.com/quay/quay/issues/1246))
- [2d053e37f](https://github.com/quay/quay/commit/2d053e37fbddac020e19f4c79d4ce2fc11cc5fec): add a check for expired key (PROJQUAY-3489) ([#1214](https://github.com/quay/quay/issues/1214))
- [4ecbcded0](https://github.com/quay/quay/commit/4ecbcded060699388ffd008f6687c40bad4abc9f): Add DEBUG and JOB_REGISTRATION_TIMEOUT options (PROJQUAY-3395) ([#1177](https://github.com/quay/quay/issues/1177))
- [5d55ad55f](https://github.com/quay/quay/commit/5d55ad55f90db0ef38ceeb999b66a15535f07bd4): Update py-bitbucket to fix bitbucket triggers (PROJQUAY-3362) ([#1170](https://github.com/quay/quay/issues/1170))
- [30ab139ea](https://github.com/quay/quay/commit/30ab139ea9957655a6b9e24a1a26f41b19d09748): Remove ServerSideEncryption param from presigned URL (PROJQUAY-3180) ([#1105](https://github.com/quay/quay/issues/1105))
- [7082f867a](https://github.com/quay/quay/commit/7082f867a652c8d43a9be64283d71866b160ef6c): Update boto to fix signature error (PROJQUAY-2542) ([#1087](https://github.com/quay/quay/issues/1087))
- [dce0b9343](https://github.com/quay/quay/commit/dce0b934337b5f401f0107492e99e72fcb465c99): Remove socket_timeout from the redis client (PROJQUAY-2542) ([#1084](https://github.com/quay/quay/issues/1084))
- [b7d325ed4](https://github.com/quay/quay/commit/b7d325ed42827db9eda2d9f341cb5a6cdfd155a6): Make single_connection_client conifgurable (PROJQUAY-3025) ([#1055](https://github.com/quay/quay/issues/1055))
### Buildman
- [a79f7b6f4](https://github.com/quay/quay/commit/a79f7b6f4063b38a8caeceb38975ac0f37ea1c57): increase allowed grpc body size for log streams ([#1234](https://github.com/quay/quay/issues/1234))
- [ceb9262b7](https://github.com/quay/quay/commit/ceb9262b7e5484fe7cd0e050e24c014c7e78c68c): Add EXECUTOR parameter (PROJQUAY-3278) ([#1134](https://github.com/quay/quay/issues/1134))
- [3ca44073b](https://github.com/quay/quay/commit/3ca44073b17a0c42f98d44811224652a05e306cd): prevent systemd oneshot service from timing (PROJQUAY-3304) ([#1149](https://github.com/quay/quay/issues/1149))
- [32691dd81](https://github.com/quay/quay/commit/32691dd8127fc23910a80edfc84cf70ba25fb806): Set build token expiration to builder's lifetime (PROJQUAY-3281) ([#1142](https://github.com/quay/quay/issues/1142))
- [a0443340c](https://github.com/quay/quay/commit/a0443340cb57d9dba4a3dea9d335cf0e3ad29679): fix multiple build retries phase (PROJQUAY-3281) ([#1139](https://github.com/quay/quay/issues/1139))
- [9b8926264](https://github.com/quay/quay/commit/9b89262640022250d9c3be7b4611bc2bf1758419): configurable build job registration timeout (PROJQUAY-3280) ([#1135](https://github.com/quay/quay/issues/1135))
- [a29e64be1](https://github.com/quay/quay/commit/a29e64be187a057850fea8f34b809e6699809b43): Add kubernetesPodman build option (PROJQUAY-3052) ([#1066](https://github.com/quay/quay/issues/1066))
- [eaaa3adbf](https://github.com/quay/quay/commit/eaaa3adbf05422a2625946e7cc5d7999d4325430): allow use of public builder image (PROJQUAY-3179) ([#1103](https://github.com/quay/quay/issues/1103))
- [b07b44a7e](https://github.com/quay/quay/commit/b07b44a7eb2b70282e0cfb07362d33fc3666c358): fix kubernetes not returning correct running count (PROJQUAY-3169) ([#1099](https://github.com/quay/quay/issues/1099))
### CONTRIBUTING
- [f0edbceb5](https://github.com/quay/quay/commit/f0edbceb5b24c1a5298eeece77e53de9ef643372): document backporting process ([#1043](https://github.com/quay/quay/issues/1043))
### Cache
- [ccf6ada16](https://github.com/quay/quay/commit/ccf6ada16a1feac137a8aa7ea828a99df66586ac): handle uncaught redis exception (PROJQUAY-2614) ([#907](https://github.com/quay/quay/issues/907))
### Chore
- [c2ceda5a2](https://github.com/quay/quay/commit/c2ceda5a26d3106ef6672fa31e8212ba4cb902ab): various small changes to fix exceptions, remove unused code ([#1295](https://github.com/quay/quay/issues/1295))
- [2d56a8dfb](https://github.com/quay/quay/commit/2d56a8dfba0cf305a43aad82af382bc48b06911a): add logging during instance service key generation ([#1276](https://github.com/quay/quay/issues/1276))
- [5c226105e](https://github.com/quay/quay/commit/5c226105e83b5884d4832ae4bcd47771e362859c): Fix cachito issue with pypdf (PROJQUAY-3184) ([#1223](https://github.com/quay/quay/issues/1223))
- [a3ad25c48](https://github.com/quay/quay/commit/a3ad25c48a04bd3319f1b393e0b1f2886a6269b9): Remove unneeded flags fromt he config schema ([#1152](https://github.com/quay/quay/issues/1152))
- [2344adb81](https://github.com/quay/quay/commit/2344adb8194bd026572903f8784003ebd8e81b7c): remove unused tools (PROJQUAY-0) ([#1113](https://github.com/quay/quay/issues/1113))
- [9bdbba6ff](https://github.com/quay/quay/commit/9bdbba6ff946042709aa91bb9d80193120aba785): Remove unused files ([#1067](https://github.com/quay/quay/issues/1067))
- [65100439f](https://github.com/quay/quay/commit/65100439f6dd70b12db2276ec61cff99704bfa4e): download aws ip ranges via github workflow ([#1041](https://github.com/quay/quay/issues/1041))
- [b7037d9c5](https://github.com/quay/quay/commit/b7037d9c50bf7a282c7983577b380cfc401b7825): Bump up config-tool version v0.1.9 ([#992](https://github.com/quay/quay/issues/992))
- [2ffc12b3e](https://github.com/quay/quay/commit/2ffc12b3eb5e36c070df80fcd5ffffa9593fd22a): cleanup remaining artifacts remaining related to aci signing (PROJQUAY-2792) ([#968](https://github.com/quay/quay/issues/968))
- [ae129b45e](https://github.com/quay/quay/commit/ae129b45e9db29f4e787e0190afc6af4c29ec277): Bump up config-tool version v0.1.8 ([#984](https://github.com/quay/quay/issues/984))
- [c8092069a](https://github.com/quay/quay/commit/c8092069a296726fe888f6c3b8f4e15d8f7958e8): Bump up config-tool version ([#983](https://github.com/quay/quay/issues/983))
- [ba08ddd70](https://github.com/quay/quay/commit/ba08ddd707e7ac4b6e29460deef533eb23c6036f): Bump up config-tool version ([#982](https://github.com/quay/quay/issues/982))
- [bbacf2321](https://github.com/quay/quay/commit/bbacf2321facf0fbb7fdc407799623943fa14fea): bump gevent related packages' version (PROJQUAY-2821) ([#979](https://github.com/quay/quay/issues/979))
- [8ef0aff83](https://github.com/quay/quay/commit/8ef0aff83dffac3ae32938dc9105a5926a94c10d): improve check for JIRA ticket (PROJQUAY-2623) ([#919](https://github.com/quay/quay/issues/919))
- [c90b444f8](https://github.com/quay/quay/commit/c90b444f8322a425ebd718809eac25c3c7cae265): Provide timestamps on container startup including registry, mirror and config container ([#921](https://github.com/quay/quay/issues/921))
- [16dcebf10](https://github.com/quay/quay/commit/16dcebf101f807738868711246614a9dd10f5566): build and publish workflow (PROJQUAY-2556)
- [79703a917](https://github.com/quay/quay/commit/79703a91760a7e7fbbadf9ebec6a85fe72a35b78): Move qemu outside of quay repo to its github repo (PROJQUAY-2342) ([#866](https://github.com/quay/quay/issues/866))
### Chore(Dockerfile)
- [0f7fdb7e8](https://github.com/quay/quay/commit/0f7fdb7e847df7ac68154c7627486c5ca048736c): add local-dev-env build stage (PROJQUAY-2501) ([#883](https://github.com/quay/quay/issues/883))
### Chore: V3.6.3 Changelog Bump (Https
- [62e2eac1b](https://github.com/quay/quay/commit/62e2eac1b083dc6a6c0cdc882f8494ef9dfcf999): //issues.redhat.com/browse/PROJQUAY-3028) ([#1118](https://github.com/quay/quay/issues/1118))
### Chore: V3.6.4 Changelog Bump (Https
- [992bc5c3c](https://github.com/quay/quay/commit/992bc5c3ccb1474c0dc1d5a576363dc9d01ff2d7): //issues.redhat.com/browse/PROJQUAY-3335) ([#1162](https://github.com/quay/quay/issues/1162))
### Chore: V3.6.5 Changelog Bump (Https
- [81db4e84b](https://github.com/quay/quay/commit/81db4e84bb415a475956dbb6c76bbd11080b09b7): //issues.redhat.com/browse/PROJQUAY-3354) ([#1211](https://github.com/quay/quay/issues/1211))
### Chore: V3.6.6 Changelog Bump (Https
- [d8a76c0d3](https://github.com/quay/quay/commit/d8a76c0d3c10d4ff08f55bfddde181b9611007b5): //issues.redhat.com/browse/PROJQUAY-3635) ([#1278](https://github.com/quay/quay/issues/1278))
### Chore: V3.7.0 Changelog Bump (Https
- [8a54431dd](https://github.com/quay/quay/commit/8a54431dd5931aad81ef3d9f52780686ff53eabf): //issues.redhat.com/browse/PROJQUAY-2411) ([#1338](https://github.com/quay/quay/issues/1338))
### Ci
- [e2921d7af](https://github.com/quay/quay/commit/e2921d7af8d3d2ed3bc8f44c939bfcc6b340c52b): Enable workflow dispatch for build and publish (PROJQUAY-3310) ([#1155](https://github.com/quay/quay/issues/1155))
- [c7c4c0dc4](https://github.com/quay/quay/commit/c7c4c0dc4ca9681482a100a831950355634c3b61): Update funcparserlib version (PROJQUAY-2520) ([#893](https://github.com/quay/quay/issues/893))
### Clean.Sh
- [6b5e7f506](https://github.com/quay/quay/commit/6b5e7f506fe6cbb124ede711d9480e5f39eb70f1): don't remove webfonts dir since its now versioned ([#1025](https://github.com/quay/quay/issues/1025))
### Cleanup
- [687abaa2d](https://github.com/quay/quay/commit/687abaa2d73eaf99dea5c0ddf078ec6fc656ce30): Removing requirements-nover.txt (PROJQUAY-2985) ([#1038](https://github.com/quay/quay/issues/1038))
### Compliance
- [ad4bb6f18](https://github.com/quay/quay/commit/ad4bb6f185d312f582ad8a174fce498b95c2a5dd): Move export screening to RHSSO class (PROJQUAY-2056) ([#1302](https://github.com/quay/quay/issues/1302))
### Conf
- [a07ba4805](https://github.com/quay/quay/commit/a07ba480559ef71981e536e2243dd190c2bd79dd): fix supervisord chunk worker template ([#1259](https://github.com/quay/quay/issues/1259))
### Config
- [e659e8092](https://github.com/quay/quay/commit/e659e8092a17a1d78aa1fedbd8c8c91c2bf83d21): Update config-tool to v0.1.11 (PROJQUAY-3318) ([#1195](https://github.com/quay/quay/issues/1195))
- [c1cc7c531](https://github.com/quay/quay/commit/c1cc7c531d060723ed92ea60de1119987a202c30): Allow envelope mediatype (PROJQUAY-3386) ([#1196](https://github.com/quay/quay/issues/1196))
- [c02f912f4](https://github.com/quay/quay/commit/c02f912f4364ab1a4299a9e576f99825cadaefbb): Update config-tool version to v0.1.10 (PROJQUAY-3125) ([#1078](https://github.com/quay/quay/issues/1078))
- [c507eeff2](https://github.com/quay/quay/commit/c507eeff2eae61efe1a18a4b0e6addce4d37bc5a): define default oci artifact types (PROJQUAY-2334) ([#877](https://github.com/quay/quay/issues/877))
### Config.Py
- [d14da17a4](https://github.com/quay/quay/commit/d14da17a401caed79e87a3685b554a0007e5de51): Add support for source containers (PROJQUAY-2271) ([#954](https://github.com/quay/quay/issues/954))
### Data
- [a4ed98660](https://github.com/quay/quay/commit/a4ed9866089b43de9dbc3947fc5b340d5e71bc82): increase max len for proxy cache config credentials ([#1241](https://github.com/quay/quay/issues/1241))
### Data/Buildlogs
- [e1ae52ee2](https://github.com/quay/quay/commit/e1ae52ee23deec4ccaf76e2f3ef04f7e79a6fa4c): format file with black ([#1061](https://github.com/quay/quay/issues/1061))
### Database
- [24b3c1533](https://github.com/quay/quay/commit/24b3c15334dd354f16ed79a766dcaba43561cf5a): handle nested transaaction when trying to close before transaction (PROJQUAY-3303) ([#1157](https://github.com/quay/quay/issues/1157))
- [7cdb88b57](https://github.com/quay/quay/commit/7cdb88b5789987c492666de381a666c5afce8ef3): force close existing non-pooled connections before transaction (PROJQUAY-3303) ([#1153](https://github.com/quay/quay/issues/1153))
- [c5608d976](https://github.com/quay/quay/commit/c5608d976511e5645b3c879908d7f839323a83cd): retry connections on stale MySQL connections (PROJQUAY-3303) ([#1148](https://github.com/quay/quay/issues/1148))
### Db
- [eb62f4e99](https://github.com/quay/quay/commit/eb62f4e999768a3a5acc68957e7198435ef432ad): remove url unqoute from migration logic (PROJQUAY-3266) ([#1126](https://github.com/quay/quay/issues/1126))
### Debug
- [9c3274251](https://github.com/quay/quay/commit/9c32742514129207b95838979a708db9e1b3f48a): Log X-Forwaded-For for requests (PROJQUAY-2883) ([#1027](https://github.com/quay/quay/issues/1027))
- [4a02e1bd0](https://github.com/quay/quay/commit/4a02e1bd0955b2cffd1805830274607c9b8c932d): Log X-Forwaded-For for requests (PROJQUAY-2883) ([#1026](https://github.com/quay/quay/issues/1026))
### Defaults
- [a29f3e0ee](https://github.com/quay/quay/commit/a29f3e0eea6d475d6f621da19b083876737d5262): Update defaults in config and schema (PROJQUAY-2425) ([#923](https://github.com/quay/quay/issues/923))
### Deploy
- [6356fbb1b](https://github.com/quay/quay/commit/6356fbb1b9cdddbe1e231d01b196ce7cf926bbb7): Add ignore validation for py3 deployment (PROJQUAY-2542) ([#1121](https://github.com/quay/quay/issues/1121))
- [d43b41c58](https://github.com/quay/quay/commit/d43b41c58a8c53dfc49458e2743fe915725fe269): Add GRPC service for builds (PROJQUAY-3189) ([#1109](https://github.com/quay/quay/issues/1109))
- [293e0619d](https://github.com/quay/quay/commit/293e0619de040994331f4437a0b35dac5d10f323): Add LB service with no proxy-protocol (PROJQUAY-2883) ([#1006](https://github.com/quay/quay/issues/1006))
- [1589351b7](https://github.com/quay/quay/commit/1589351b7433941411ec4e12d1a3fe9cfdcc5c31): Add clair back fill worker deployment manifests ([#991](https://github.com/quay/quay/issues/991))
- [01d413640](https://github.com/quay/quay/commit/01d4136406e237b32c80d35f6123b2c0b53f5b93): Update syslog image tag(PROJQUAY-2374) ([#966](https://github.com/quay/quay/issues/966))
- [7458578d1](https://github.com/quay/quay/commit/7458578d1a5fe669e2d2b4f943360a7acaacac54): Seperate py3 deployment manifests (PROJQUAY-2374) ([#931](https://github.com/quay/quay/issues/931))
- [5a56145ba](https://github.com/quay/quay/commit/5a56145ba5d49702430b030b84df8a66426b77c8): Update app-sre build script (PROJQUAY-2374) ([#934](https://github.com/quay/quay/issues/934))
- [6b01bd124](https://github.com/quay/quay/commit/6b01bd124531e428b2ebd99f9f4f59c5907a024c): Push py3 images to a different quay repo (PROJQUAY-2374) ([#930](https://github.com/quay/quay/issues/930))
- [173dfbfc8](https://github.com/quay/quay/commit/173dfbfc8adf67286e22e1f5daadf984d5fcbf3d): Update quay deployment manifests for py3 canary (PROJQUAY-2373) ([#902](https://github.com/quay/quay/issues/902))
### Deps
- [bb53127d0](https://github.com/quay/quay/commit/bb53127d015c6e9c2fee0643281667c539905f4b): upgrade upstream requirements.txt package versions ([#1072](https://github.com/quay/quay/issues/1072))
### Dockerfile
- [50d2a8278](https://github.com/quay/quay/commit/50d2a82783da906a3a68064fe0b9ab10e956f550): ubi8 requires python38, otherwise installs 3.6 by default (PROJQUAY-3148) ([#1092](https://github.com/quay/quay/issues/1092))
- [5267cfe75](https://github.com/quay/quay/commit/5267cfe75189de7df7e61a4daa9ea4570de81cfe): update upstream image to use ubi8 as base (PROJQUAY-3148) ([#1082](https://github.com/quay/quay/issues/1082))
- [085e33bed](https://github.com/quay/quay/commit/085e33bed74957fc083a03868bb7bfb1b892dc48): set QUAYRUN in non-standard dockerfiles ([#1013](https://github.com/quay/quay/issues/1013))
- [cdc7b61f9](https://github.com/quay/quay/commit/cdc7b61f9e1be90d4dbd621810ea7c30a45bb75a): make sure the production dockerfile doesn't pull from dockerhub ([#929](https://github.com/quay/quay/issues/929))
- [da558b0f6](https://github.com/quay/quay/commit/da558b0f68228fad28a7cf3b6019f76dc5355e6d): replace golang base image in production dockerfile ([#928](https://github.com/quay/quay/issues/928))
- [139c9abc6](https://github.com/quay/quay/commit/139c9abc66c5f60ec9eaf910057afdb28734413b): use separate dockerfile for production deployment ([#927](https://github.com/quay/quay/issues/927))
- [495dd9086](https://github.com/quay/quay/commit/495dd9086ea5ac8bb19b0ac175414df1be85aad3): Update symlink in upstream dockerfile (PROJQUAY-2550) ([#889](https://github.com/quay/quay/issues/889))
### Docs
- [8f64efd68](https://github.com/quay/quay/commit/8f64efd6815a76cd27139da5df16983213c71048): consolidate getting started guides (PROJQUAY-2500) ([#884](https://github.com/quay/quay/issues/884))
### Documentation
- [ae0bd06d1](https://github.com/quay/quay/commit/ae0bd06d1dc1124a6b64460884d369d0af997f4a): Added instructions to setup dev environment (PROJQUAY-2277) ([#844](https://github.com/quay/quay/issues/844)) ([#844](https://github.com/quay/quay/issues/844))
### Editor
- [6f7dea7f8](https://github.com/quay/quay/commit/6f7dea7f84faeaf7b07b8cc0c5f5063dcbb4fe13): Bump config tool to v0.1.12 (PROJQUAY-3593) ([#1267](https://github.com/quay/quay/issues/1267))
### Email
- [d81efe2f3](https://github.com/quay/quay/commit/d81efe2f3ce545a398a2fba0b4fdc4ac7559376b): fix org recovery link in email (PROJQUAY-2589) ([#903](https://github.com/quay/quay/issues/903))
### Endpoints/V2
- [598753471](https://github.com/quay/quay/commit/59875347186757111a6324d29bc2ea64e0f9d499): handle generic proxy related errors ([#1213](https://github.com/quay/quay/issues/1213))
### Feat
- [fe4d66b03](https://github.com/quay/quay/commit/fe4d66b03061078547f517340fba044f459abc5e): pull-thru proxy cache ([#1053](https://github.com/quay/quay/issues/1053))
- [fca67e772](https://github.com/quay/quay/commit/fca67e7729d95e8cafee5029ca08f503c803a51e): mypy type annotations (PROJQUAY-740) ([#455](https://github.com/quay/quay/issues/455))
### Fix
- [d3809b2e3](https://github.com/quay/quay/commit/d3809b2e36a926721119726070d465c875110085): pin setuptools to version 57 ([#885](https://github.com/quay/quay/issues/885))
### Fix
- [c82d78ae8](https://github.com/quay/quay/commit/c82d78ae8501b040c7539a3e539aaab0485d1052): Adding default vault to quota parameter (PROJQUAY-0000) ([#1171](https://github.com/quay/quay/issues/1171))
### Format
- [ef91c57c2](https://github.com/quay/quay/commit/ef91c57c233e9d23372afac34c0d062a38171ffa): Updating black to resolve click dependency issue (PROJQUAY-3487) ([#1209](https://github.com/quay/quay/issues/1209))
### Formatting
- [e4390472a](https://github.com/quay/quay/commit/e4390472a47368a42f2fec8c6cef8c428d0ef980): Update code to obey the linter (PROJQUAY-0) ([#1057](https://github.com/quay/quay/issues/1057))
### Gc
- [563d04aa0](https://github.com/quay/quay/commit/563d04aa00dce607af8671c2a7fa9599b279478c): remove orphaned storage on repository purge (PROJQUAY-2313) ([#961](https://github.com/quay/quay/issues/961))
### Imagemirror
- [0d3ecb132](https://github.com/quay/quay/commit/0d3ecb132e8afe6eb4184948e05a9717759b70c3): Add unsigned registries mirror option (PROJQUAY-3106) ([#1085](https://github.com/quay/quay/issues/1085))
### Invoice
- [5a1fa17a7](https://github.com/quay/quay/commit/5a1fa17a799800f09a9bf447a5c83e3b01bd3ef1): update invoice template to fix layout (PROJQUAY-3267) ([#1182](https://github.com/quay/quay/issues/1182))
### Ipresolver
- [b9557d148](https://github.com/quay/quay/commit/b9557d1486e9a70c0659d8d6d94bae4d053c4eb6): update country mmdb (PROJQUAY-3031) ([#1049](https://github.com/quay/quay/issues/1049))
### Ldap
- [c8a7e6412](https://github.com/quay/quay/commit/c8a7e6412aecd3a732aaf9681398c2fe1aa1b382): add test for user filter (PROJQUAY-2766) ([#980](https://github.com/quay/quay/issues/980))
### Makefile
- [10e88d29a](https://github.com/quay/quay/commit/10e88d29aa518c53da33da800309cdd3310925a4): Add local-dev-build-frontend step (PROJQUAY-2693) ([#933](https://github.com/quay/quay/issues/933))
### Migration
- [08201deae](https://github.com/quay/quay/commit/08201deaec55fc358e3a395b58ab00c9ee408f4c): skip existing mediatype inserts (PROJQUAY-2811) ([#976](https://github.com/quay/quay/issues/976))
- [712b8d749](https://github.com/quay/quay/commit/712b8d749333e9879d15ecf724d335662ddb7af1): configure logging in alembic's env.py (PROJQUAY-2412) ([#875](https://github.com/quay/quay/issues/875))
### Mirror
- [d2e758dad](https://github.com/quay/quay/commit/d2e758dad5a6c01f88e257885f07a4e51f66712a): Get all tags during rollback (PROJQUAY-3146) ([#1244](https://github.com/quay/quay/issues/1244))
- [f3a8b74da](https://github.com/quay/quay/commit/f3a8b74dafb0633b6539d1187b85923a1079ea4e): increased registry user/pass max length (PROJQUAY-2712) ([#945](https://github.com/quay/quay/issues/945))
### Namespacequota
- [61f4bd425](https://github.com/quay/quay/commit/61f4bd4252e5780ef1d1a699bc142bb665586014): return 0 when namespace has no size yet ([#1237](https://github.com/quay/quay/issues/1237))
### Nginix
- [2a38784a6](https://github.com/quay/quay/commit/2a38784a689434bd9484cb35cdc49f12dbcc0341): update rate limit values for quay based on traffic (PROJQUAY-3283) ([#1175](https://github.com/quay/quay/issues/1175))
### Nginx
- [aa7068a2c](https://github.com/quay/quay/commit/aa7068a2cc32169c92fb2838951c8067714a6136): block v1/tag for helium miner curl calls (PROJQUAY-3594) ([#1248](https://github.com/quay/quay/issues/1248))
- [7b44f8c0d](https://github.com/quay/quay/commit/7b44f8c0d0729515a95ab243e852975e78c0b4fc): Update rate limiting for tags API (PROJQUAY-3283) ([#1233](https://github.com/quay/quay/issues/1233))
- [de0d97640](https://github.com/quay/quay/commit/de0d97640f0e471ae56ded9446d36116513e920f): Increase body timeout for buildman (PROJQUAY-3406) ([#1198](https://github.com/quay/quay/issues/1198))
- [ec7b7610a](https://github.com/quay/quay/commit/ec7b7610acff9d585053491eb902032dfc835389): add missing semicolon in template (PROJQUAY-2883) ([#1020](https://github.com/quay/quay/issues/1020))
- [03a362565](https://github.com/quay/quay/commit/03a3625650d4e5aa92aafc5325eefc9712443972): rename base http template file ((PROJQUAY-2883) ([#1007](https://github.com/quay/quay/issues/1007))
- [1ba53f4f0](https://github.com/quay/quay/commit/1ba53f4f09a46586f970735250f8d9570732c736): support client ip through x-forwarded-for header (PROJQUAY-2883) ([#1003](https://github.com/quay/quay/issues/1003))
- [630d6f460](https://github.com/quay/quay/commit/630d6f4605124de2a799f17447bab097fff67398): use bigger http/2 chunks for blobs ([#630](https://github.com/quay/quay/issues/630))
### Notification
- [3739c1fc2](https://github.com/quay/quay/commit/3739c1fc21223df260874aa4793b6c2b10343e7b): fix user ref when creating notification for quota (PROJQUAY-3711) ([#1288](https://github.com/quay/quay/issues/1288))
- [a126ad06d](https://github.com/quay/quay/commit/a126ad06d5a48f54188f32d0aa17ad8172aba8fc): check certs exists for webhooks (PROJQUAY-2424) ([#886](https://github.com/quay/quay/issues/886))
### Oci
- [f50f37a39](https://github.com/quay/quay/commit/f50f37a393fa2273234f8ac0aa9f34a03a77a731): Accept the stricter oci layer type used by default in Helm 3.7 (PROJQUAY-2653) ([#922](https://github.com/quay/quay/issues/922))
### PROJQUAY-3750
- [2e2fefe5e](https://github.com/quay/quay/commit/2e2fefe5e5c734f1e99fa20a47c10bf74ea28768): support registries that do not return a digest header ([#1313](https://github.com/quay/quay/issues/1313))
### Proxy
- [1342a17b6](https://github.com/quay/quay/commit/1342a17b63f3c9f27c09d294923f4499939e7ba7): make upstream related error message more actionable ([#1240](https://github.com/quay/quay/issues/1240))
- [b941a0384](https://github.com/quay/quay/commit/b941a0384c19f94cbb8a5a7ef1e1086533ab1b07): raise UpstreamRegistryError if we can't request upstream ([#1220](https://github.com/quay/quay/issues/1220))
- [f248d885a](https://github.com/quay/quay/commit/f248d885aab2d95c25c14e73774a8e1940855bc7): don't store entire blob in memory when caching ([#1200](https://github.com/quay/quay/issues/1200))
### Proxy Cache
- [a4c8924f1](https://github.com/quay/quay/commit/a4c8924f11d66a34ce3d178d5ed34332cfb3c3a2): Elaborate hint message for anonymous pulls and making a safe request (PROJQUAY - 0000) ([#1222](https://github.com/quay/quay/issues/1222))
### Proxy Cache
- [7524171ac](https://github.com/quay/quay/commit/7524171ac8fa1db2a450b96dd2b4240f1512afc5): Interface and UI for Proxy cache Configuration (PROJQUAY-3029) ([#1204](https://github.com/quay/quay/issues/1204))
### Quay
- [162b79ec5](https://github.com/quay/quay/commit/162b79ec53b1a38ac4dbbb7e00224a308f7ba3c7): Fixing reclassified CVE ratings source (PROJQUAY-2691) ([#937](https://github.com/quay/quay/issues/937))
### Quay UI
- [51c675139](https://github.com/quay/quay/commit/51c675139defa49c17c7847e89889af4d783cf4f): Converting to nearest integer (PROJQUAY-3602) ([#1285](https://github.com/quay/quay/issues/1285))
### Quay.Io
- [5debec58f](https://github.com/quay/quay/commit/5debec58f97ea435ff0826c56202f31bef8c318f): Catching requests from impersonated principals ([#869](https://github.com/quay/quay/issues/869))
### Quay.Io UI
- [20aef6a58](https://github.com/quay/quay/commit/20aef6a589c06d980f24eb866f2328f99b3b2623): Fetching severity from cvss score and removing visibility… ([#887](https://github.com/quay/quay/issues/887))
### Quayio
- [247fec3b0](https://github.com/quay/quay/commit/247fec3b0511eef3f5dc58633051a5dab4bc0f2e): Add export compliance service to Red Hat SSO (PROJQUAY-2056) ([#1239](https://github.com/quay/quay/issues/1239))
- [34cf5b922](https://github.com/quay/quay/commit/34cf5b922692ce1d122e9a9f920950e7782a37cd): allow migration to skip adding manifest columns if exists (PROJQUAY-2579) ([#901](https://github.com/quay/quay/issues/901))
### Quota
- [f4093b0db](https://github.com/quay/quay/commit/f4093b0db58fbe4dc4663a948e61d3af09f24653): fix caching (PROJQUAY-3660) ([#1291](https://github.com/quay/quay/issues/1291))
- [1e65bff9f](https://github.com/quay/quay/commit/1e65bff9fc7b543b03efe3a665a1c74147b83d43): Raising exception when entered quota size is too big (PROJQUAY-3702) ([#1290](https://github.com/quay/quay/issues/1290))
- [5bb2c121b](https://github.com/quay/quay/commit/5bb2c121b1466ccd909ffd746cfe1bc185437f8e): Show a different error message if default quota is set on removing quota (PROJQUAY-3657) ([#1287](https://github.com/quay/quay/issues/1287))
- [eea7389a2](https://github.com/quay/quay/commit/eea7389a244d26b54a38d876ce3dd949445f1390): Show system default on UI when quota configuration for the org is not set (PROJQUAY-3518) ([#1280](https://github.com/quay/quay/issues/1280))
### Quota
- [477ccd82f](https://github.com/quay/quay/commit/477ccd82f5b96c91933a0225075ce8526b513720): address possible integrity exception if computing size concurrently (PROJQUAY-3752) ([#1308](https://github.com/quay/quay/issues/1308))
### Quota API
- [a983884e0](https://github.com/quay/quay/commit/a983884e0fe3436acb9cd7f59fdcfcf0e15fe866): Add super user permissions on Organization endpoints (PROJQUAY-3742) ([#1296](https://github.com/quay/quay/issues/1296))
- [2d63be373](https://github.com/quay/quay/commit/2d63be373f69ea03e47864f4681d7fb36b3499d1): Remove trailing backslash (PROJQUAY-3625) ([#1286](https://github.com/quay/quay/issues/1286))
### Quota Management
- [cd2889439](https://github.com/quay/quay/commit/cd2889439b6e55e269916d1d5e62fe66d15fb430): Quota settings on Organization view needs to be read only (PROJQUAY-3622) ([#1263](https://github.com/quay/quay/issues/1263))
### Quota UI
- [d8a7a6d0d](https://github.com/quay/quay/commit/d8a7a6d0dcc32c5f52471c0c04eb0625b73e865d): Adding Overall storage consumption for Super users panel page (PROJQUAY-3639) ([#1314](https://github.com/quay/quay/issues/1314))
- [a57594cf0](https://github.com/quay/quay/commit/a57594cf017ef043037eb950e8171e086b177720): Fix quota input value (PROJQUAY-3691) ([#1293](https://github.com/quay/quay/issues/1293))
- [03269edcb](https://github.com/quay/quay/commit/03269edcbe4f0f499e225905fc3df29a28f0681a): Show message that System wide default cannot be removed from an organization (PROJQUAY-3658) ([#1282](https://github.com/quay/quay/issues/1282))
- [f10690e7d](https://github.com/quay/quay/commit/f10690e7d3512a7658bae8779aeae382d9064a3f): Display Error when decimal values entered from UI (PROJQUAY-3627) ([#1272](https://github.com/quay/quay/issues/1272))
- [3176d5ba4](https://github.com/quay/quay/commit/3176d5ba41a8c5b0d91e1d1d4b0ea438999d2ea6): Syntax fix to throw error on 0 input (PROJQUAY-3419) ([#1253](https://github.com/quay/quay/issues/1253))
- [923fc72a2](https://github.com/quay/quay/commit/923fc72a2821f22a76c07ab90b5e1de707113cae): Showing percent consumed if quota is configured on an organization (PROJQUAY-0000) ([#1249](https://github.com/quay/quay/issues/1249))
### QuotaManagement
- [15fa20a11](https://github.com/quay/quay/commit/15fa20a115b2e82daaa281d2500bfcc902611b1b): Reporting (PROJQUAY-2936) ([#1048](https://github.com/quay/quay/issues/1048))
### Realtime
- [a058235b5](https://github.com/quay/quay/commit/a058235b520ea4c1ec7cb9b9c64d6f41a05fc7d9): decode byte to string before using split (PROJQUAY-3180) ([#1107](https://github.com/quay/quay/issues/1107))
### Refactor(Dockerfile)
- [5ad6e0ffa](https://github.com/quay/quay/commit/5ad6e0ffa70cd064b8fe47457f8ec805ab7becb9): use pre-built centos 8 stream ([#936](https://github.com/quay/quay/issues/936))
### Registry
- [32322bc1f](https://github.com/quay/quay/commit/32322bc1f6bfc919c4366d6063bffb96be491d5a): update blob mount behaviour when from parameter is missing (PROJQUAY-2570) ([#899](https://github.com/quay/quay/issues/899))
### Registry_proxy_model
- [514bc6f1b](https://github.com/quay/quay/commit/514bc6f1bab18741520f8ddcb77a6421e04752c9): count repository size when caching images (PROJQUAY-3464) ([#1215](https://github.com/quay/quay/issues/1215))
### Requirements
- [5c11e7a6a](https://github.com/quay/quay/commit/5c11e7a6a64927e46d9c1d7eea68e5c5ab5db2ae): bump cryptography package version ([#939](https://github.com/quay/quay/issues/939))
### Requirements-Osbs
- [12705e49c](https://github.com/quay/quay/commit/12705e49c81dd2b932539c1231b47cd80739c689): upgrade cryptography package ([#943](https://github.com/quay/quay/issues/943))
### Requirements-Osbs.Txt
- [f3e016f4f](https://github.com/quay/quay/commit/f3e016f4f984286edb3cc0d8a50a5b80dc92e897): remove ipython and related deps ([#1069](https://github.com/quay/quay/issues/1069))
### Requirements.Txt
- [897e7e391](https://github.com/quay/quay/commit/897e7e3913c0c18436a41b71f582817e8a273187): remove unused dependencies ([#948](https://github.com/quay/quay/issues/948))
### Revert "Quayio
- [8324586e4](https://github.com/quay/quay/commit/8324586e4c577187148a10c93d03ecd2bd34c884): Add export compliance service to Red Hat SSO (PROJQUAY-2056) ([#1239](https://github.com/quay/quay/issues/1239))" ([#1273](https://github.com/quay/quay/issues/1273))
### Revert "Revert "Quayio
- [3140a62e0](https://github.com/quay/quay/commit/3140a62e017ae2f19995ca94b1bd3f2bd1c36778): Add export compliance service to Red Hat SSO (PROJQUAY-2056) ([#1239](https://github.com/quay/quay/issues/1239))" ([#1273](https://github.com/quay/quay/issues/1273))" ([#1289](https://github.com/quay/quay/issues/1289))
### Revert "Schema1
- [58b065725](https://github.com/quay/quay/commit/58b065725527ee84fdae3fdf9a7206a860101c68): Permit signed schema1 manifests during conversion (PROJQUAY-PROJQUAY-3285) ([#1146](https://github.com/quay/quay/issues/1146))" ([#1150](https://github.com/quay/quay/issues/1150))
### Revert "Secscan
- [dd1eab523](https://github.com/quay/quay/commit/dd1eab52384c440f1710dc0f95837048e8e4f72c): add a global lock on security worker runs (PROJQUAY-3501) ([#1226](https://github.com/quay/quay/issues/1226))" ([#1232](https://github.com/quay/quay/issues/1232))
### Schema1
- [b5bd74bf0](https://github.com/quay/quay/commit/b5bd74bf051e5de81fede6b386b3fbd178d7b8a8): Permit signed schema1 manifests during conversion (PROJQUAY-PROJQUAY-3285) ([#1146](https://github.com/quay/quay/issues/1146))
### Secscan
- [3acc55b96](https://github.com/quay/quay/commit/3acc55b96c0c64e9fcdbd6af359579a0714406b1): split the recent manifest chunk of work into multiple batch (PROJQUAY-3501) ([#1300](https://github.com/quay/quay/issues/1300))
- [f3c3916bc](https://github.com/quay/quay/commit/f3c3916bc732642bca747c252d4764814441dd9a): add option to skip recent manifest batch lock (PROJQUAY-3501) ([#1299](https://github.com/quay/quay/issues/1299))
- [9ac30007f](https://github.com/quay/quay/commit/9ac30007f9ded33e1f8123ae887b730e97de7709): cleanup secscan interface (PROJQUAY-3501) ([#1284](https://github.com/quay/quay/issues/1284))
- [72c8d7a3c](https://github.com/quay/quay/commit/72c8d7a3c51dbb409326826ff444d72cf6cca984): fix config reference (PROJQUAY-3501) ([#1283](https://github.com/quay/quay/issues/1283))
- [ed77147b2](https://github.com/quay/quay/commit/ed77147b2166160b9d0d09cda23e90fea2d20e44): split indexing of recent manifest into separate background operation (PROJQUAY-3501) ([#1281](https://github.com/quay/quay/issues/1281))
- [035f58207](https://github.com/quay/quay/commit/035f58207532e4254546ea1691a0a74592047682): fix check for end of table (PROJQUAY-3501) ([#1270](https://github.com/quay/quay/issues/1270))
- [a9e1b71a2](https://github.com/quay/quay/commit/a9e1b71a2c34dd88a2e15f2a881d9b4afcfe83e3): fix missing import (PROJQUAY-3501) ([#1261](https://github.com/quay/quay/issues/1261))
- [922892d1a](https://github.com/quay/quay/commit/922892d1af262d2eb18f9a9dba05cd6efc2d91e2): configure global lock (PROJQUAY-3501) ([#1255](https://github.com/quay/quay/issues/1255))
- [7d0f318ba](https://github.com/quay/quay/commit/7d0f318baa62289137911c5f350a98c844866ce9): update the secscan model interface (PROJQUAY-3501) ([#1254](https://github.com/quay/quay/issues/1254))
- [d719dfadc](https://github.com/quay/quay/commit/d719dfadc5f89eca4563337ef085ba7effbac23c): optimize deduplicating manifests for indexing in securityworker (PROJQUAY-3501) ([#1247](https://github.com/quay/quay/issues/1247))
- [53aaa5493](https://github.com/quay/quay/commit/53aaa5493bf2c0bbc627fd70cb0fd273f75be076): add indexer service request duration metric (PROJQUAY-3501) ([#1243](https://github.com/quay/quay/issues/1243))
- [a52b00263](https://github.com/quay/quay/commit/a52b00263a5d71c85fa0201fe2b5b15ed8f8ee53): fix database manifest allocator for securityworker (PROJQUAY-3501) ([#1235](https://github.com/quay/quay/issues/1235))
- [9d89b6fa4](https://github.com/quay/quay/commit/9d89b6fa47dec4ab0c182d88f56772303adc09a6): add a global lock on security worker runs (PROJQUAY-3501) ([#1226](https://github.com/quay/quay/issues/1226))
- [4295a8f66](https://github.com/quay/quay/commit/4295a8f6604144049b59233371bf508edf3cffc0): scan recent manifests in addition to regular backfill (PROJQUAY-3287) ([#1169](https://github.com/quay/quay/issues/1169))
- [6a8567f83](https://github.com/quay/quay/commit/6a8567f830db1f4835a6e585a8ce3b74f78f94eb): log manifest ID when indexing (PROJQUAY-3287) ([#1166](https://github.com/quay/quay/issues/1166))
- [2b2e795b9](https://github.com/quay/quay/commit/2b2e795b9c65e055c221304c43ef5cdbe91c563e): Log start and end index of block in clair (PROJQUAY-3287) ([#1165](https://github.com/quay/quay/issues/1165))
- [7162be379](https://github.com/quay/quay/commit/7162be3791db1ef122a579e5546857dbb55314f3): make batch_size configurable (PROJQUAY-3287) ([#1156](https://github.com/quay/quay/issues/1156))
- [369ee78a2](https://github.com/quay/quay/commit/369ee78a2cec2024c0ee31f2b92190d3d69c9286): clairv2 - fix datatype bug (PROJQUAY-3279) ([#1138](https://github.com/quay/quay/issues/1138))
- [b32ca3142](https://github.com/quay/quay/commit/b32ca3142a7255d91d70b267fcaee078ed54bc56): ClairV2 datatype compatibility (PROJQUAY-3279) ([#1133](https://github.com/quay/quay/issues/1133))
- [26eb7ff98](https://github.com/quay/quay/commit/26eb7ff9827fda97f775104a3b0d6a04c63ea860): Don't save secscan result if returned state is unknown (PROJQUAY-2939) ([#1047](https://github.com/quay/quay/issues/1047))
- [9f16b3247](https://github.com/quay/quay/commit/9f16b3247e1fdd2a97f773657f722067388a8761): fix secscan api ApiRequestFailure test (PROJQUAY-2563) ([#896](https://github.com/quay/quay/issues/896))
- [694fa2aca](https://github.com/quay/quay/commit/694fa2acafbf50d09b1cccb54dcdd3c4aec3c113): continue iterating after failure (PROJQUAY-2563) ([#892](https://github.com/quay/quay/issues/892))
### Sescan
- [4db599903](https://github.com/quay/quay/commit/4db59990372e59c1de436d3fa7f3715e90887e0c): prioritize scanning new pushes (PROJQUAY-3287) ([#1147](https://github.com/quay/quay/issues/1147))
### Setup
- [fd190ad98](https://github.com/quay/quay/commit/fd190ad98468bbeb911bc2327faec14e84764265): Export Quay modules (PROJQUAY-3181) ([#1108](https://github.com/quay/quay/issues/1108))
### Static
- [a13baef9c](https://github.com/quay/quay/commit/a13baef9cc15c68f41fd24e0f21a05979f5b4fbd): vendor webfonts dir ([#1016](https://github.com/quay/quay/issues/1016))
- [ab499e8f2](https://github.com/quay/quay/commit/ab499e8f2cc72b90d07890bd8b1a5513594ef280): vendor external libraries ([#1014](https://github.com/quay/quay/issues/1014))
### Storage
- [c9c913391](https://github.com/quay/quay/commit/c9c9133914da3e931bab1e21255444a8fbf3e762): allow arbitrary endpoint url for azure storage ([#1071](https://github.com/quay/quay/issues/1071))
- [13a9f8f44](https://github.com/quay/quay/commit/13a9f8f44e59d512c4f01e5cc94a03bd8fca3d10): Add cn-northwest-1 to s3_region northwest (PROJQUAY-3082) ([#1137](https://github.com/quay/quay/issues/1137))
- [ca17eb431](https://github.com/quay/quay/commit/ca17eb43121e4d8ce85bc470e8f90c8feb2551e5): handle cn-north-1 region (PROJQUAY-3082) ([#1129](https://github.com/quay/quay/issues/1129))
- [f6f7b05a0](https://github.com/quay/quay/commit/f6f7b05a060edd216354e632854c6ee0f545a768): allow configuration of storage region for cloud storage (PROJQUAY-3082) ([#1081](https://github.com/quay/quay/issues/1081))
### Superuser
- [dad7dfaf4](https://github.com/quay/quay/commit/dad7dfaf44da08d4c39c99443c488f026bfa82f3): Fix display of build logs (PROJQUAY-3404) ([#1185](https://github.com/quay/quay/issues/1185))
### Teams
- [639833cc1](https://github.com/quay/quay/commit/639833cc15304ec184f51843e18e2337dc29059f): admin team deletion (PROJQUAY-2080) ([#1077](https://github.com/quay/quay/issues/1077))
### Trigger_analyzer
- [861c247fa](https://github.com/quay/quay/commit/861c247faf75e60a8ffde0ee58e0148abbb5efb2): fix confusing print (PROJQUAY-1995) ([#1073](https://github.com/quay/quay/issues/1073))
### UI
- [3d6545b9d](https://github.com/quay/quay/commit/3d6545b9da1c32591ab0945b1d66282ce058a051): Quota UI enhancements (PROJQUAY-0000) ([#1242](https://github.com/quay/quay/issues/1242))
### Ui
- [e67ea047c](https://github.com/quay/quay/commit/e67ea047c41e0feeb191d17a868f39df772da31a): Copy build logs error fix (PROJQUAY-3405) ([#1201](https://github.com/quay/quay/issues/1201))
- [815ef4465](https://github.com/quay/quay/commit/815ef44651d0e4a4e6ad4e23f2e77fb58efbaf73): remove deprecated docker-image-id references from ui (PROJQUAY-3418) ([#1197](https://github.com/quay/quay/issues/1197))
- [033c1aafa](https://github.com/quay/quay/commit/033c1aafa1d1364a41a0861f16fa1769315672d6): display manifest list manifest sizes (PROJQUAY-3196) ([#1115](https://github.com/quay/quay/issues/1115))
- [e91ec644f](https://github.com/quay/quay/commit/e91ec644fa9581f55a583c7d03a68a9f957c9f03): Depricate getImageCommand in security UI (PROJQUAY-3284) ([#1144](https://github.com/quay/quay/issues/1144))
- [374e957bd](https://github.com/quay/quay/commit/374e957bd93d5b6bbb6ddd2080aaa4d67fcdfa74): fix csrf issue when login in with SSO on mobile (PROJQUAY-2340) ([#906](https://github.com/quay/quay/issues/906))
- [bf81bd9ba](https://github.com/quay/quay/commit/bf81bd9bae44f6ff870d207026f44010e1b2d229): change angular routing order for repo paths (PROJQUAY-2325) ([#872](https://github.com/quay/quay/issues/872))
### Util
- [42d1cdb4a](https://github.com/quay/quay/commit/42d1cdb4a16e961a23b4af9126c96798ecabb7fa): update aws-ip-ranges.json ([#1143](https://github.com/quay/quay/issues/1143))
### Util/Ipresolver
- [9ee1c5805](https://github.com/quay/quay/commit/9ee1c580599eb74b83e16fc34f1fea369e2d0d66): manually add aws-ip-ranges.json ([#1065](https://github.com/quay/quay/issues/1065))
### V2auth
- [1f2b0b671](https://github.com/quay/quay/commit/1f2b0b6710ae1f57b6401d51fe4d3de0302c27a0): Check for user before creating org (PROJQUAY-3766) ([#1318](https://github.com/quay/quay/issues/1318))
### [Redhat-3.7] Quota Management
- [88d0549ff](https://github.com/quay/quay/commit/88d0549ffe2da30d206e6f1c15d6efac63c523bf): Adding default quota check for image push (PROJQUAY-3789) ([#1319](https://github.com/quay/quay/issues/1319))

<a name="v3.6.2"></a>
## [v3.6.2] - 2021-12-02
### Api
- [6470248be](https://github.com/quay/quay/commit/6470248be1ca55ab3ea6f2a364bc02547976186d): /v1/user/initialize to create first user (PROJQUAY-1926) ([#771](https://github.com/quay/quay/issues/771))
### Backport
- [0520aa7c4](https://github.com/quay/quay/commit/0520aa7c49032b37e99077932566aea0e3cc75ca): Quayio nvd data UI improvements  ([#957](https://github.com/quay/quay/issues/957))
### Build
- [1ae91bcc8](https://github.com/quay/quay/commit/1ae91bcc8ba95ae38cadf401ce55044da9aaec36): Add required setup.cfg for downstream build (PROJQUAY-2713) ([#946](https://github.com/quay/quay/issues/946)) ([#994](https://github.com/quay/quay/issues/994))
- [4c09559ce](https://github.com/quay/quay/commit/4c09559cee9b68493483c6c7b8486afde64c6702): add full python build dependencies (PROJQUAY-2216) ([#822](https://github.com/quay/quay/issues/822))
- [1d63cfa25](https://github.com/quay/quay/commit/1d63cfa255d32c9eece8041452f13d78daab6e1a): update package-lock.json (PROJQUAY-1749) ([#821](https://github.com/quay/quay/issues/821))
- [9c8e3f1f4](https://github.com/quay/quay/commit/9c8e3f1f486840513a65197dccdb77585f42c815): remove unused node modules (PROJQUAY-1667) ([#805](https://github.com/quay/quay/issues/805))
- [62e3bd9cc](https://github.com/quay/quay/commit/62e3bd9cc7ca743ac472e6ae7f8099ba28a91fd5): update python pillow version (PROJQUAY-1520) ([#809](https://github.com/quay/quay/issues/809))
- [653dc021f](https://github.com/quay/quay/commit/653dc021fea6358f8a56c344ade4e775605df15d): update node url-parse to 1.4.3 (PROJQUAY-1749) ([#797](https://github.com/quay/quay/issues/797))
### Build(Deps)
- [98c008e63](https://github.com/quay/quay/commit/98c008e63fbb59f5c58da4f4c7bb96a74a4ff66e): bump pillow from 8.3.1 to 8.3.2 ([#882](https://github.com/quay/quay/issues/882)) ([#958](https://github.com/quay/quay/issues/958))
- [c5488aa3b](https://github.com/quay/quay/commit/c5488aa3b52cab1c9e1391e50e0e9732f464d780): bump ssri from 6.0.1 to 6.0.2 ([#818](https://github.com/quay/quay/issues/818))
- [3c355223f](https://github.com/quay/quay/commit/3c355223f17833dc5c0a8d95c1db6556b3ef9b44): bump flask-cors from 3.0.8 to 3.0.9 ([#783](https://github.com/quay/quay/issues/783))
### Buildman
- [f5b9492ac](https://github.com/quay/quay/commit/f5b9492ac62df7a9b3ee741fc7ef8aba36028b72): Add proxy variables to builds if they exist (PROJQUAY-2120) ([#834](https://github.com/quay/quay/issues/834))
- [bfb8602d5](https://github.com/quay/quay/commit/bfb8602d5ae1b3eb56fe57a381a6939fb60f98be): fix vm image name in startup script (PROJQUAY-2120) ([#811](https://github.com/quay/quay/issues/811))
### Cache
- [3dde36461](https://github.com/quay/quay/commit/3dde364615ae3f2b839fb38b7e791805e4243c3c): py2 compatibility, kwargs after named args (PROJQUAY-2101) ([#859](https://github.com/quay/quay/issues/859))
- [cd6871c14](https://github.com/quay/quay/commit/cd6871c14f5e017d70d99664ccde89ccac9e4366): add support for redis cluster mode (PROJQUAY-2101) ([#810](https://github.com/quay/quay/issues/810))
### Chore
- [35e8109c3](https://github.com/quay/quay/commit/35e8109c332fed45ace09615c56e27629e415561): v3.6.1 changelog bump (PROJQUAY-2728) ([#955](https://github.com/quay/quay/issues/955))
- [b016844a0](https://github.com/quay/quay/commit/b016844a0ff4b78bc03722b52fcd93efef57e7ce): build and publish workflow (PROJQUAY-2556)
- [47a1fdd38](https://github.com/quay/quay/commit/47a1fdd38ecbaffb460ebb4c6d43da4c14986221): remove ui elements for account recovery mode (PROJQUAY-970) ([#853](https://github.com/quay/quay/issues/853))
- [7d7eb7555](https://github.com/quay/quay/commit/7d7eb75557fdc58a6c40536ccc807522659bd0d9): return zope.interface to requirements-osbs.txt (PROJQUAY-1535) ([#854](https://github.com/quay/quay/issues/854))
- [0999baa29](https://github.com/quay/quay/commit/0999baa29e76ee7c3118af75bb06b7bd681b66de): fix rediscluster cache config key name (PROJQUAY-2101) ([#849](https://github.com/quay/quay/issues/849))
- [a839a78eb](https://github.com/quay/quay/commit/a839a78eb52e612a3f99c573ce1a552c5bb5e7a0): allows Quay to run for account recoveries (PROJQUAY-970) ([#793](https://github.com/quay/quay/issues/793))
- [4880c776e](https://github.com/quay/quay/commit/4880c776e264e3fbf553418eff6656c68e5f60f2): remove node modules from final container (PROJQUAY-1822) ([#788](https://github.com/quay/quay/issues/788))
- [4ad5a458c](https://github.com/quay/quay/commit/4ad5a458c2927be557f876a5e66928a02c67f87d): remove uploading filtering from imagestorage queries (PROJQUAY-1914) ([#764](https://github.com/quay/quay/issues/764))
### Config
- [c4ad61b58](https://github.com/quay/quay/commit/c4ad61b5831b40e95dab4aeda07f32e802b5cb2b): define default oci artifact types (PROJQUAY-2334) ([#877](https://github.com/quay/quay/issues/877)) ([#881](https://github.com/quay/quay/issues/881))
### Db
- [8591caf03](https://github.com/quay/quay/commit/8591caf0372dc0f68eb146a5e28a06eedd3fea87): remove transaction from empty layer upload (PROJQUAY-1946) ([#775](https://github.com/quay/quay/issues/775))
### Defaults
- [26a067638](https://github.com/quay/quay/commit/26a06763882e6a6df35dd36668df9dc5b95b6976): Update defaults in config and schema (PROJQUAY-2425) ([#923](https://github.com/quay/quay/issues/923)) ([#925](https://github.com/quay/quay/issues/925))
### Deploy
- [ce3cb357b](https://github.com/quay/quay/commit/ce3cb357bd2abb7f1f7ddf6bc21f6b0294d9803e): update component label value for recovery (PROJQUAY-970) ([#832](https://github.com/quay/quay/issues/832))
- [d6616e9e1](https://github.com/quay/quay/commit/d6616e9e1f4bcfc28ab80339448787cc19eca8d3): Add recovery endpoint deployment manifests (PROJQUAY-970) ([#831](https://github.com/quay/quay/issues/831))
### Deployment
- [242d4defc](https://github.com/quay/quay/commit/242d4defc7d0a47f932f5338283f088c92cc8dc7): Change canary to blue deployment (PROJQUAY-1896) ([#781](https://github.com/quay/quay/issues/781))
### Doc
- [7a70a98b1](https://github.com/quay/quay/commit/7a70a98b1ea616f79cdd3f691e4d2c55c4be6a7c): Fix broken links in the CHANGELOG (PROJQUAY-2298) ([#858](https://github.com/quay/quay/issues/858))
### Dockerfile
- [61d256fdb](https://github.com/quay/quay/commit/61d256fdb25d11a83ad9ac4ec1a874ead1a7be4e): Update symlink in upstream dockerfile (PROJQUAY-2550) ([#889](https://github.com/quay/quay/issues/889)) ([#981](https://github.com/quay/quay/issues/981))
- [1f7d128c8](https://github.com/quay/quay/commit/1f7d128c8d38db7de7b909a8229102ae982198b1): Fix downstream python site-packages location (PROJQUAY-2258) ([#842](https://github.com/quay/quay/issues/842))
- [6e8090337](https://github.com/quay/quay/commit/6e809033736d5d0d5855457675b91eec794fcdaa): Fix QUAYCONF symlink and config-tool build in refactored Dockerfile (PROJQUAY-2254) ([#837](https://github.com/quay/quay/issues/837))
- [86d150a20](https://github.com/quay/quay/commit/86d150a2044a1eb24140b0940ba6f830b05c842b): refactor dockerfile (PROJQUAY-1997) ([#787](https://github.com/quay/quay/issues/787))
### Email
- [a2ba0a461](https://github.com/quay/quay/commit/a2ba0a4611fdae3fd7cefe368765b1204230df6d): fix org recovery link in email (PROJQUAY-2589) ([#904](https://github.com/quay/quay/issues/904))
### Fips
- [653630579](https://github.com/quay/quay/commit/653630579f63498670215779ab5cf80d61857253): enforce smtp tls (PROJQUAY-1804) ([#782](https://github.com/quay/quay/issues/782)) ([#782](https://github.com/quay/quay/issues/782))
### Local-Dev
- [eea5cfcb2](https://github.com/quay/quay/commit/eea5cfcb2bc7099f40d5758e360d16f49492d841): Increase timeout for gunicorn tasks to come up (PROJQUAY-2114) ([#808](https://github.com/quay/quay/issues/808))
### Migration
- [94ed47164](https://github.com/quay/quay/commit/94ed47164bad3ec3b94fa17546bb6d605ec9f188): Add composite index in manifestblob (PROJQUAY-1922) ([#769](https://github.com/quay/quay/issues/769))
### Mirror
- [95ec9478f](https://github.com/quay/quay/commit/95ec9478fc6b66f8b87ddcb699c6496f1661c15c): Do not store signatures on repo mirroring (PROJQUAY-2167) ([#816](https://github.com/quay/quay/issues/816))
### Modelcache
- [b33f125c5](https://github.com/quay/quay/commit/b33f125c58cadfa0342ad1767517077b1c62a664): Add read and write endpoints to Redis (PROJQUAY-1939) ([#795](https://github.com/quay/quay/issues/795))
- [df4ad9452](https://github.com/quay/quay/commit/df4ad9452757dd01fb651e2836abcb4620df9db7): Make ModelCache TTL configurable (PROJQUAY-1878) ([#765](https://github.com/quay/quay/issues/765))
### Notification
- [5996cbecf](https://github.com/quay/quay/commit/5996cbecf16680262bbf70d7bd9e5c8d2a14f035): check certs exists for webhooks (PROJQUAY-2424) ([#886](https://github.com/quay/quay/issues/886)) ([#900](https://github.com/quay/quay/issues/900))
### Oauth
- [7f23e584d](https://github.com/quay/quay/commit/7f23e584d12f095e4a67e4d7fcd4fbb36693d1cc): add timeout to OAuth token exchange (PROJQUAY-1335) ([#735](https://github.com/quay/quay/issues/735))
### Oci
- [3b13ccd4f](https://github.com/quay/quay/commit/3b13ccd4f190f1fce40d27c15a4146f47dfcc4d1): Accept the stricter oci layer type used by default in Helm 3.7 (PROJQUAY-2653) ([#922](https://github.com/quay/quay/issues/922)) ([#949](https://github.com/quay/quay/issues/949))
- [1994f2d10](https://github.com/quay/quay/commit/1994f2d108a30b6d64a1f491f2f6342604758dc9): add support for zstd compression (PROJQUAY-1417) ([#801](https://github.com/quay/quay/issues/801))
- [64bc11fe4](https://github.com/quay/quay/commit/64bc11fe46acdc20795f9a51ba2c8c6926579f77): allow oci artifact registration (PROJQUAY-1032) ([#803](https://github.com/quay/quay/issues/803))
### Organization
- [6ba0e8812](https://github.com/quay/quay/commit/6ba0e88128b75bc79ca4763d931d2c2be472f8cb): config to allow organization creation on push (PROJQUAY-928) ([#799](https://github.com/quay/quay/issues/799))
### Python
- [2d0adf0c1](https://github.com/quay/quay/commit/2d0adf0c189dc446c79ffcb2cdae493307f0d4b2): bump pillow to 8.3.1 (PROJQUAY-2250) ([#852](https://github.com/quay/quay/issues/852))
### Registry
- [b0adc9667](https://github.com/quay/quay/commit/b0adc9667c906fcf8f7be7b9818768bf4f9311c7): add support for extended repository names (PROJQUAY-1535) ([#814](https://github.com/quay/quay/issues/814))
### Release
- [28b36abb2](https://github.com/quay/quay/commit/28b36abb27954459f41e01cfe8ecda677aeb0ea3): update downstream Dockerfile (PROJQUAY-1861) ([#851](https://github.com/quay/quay/issues/851))
### Repository
- [a1b7e4b51](https://github.com/quay/quay/commit/a1b7e4b51974edfe86f66788621011eef2667e6a): config to allow public repo create (PROJQUAY-1929) ([#772](https://github.com/quay/quay/issues/772))
### Requirements
- [1f9a9aeec](https://github.com/quay/quay/commit/1f9a9aeecd987539bc20017f762590ce20dc7bd5): bump cryptography package version ([#939](https://github.com/quay/quay/issues/939)) ([#940](https://github.com/quay/quay/issues/940))
### Secscan
- [fa0e86184](https://github.com/quay/quay/commit/fa0e8618494138dc78c8496c0d9d6d83b66335ca): clair v4 enrichment (PROJQUAY-2102) ([#840](https://github.com/quay/quay/issues/840))
### Secscan
- [1b0615341](https://github.com/quay/quay/commit/1b0615341348aafc6ba2776ea90e84e4a6d175e4): continue iterating after failure (PROJQUAY-2563) ([#894](https://github.com/quay/quay/issues/894))
- [79e977857](https://github.com/quay/quay/commit/79e9778576e715da04a5eafc8dbde2e78955a095): handle proxy model fallback to noop v2 (PROJQUAY-2289) ([#847](https://github.com/quay/quay/issues/847))
- [65ec47ab4](https://github.com/quay/quay/commit/65ec47ab4b67fcd84fb9a7aa0b4f9f31c5b4d902): handle remote layer url when sending request to Clair (PROJQUAY-2269) ([#841](https://github.com/quay/quay/issues/841))
### Static
- [3488e7855](https://github.com/quay/quay/commit/3488e7855a391ec4b446982810c8eed9f28935c3): vendor webfonts dir ([#1017](https://github.com/quay/quay/issues/1017))
- [d93d85fa6](https://github.com/quay/quay/commit/d93d85fa6647b7ed57c654e33c5c20bb48a11e39): vendor external libraries ([#1015](https://github.com/quay/quay/issues/1015))
### Templates
- [1c157e2a5](https://github.com/quay/quay/commit/1c157e2a5b3ad4d091bc9480761b850d8856a15a): escape templated script value (PROJQUAY-970) ([#828](https://github.com/quay/quay/issues/828))
### Ui
- [a180c52aa](https://github.com/quay/quay/commit/a180c52aaab7f7cd7ecc72c5a41b85c75970300e): force uses to sign-in page to fix SSO CSRF cookie issue (PROJQUAY-2340) ([#865](https://github.com/quay/quay/issues/865))
- [97fc1b5cc](https://github.com/quay/quay/commit/97fc1b5cc774dbc6d085490548dc4695b440d55e): Require user to enter repository when deleting (PROJQUAY-763) ([#432](https://github.com/quay/quay/issues/432))
- [de12ed748](https://github.com/quay/quay/commit/de12ed7482859e3d6d4ce89d5ece2e701996d6ee): Add repo state column when mirroring enabled (PROJQUAY-591) ([#419](https://github.com/quay/quay/issues/419))
### Util
- [cfd4e8c46](https://github.com/quay/quay/commit/cfd4e8c46b7f174c3bc028a843293e58a5d37eab): fix matching multiples in jsontemplate.py (PROJQUAY-0000) ([#800](https://github.com/quay/quay/issues/800))
### Utility
- [697773018](https://github.com/quay/quay/commit/6977730185710cec71ef39edc55b5d774bc278b4): Fixes backfillreplication script to use manifest blobs (PROJQUAY-2218) ([#826](https://github.com/quay/quay/issues/826))

<a name="v3.6.0-alpha.9"></a>
## [v3.6.0-alpha.9] - 2021-04-21
### Cache
- [1180ea99f](https://github.com/quay/quay/commit/1180ea99fae3787eccfa53801af6199d3af3bcac): remove GlobalLock from redis model cache (PROJQUAY-1902) ([#755](https://github.com/quay/quay/issues/755))
- [780685c49](https://github.com/quay/quay/commit/780685c490097ce7cf9515e0642505a45817df6a): add Redis model cache implementation (PROJQUAY-788) ([#444](https://github.com/quay/quay/issues/444))
### Chore
- [8921114d4](https://github.com/quay/quay/commit/8921114d41faa184a787a93802394f5ab783d488): v3.6.0-alpha.9 changelog bump (PROJQUAY-1486) ([#763](https://github.com/quay/quay/issues/763))
- [0ffe9ceec](https://github.com/quay/quay/commit/0ffe9ceecac456ab2b722459aa5aebe70c902fe9): correct chnglog params (PROJQUAY-1486) ([#762](https://github.com/quay/quay/issues/762))
- [addaeac04](https://github.com/quay/quay/commit/addaeac04aaab3d887258f53fdbb2fc85240bd62): fix release image tag to retain leading 'v' (PROJQUAY-1486) ([#739](https://github.com/quay/quay/issues/739))
- [ce7aa9780](https://github.com/quay/quay/commit/ce7aa97802aac4118894cc5e97a81e431fe79f35): bump version to 3.6.0 (PROJQUAY-1861) ([#738](https://github.com/quay/quay/issues/738))
### Ci
- [e6011cff5](https://github.com/quay/quay/commit/e6011cff5ba539a51a25ec2f0298068f63819c6e): include optional merge commit number in commit check job (PROJQUAY-1486) ([#742](https://github.com/quay/quay/issues/742))
### Deployment
- [080010e8c](https://github.com/quay/quay/commit/080010e8cd7f2646c01fe29f17fae502c3114b31): Add image tag param to the deploy file (PROJQUAY-1896) ([#759](https://github.com/quay/quay/issues/759))
- [03c610d51](https://github.com/quay/quay/commit/03c610d51011061dd33499b5c38aacfcadf0f0c6): Add canary deployment to quay-app (PROJQUAY-1896) ([#754](https://github.com/quay/quay/issues/754))
### Gc
- [efa0692e5](https://github.com/quay/quay/commit/efa0692e5ac3c47719dc8940d65feaa5f26a568b): increment quay_gc_repos_purged for NamespaceGCWorker (PROJQUAY-1802) ([#749](https://github.com/quay/quay/issues/749))
- [f774e4c6b](https://github.com/quay/quay/commit/f774e4c6b6c674c822057a1d3dd49a3d5c36e6ca): add metrics for deleted resources ([#711](https://github.com/quay/quay/issues/711))
### Lock
- [c12654bf4](https://github.com/quay/quay/commit/c12654bf46da701cd30dd9995091444bc046cf69): allows global lock to be used from main app (PROJQUAY-788) ([#745](https://github.com/quay/quay/issues/745))
- [778afaf36](https://github.com/quay/quay/commit/778afaf36be17d54958d5fa5bd8f365bea3ee965): reuse redis client when creating locks (PROJQUAY-1872) ([#741](https://github.com/quay/quay/issues/741))
### Queueworker
- [90f9ef95a](https://github.com/quay/quay/commit/90f9ef95af98c7177566abf41213b22839e7206b): prevent stop event on WorkerSleepException (PROJQUAY-1857) ([#737](https://github.com/quay/quay/issues/737))

<a name="v3.6.0-alpha.8"></a>
## [v3.6.0-alpha.8] - 2021-04-09
### Chore
- [ecc125ff9](https://github.com/quay/quay/commit/ecc125ff93c5a8328290195ab7dc2156a8ce32df): v3.6.0-alpha.8 changelog bump (PROJQUAY-1486) ([#732](https://github.com/quay/quay/issues/732))
- [166d17ab4](https://github.com/quay/quay/commit/166d17ab4fb9ab65ffb0f59c35246e406ffbdf52): correct cut-release.yml (PROJQUAY-1486) ([#731](https://github.com/quay/quay/issues/731))

<a name="v3.6.0-alpha.7"></a>
## [v3.6.0-alpha.7] - 2021-04-09
### Chore
- [b54c89997](https://github.com/quay/quay/commit/b54c89997f64b66431accacc348e8fcefb02a42c): v3.6.0-alpha.7 changelog bump (PROJQUAY-1486) ([#730](https://github.com/quay/quay/issues/730))
- [bfc9d75ca](https://github.com/quay/quay/commit/bfc9d75cab49df0bfd901a355a9bcb53bfeb5407): fix cut-release.yml (PROJQUAY-1468) ([#729](https://github.com/quay/quay/issues/729))

<a name="v3.6.0-alpha.6"></a>
## [v3.6.0-alpha.6] - 2021-04-09
### Chore
- [6c7dcb842](https://github.com/quay/quay/commit/6c7dcb8425debd7f9fcfed466a93ec40ad62fb1d): correct git-chglog config (PROJQUAY-1468) ([#728](https://github.com/quay/quay/issues/728))
- [438911205](https://github.com/quay/quay/commit/438911205aed1f543a97f0226319449eac3b927c): v3.6.0-alpha.6 changelog bump (PROJQUAY-1486) ([#727](https://github.com/quay/quay/issues/727))
- [043dbffc5](https://github.com/quay/quay/commit/043dbffc59ce92fb125e678db579e7db45590efd): fix changelog template (PROJQUAY-1486) ([#726](https://github.com/quay/quay/issues/726))
- [033472855](https://github.com/quay/quay/commit/033472855fea2226925932486f4a98d8b960a7f7): parse new CHANGELOG.md format (PROJQUAY-1486) ([#725](https://github.com/quay/quay/issues/725))

<a name="v3.6.0-alpha.5"></a>
## [v3.6.0-alpha.5] - 2021-04-08
### Release
- [fba629b2d](https://github.com/quay/quay/commit/fba629b2dbd2679071ecdfe13d6463a9b96a2fec): fixing Release action (PROJQUAY-1486) ([#723](https://github.com/quay/quay/issues/723))

<a name="v3.6.0-alpha.4"></a>
## [v3.6.0-alpha.4] - 2021-04-08
### Release
- [9dd55deed](https://github.com/quay/quay/commit/9dd55deed36c82b9499b3d230802e37e35b2cbc7): fixing Release action (PROJQUAY-1486)

[Unreleased]: https://github.com/quay/quay/compare/v3.18.5...HEAD
[v3.18.5]: https://github.com/quay/quay/compare/v3.18.4...v3.18.5
[v3.18.4]: https://github.com/quay/quay/compare/v3.18.3...v3.18.4
[v3.18.3]: https://github.com/quay/quay/compare/v3.18.2...v3.18.3
[v3.18.2]: https://github.com/quay/quay/compare/v3.18.1...v3.18.2
[v3.18.1]: https://github.com/quay/quay/compare/v3.18.0...v3.18.1
[v3.18.0]: https://github.com/quay/quay/compare/v3.17.8...v3.18.0
[v3.17.8]: https://github.com/quay/quay/compare/v3.17.7...v3.17.8
[v3.17.7]: https://github.com/quay/quay/compare/v3.17.6...v3.17.7
[v3.17.6]: https://github.com/quay/quay/compare/v3.17.5...v3.17.6
[v3.17.5]: https://github.com/quay/quay/compare/v3.17.4...v3.17.5
[v3.17.4]: https://github.com/quay/quay/compare/v3.17.3...v3.17.4
[v3.17.3]: https://github.com/quay/quay/compare/v3.17.2...v3.17.3
[v3.17.2]: https://github.com/quay/quay/compare/v3.17.1...v3.17.2
[v3.17.1]: https://github.com/quay/quay/compare/v3.17.0...v3.17.1
[v3.17.0]: https://github.com/quay/quay/compare/v3.16.8...v3.17.0
[v3.16.8]: https://github.com/quay/quay/compare/v3.16.7...v3.16.8
[v3.16.7]: https://github.com/quay/quay/compare/v3.16.6...v3.16.7
[v3.16.6]: https://github.com/quay/quay/compare/v3.16.5...v3.16.6
[v3.16.5]: https://github.com/quay/quay/compare/v3.16.4...v3.16.5
[v3.16.4]: https://github.com/quay/quay/compare/v3.16.3...v3.16.4
[v3.16.3]: https://github.com/quay/quay/compare/v3.16.2...v3.16.3
[v3.16.2]: https://github.com/quay/quay/compare/v3.16.1...v3.16.2
[v3.16.1]: https://github.com/quay/quay/compare/v3.16.0...v3.16.1
[v3.16.0]: https://github.com/quay/quay/compare/v3.15.9...v3.16.0
[v3.15.9]: https://github.com/quay/quay/compare/v3.15.8...v3.15.9
[v3.15.8]: https://github.com/quay/quay/compare/v3.15.7...v3.15.8
[v3.15.7]: https://github.com/quay/quay/compare/v3.15.6...v3.15.7
[v3.15.6]: https://github.com/quay/quay/compare/v3.15.5...v3.15.6
[v3.15.5]: https://github.com/quay/quay/compare/v3.15.4...v3.15.5
[v3.15.4]: https://github.com/quay/quay/compare/v3.15.3...v3.15.4
[v3.15.3]: https://github.com/quay/quay/compare/v3.15.2...v3.15.3
[v3.15.2]: https://github.com/quay/quay/compare/v3.15.1...v3.15.2
[v3.15.1]: https://github.com/quay/quay/compare/v3.15.0...v3.15.1
[v3.15.0]: https://github.com/quay/quay/compare/v3.14.11...v3.15.0
[v3.14.11]: https://github.com/quay/quay/compare/v3.14.10...v3.14.11
[v3.14.10]: https://github.com/quay/quay/compare/v3.14.9...v3.14.10
[v3.14.9]: https://github.com/quay/quay/compare/v3.14.8...v3.14.9
[v3.14.8]: https://github.com/quay/quay/compare/v3.14.7...v3.14.8
[v3.14.7]: https://github.com/quay/quay/compare/v3.14.6...v3.14.7
[v3.14.6]: https://github.com/quay/quay/compare/v3.14.5...v3.14.6
[v3.14.5]: https://github.com/quay/quay/compare/v3.14.4...v3.14.5
[v3.14.4]: https://github.com/quay/quay/compare/v3.14.3...v3.14.4
[v3.14.3]: https://github.com/quay/quay/compare/v3.14.2...v3.14.3
[v3.14.2]: https://github.com/quay/quay/compare/v3.14.1...v3.14.2
[v3.14.1]: https://github.com/quay/quay/compare/v3.14.0...v3.14.1
[v3.14.0]: https://github.com/quay/quay/compare/v3.13.11...v3.14.0
[v3.13.11]: https://github.com/quay/quay/compare/v3.13.10...v3.13.11
[v3.13.10]: https://github.com/quay/quay/compare/v3.13.9...v3.13.10
[v3.13.9]: https://github.com/quay/quay/compare/v3.13.8...v3.13.9
[v3.13.8]: https://github.com/quay/quay/compare/v3.13.7...v3.13.8
[v3.13.7]: https://github.com/quay/quay/compare/v3.13.6...v3.13.7
[v3.13.6]: https://github.com/quay/quay/compare/v3.13.5...v3.13.6
[v3.13.5]: https://github.com/quay/quay/compare/v3.13.4...v3.13.5
[v3.13.4]: https://github.com/quay/quay/compare/v3.13.3...v3.13.4
[v3.13.3]: https://github.com/quay/quay/compare/v3.13.2...v3.13.3
[v3.13.2]: https://github.com/quay/quay/compare/v3.13.1...v3.13.2
[v3.13.1]: https://github.com/quay/quay/compare/v3.13.0...v3.13.1
[v3.13.0]: https://github.com/quay/quay/compare/v3.12.24...v3.13.0
[v3.12.24]: https://github.com/quay/quay/compare/v3.12.23...v3.12.24
[v3.12.23]: https://github.com/quay/quay/compare/v3.12.22...v3.12.23
[v3.12.22]: https://github.com/quay/quay/compare/v3.12.21...v3.12.22
[v3.12.21]: https://github.com/quay/quay/compare/v3.12.20...v3.12.21
[v3.12.20]: https://github.com/quay/quay/compare/v3.12.19...v3.12.20
[v3.12.19]: https://github.com/quay/quay/compare/v3.12.18...v3.12.19
[v3.12.18]: https://github.com/quay/quay/compare/v3.12.17...v3.12.18
[v3.12.17]: https://github.com/quay/quay/compare/v3.12.16...v3.12.17
[v3.12.16]: https://github.com/quay/quay/compare/v3.12.15...v3.12.16
[v3.12.15]: https://github.com/quay/quay/compare/v3.12.14...v3.12.15
[v3.12.14]: https://github.com/quay/quay/compare/v3.12.13...v3.12.14
[v3.12.13]: https://github.com/quay/quay/compare/v3.12.12...v3.12.13
[v3.12.12]: https://github.com/quay/quay/compare/v3.12.11...v3.12.12
[v3.12.11]: https://github.com/quay/quay/compare/v3.12.10...v3.12.11
[v3.12.10]: https://github.com/quay/quay/compare/v3.12.9...v3.12.10
[v3.12.9]: https://github.com/quay/quay/compare/v3.12.8...v3.12.9
[v3.12.8]: https://github.com/quay/quay/compare/v3.12.7...v3.12.8
[v3.12.7]: https://github.com/quay/quay/compare/v3.12.6...v3.12.7
[v3.12.6]: https://github.com/quay/quay/compare/v3.12.5...v3.12.6
[v3.12.5]: https://github.com/quay/quay/compare/v3.12.4...v3.12.5
[v3.12.4]: https://github.com/quay/quay/compare/v3.12.3...v3.12.4
[v3.12.3]: https://github.com/quay/quay/compare/v3.12.2...v3.12.3
[v3.12.2]: https://github.com/quay/quay/compare/v3.12.1...v3.12.2
[v3.12.1]: https://github.com/quay/quay/compare/v3.12.0...v3.12.1
[v3.12.0]: https://github.com/quay/quay/compare/v3.11.13...v3.12.0
[v3.11.13]: https://github.com/quay/quay/compare/v3.11.12...v3.11.13
[v3.11.12]: https://github.com/quay/quay/compare/v3.11.11...v3.11.12
[v3.11.11]: https://github.com/quay/quay/compare/v3.11.10...v3.11.11
[v3.11.10]: https://github.com/quay/quay/compare/v3.11.9...v3.11.10
[v3.11.9]: https://github.com/quay/quay/compare/v3.11.8...v3.11.9
[v3.11.8]: https://github.com/quay/quay/compare/v3.11.7...v3.11.8
[v3.11.7]: https://github.com/quay/quay/compare/v3.11.6...v3.11.7
[v3.11.6]: https://github.com/quay/quay/compare/v3.11.5...v3.11.6
[v3.11.5]: https://github.com/quay/quay/compare/v3.11.4...v3.11.5
[v3.11.4]: https://github.com/quay/quay/compare/v3.11.3...v3.11.4
[v3.11.3]: https://github.com/quay/quay/compare/v3.11.2...v3.11.3
[v3.11.2]: https://github.com/quay/quay/compare/v3.11.1...v3.11.2
[v3.11.1]: https://github.com/quay/quay/compare/v3.11.0...v3.11.1
[v3.11.0]: https://github.com/quay/quay/compare/v3.10.28...v3.11.0
[v3.10.28]: https://github.com/quay/quay/compare/v3.10.27...v3.10.28
[v3.10.27]: https://github.com/quay/quay/compare/v3.10.26...v3.10.27
[v3.10.26]: https://github.com/quay/quay/compare/v3.10.25...v3.10.26
[v3.10.25]: https://github.com/quay/quay/compare/v3.10.24...v3.10.25
[v3.10.24]: https://github.com/quay/quay/compare/v3.10.23...v3.10.24
[v3.10.23]: https://github.com/quay/quay/compare/v3.10.22...v3.10.23
[v3.10.22]: https://github.com/quay/quay/compare/v3.10.21...v3.10.22
[v3.10.21]: https://github.com/quay/quay/compare/v3.10.20...v3.10.21
[v3.10.20]: https://github.com/quay/quay/compare/v3.10.19...v3.10.20
[v3.10.19]: https://github.com/quay/quay/compare/v3.10.18...v3.10.19
[v3.10.18]: https://github.com/quay/quay/compare/v3.10.17...v3.10.18
[v3.10.17]: https://github.com/quay/quay/compare/v3.10.16...v3.10.17
[v3.10.16]: https://github.com/quay/quay/compare/v3.10.15...v3.10.16
[v3.10.15]: https://github.com/quay/quay/compare/v3.10.14...v3.10.15
[v3.10.14]: https://github.com/quay/quay/compare/v3.10.13...v3.10.14
[v3.10.13]: https://github.com/quay/quay/compare/v3.10.12...v3.10.13
[v3.10.12]: https://github.com/quay/quay/compare/v3.10.11...v3.10.12
[v3.10.11]: https://github.com/quay/quay/compare/v3.10.10...v3.10.11
[v3.10.10]: https://github.com/quay/quay/compare/v3.10.9...v3.10.10
[v3.10.9]: https://github.com/quay/quay/compare/v3.10.8...v3.10.9
[v3.10.8]: https://github.com/quay/quay/compare/v3.10.7...v3.10.8
[v3.10.7]: https://github.com/quay/quay/compare/v3.10.6...v3.10.7
[v3.10.6]: https://github.com/quay/quay/compare/v3.10.5...v3.10.6
[v3.10.5]: https://github.com/quay/quay/compare/v3.10.4...v3.10.5
[v3.10.4]: https://github.com/quay/quay/compare/v3.10.3...v3.10.4
[v3.10.3]: https://github.com/quay/quay/compare/v3.10.2...v3.10.3
[v3.10.2]: https://github.com/quay/quay/compare/v3.10.1...v3.10.2
[v3.10.1]: https://github.com/quay/quay/compare/v3.10.0...v3.10.1
[v3.10.0]: https://github.com/quay/quay/compare/v3.9.28...v3.10.0
[v3.9.28]: https://github.com/quay/quay/compare/v3.9.27...v3.9.28
[v3.9.27]: https://github.com/quay/quay/compare/v3.9.26...v3.9.27
[v3.9.26]: https://github.com/quay/quay/compare/v3.9.25...v3.9.26
[v3.9.25]: https://github.com/quay/quay/compare/v3.9.24...v3.9.25
[v3.9.24]: https://github.com/quay/quay/compare/v3.9.23...v3.9.24
[v3.9.23]: https://github.com/quay/quay/compare/v3.9.22...v3.9.23
[v3.9.22]: https://github.com/quay/quay/compare/v3.9.21...v3.9.22
[v3.9.21]: https://github.com/quay/quay/compare/v3.9.20...v3.9.21
[v3.9.20]: https://github.com/quay/quay/compare/v3.9.19...v3.9.20
[v3.9.19]: https://github.com/quay/quay/compare/v3.9.18...v3.9.19
[v3.9.18]: https://github.com/quay/quay/compare/v3.9.17...v3.9.18
[v3.9.17]: https://github.com/quay/quay/compare/v3.9.16...v3.9.17
[v3.9.16]: https://github.com/quay/quay/compare/v3.9.15...v3.9.16
[v3.9.15]: https://github.com/quay/quay/compare/v3.9.14...v3.9.15
[v3.9.14]: https://github.com/quay/quay/compare/v3.9.13...v3.9.14
[v3.9.13]: https://github.com/quay/quay/compare/v3.9.12...v3.9.13
[v3.9.12]: https://github.com/quay/quay/compare/v3.9.11...v3.9.12
[v3.9.11]: https://github.com/quay/quay/compare/v3.9.10...v3.9.11
[v3.9.10]: https://github.com/quay/quay/compare/v3.9.9...v3.9.10
[v3.9.9]: https://github.com/quay/quay/compare/v3.9.8...v3.9.9
[v3.9.8]: https://github.com/quay/quay/compare/v3.9.7...v3.9.8
[v3.9.7]: https://github.com/quay/quay/compare/v3.9.6...v3.9.7
[v3.9.6]: https://github.com/quay/quay/compare/v3.9.5...v3.9.6
[v3.9.5]: https://github.com/quay/quay/compare/v3.9.4...v3.9.5
[v3.9.4]: https://github.com/quay/quay/compare/v3.9.3...v3.9.4
[v3.9.3]: https://github.com/quay/quay/compare/v3.9.2...v3.9.3
[v3.9.2]: https://github.com/quay/quay/compare/v3.9.1...v3.9.2
[v3.9.1]: https://github.com/quay/quay/compare/v3.9.0...v3.9.1
[v3.9.0]: https://github.com/quay/quay/compare/v3.8.15...v3.9.0
[v3.8.15]: https://github.com/quay/quay/compare/v3.8.14...v3.8.15
[v3.8.14]: https://github.com/quay/quay/compare/v3.8.13...v3.8.14
[v3.8.13]: https://github.com/quay/quay/compare/v3.8.12...v3.8.13
[v3.8.12]: https://github.com/quay/quay/compare/v3.8.11...v3.8.12
[v3.8.11]: https://github.com/quay/quay/compare/v3.8.10...v3.8.11
[v3.8.10]: https://github.com/quay/quay/compare/v3.8.9...v3.8.10
[v3.8.9]: https://github.com/quay/quay/compare/v3.8.8...v3.8.9
[v3.8.8]: https://github.com/quay/quay/compare/v3.8.7...v3.8.8
[v3.8.7]: https://github.com/quay/quay/compare/v3.8.6...v3.8.7
[v3.8.6]: https://github.com/quay/quay/compare/v3.8.5...v3.8.6
[v3.8.5]: https://github.com/quay/quay/compare/v3.8.4...v3.8.5
[v3.8.4]: https://github.com/quay/quay/compare/v3.8.3...v3.8.4
[v3.8.3]: https://github.com/quay/quay/compare/v3.8.2...v3.8.3
[v3.8.2]: https://github.com/quay/quay/compare/v3.8.1...v3.8.2
[v3.8.1]: https://github.com/quay/quay/compare/v3.8.0...v3.8.1
[v3.8.0]: https://github.com/quay/quay/compare/v3.7.14...v3.8.0
[v3.7.14]: https://github.com/quay/quay/compare/v3.7.13...v3.7.14
[v3.7.13]: https://github.com/quay/quay/compare/v3.7.12...v3.7.13
[v3.7.12]: https://github.com/quay/quay/compare/v3.7.11...v3.7.12
[v3.7.11]: https://github.com/quay/quay/compare/v3.7.10...v3.7.11
[v3.7.10]: https://github.com/quay/quay/compare/v3.7.9...v3.7.10
[v3.7.9]: https://github.com/quay/quay/compare/v3.7.8...v3.7.9
[v3.7.8]: https://github.com/quay/quay/compare/v3.7.7...v3.7.8
[v3.7.7]: https://github.com/quay/quay/compare/v3.7.6...v3.7.7
[v3.7.6]: https://github.com/quay/quay/compare/v3.7.5...v3.7.6
[v3.7.5]: https://github.com/quay/quay/compare/v3.7.4...v3.7.5
[v3.7.4]: https://github.com/quay/quay/compare/v3.7.3...v3.7.4
[v3.7.3]: https://github.com/quay/quay/compare/v3.7.2...v3.7.3
[v3.7.2]: https://github.com/quay/quay/compare/v3.7.1...v3.7.2
[v3.7.1]: https://github.com/quay/quay/compare/v3.7.0...v3.7.1
[v3.7.0]: https://github.com/quay/quay/compare/v3.6.2...v3.7.0
[v3.6.2]: https://github.com/quay/quay/compare/v3.6.0-alpha.9...v3.6.2
[v3.6.0-alpha.9]: https://github.com/quay/quay/compare/v3.6.0-alpha.8...v3.6.0-alpha.9
[v3.6.0-alpha.8]: https://github.com/quay/quay/compare/v3.6.0-alpha.7...v3.6.0-alpha.8
[v3.6.0-alpha.7]: https://github.com/quay/quay/compare/v3.6.0-alpha.6...v3.6.0-alpha.7
[v3.6.0-alpha.6]: https://github.com/quay/quay/compare/v3.6.0-alpha.5...v3.6.0-alpha.6
[v3.6.0-alpha.5]: https://github.com/quay/quay/compare/v3.6.0-alpha.4...v3.6.0-alpha.5
[v3.6.0-alpha.4]: https://github.com/quay/quay/compare/v3.6.0-alpha.3...v3.6.0-alpha.4
## Historical Changelog
[CHANGELOG.md](https://github.com/quay/quay/blob/96b17b8338fb10ca2ed12e9bc920dcbba148289c/CHANGELOG.md)
