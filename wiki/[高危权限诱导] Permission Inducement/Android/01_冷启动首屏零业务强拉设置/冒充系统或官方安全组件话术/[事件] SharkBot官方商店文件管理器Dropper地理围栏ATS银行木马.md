# [事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马

* **攻击类型**：Android 移动银行木马与高危权限诱导（Google Play 合法外衣 Dropper 上架 + 双重地理围栏与目标银行探测 + 假“应用更新”/高仿 Play 商店页外包浏览器下载安装 + 无障碍服务与覆盖层窃密 + ATS 自动转账）
* **活跃时间与地区**：2022 年 10 月初（SharkBot v2.29–2.32，ThreatFabric 于 2022 年 10 月 28 日披露） → 2022 年 11 月 21 日 Bitdefender Labs 披露后续批量上架变种 · Dropper 地理围栏精准锁定 **英国（`GB`）** 与 **意大利（`IT`）**，主载荷目标银行与加密钱包覆盖意大利、英国、德国、西班牙、波兰、奥地利、美国及澳大利亚（相关 Dropper 在 Google Play 累计获得逾万次安装，其中 `X-File Manager` 与 `Codice Fiscale 2022` 单款均达 `10,000+` 次安装，`LiteCleaner M` 达 `1,000+` 次安装）。
* **涉事软件与样本**：
  * **Google Play 涉事 Dropper 应用与包名**：
    * **`X-File Manager`**（`com.victorsoftice.llc`，超 10,000 次安装，后流向 `apksos[.]com`、`pt.modapkdown[.]com` 等第三方站）
    * **`FileVoyager`**（`com.potsepko9.FileManagerApp`，本地实样 `900fe34d`，伪造签名 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=Calif`）
    * **`File Manager Small, Lite`**（`com.paskevicss752.usurf`，针对意、英用户，含 `REQUEST_INSTALL_PACKAGES`）
    * **`Codice Fiscale 2022`**（`com.iatalytaxcode.app`，超 10,000 次安装，伪装意大利税号计算器，仅声明 3 项常规权限，针对意大利用户）
    * **`LiteCleaner M`**（`com.ltdevelopergroups.litecleaner.m`，超 1,000 次安装）
    * **`Phone AID, Cleaner, Booster`**（`com.sidalistudio.developer.app`，活跃于第三方商店 `apksos[.]com`、`apkaio[.]com`、`www.modapkdown[.]com`）
  * **二阶段 SharkBot 主载荷伪装**：**`_File Manager`**（Bitdefender 检出名 `Android.Trojan.Banker.ZP`）、**`_Codice Fiscale`**（`com.hzpwksdljgeibc.gmzjwdule`、`com.gxulzkj.atuqczml`）
  * **恶意家族与载荷分发基础设施**：`SharkBot`（v2.29–2.32）；载荷下载服务器 `http://94[.]198[.]53[.]205/loader_08_2022_03e19619736ebb206d5dc24b6ca3a84f/`（俄罗斯 IP）
  * **高危权限与系统能力**：文件管理器路线声明 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`GET_ACCOUNTS`、`MANAGE_ACCOUNTS`、`PACKAGE_USAGE_STATS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`（一阶段刻意零声明无障碍权限）；二阶段载荷索取无障碍服务、短信与覆盖层权限
  * **报告与本地实样 SHA-256 哈希**：
    * **Dropper 实样 `FileVoyager`**：`900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_900fe34d5394689c.apk` 及 `raw_archives/SharkBot_900fe34d5394_900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip`）
    * **ThreatFabric 披露 Dropper 与载荷**：`5649fb11661e059a6fa276127be2ea688471fec7cd3b1f4b2745a7d2b048cc26`（`Codice Fiscale 2022`）、`84cad5780bb72075a9904040811e82fae39243d0a28c51f6095bc8b841c55356`（`File Manager Small, Lite`）、`0cbd727b7fa8d9938746475e91fb22a46b75cdcca2778db78073e3c3da70ad31`（`_Codice Fiscale`）、`008338b39c0abf3aa75e92e845c34ac60e049a480eb1e0ab8d3147085a7bb745`（`_Codice Fiscale`）
    * **Bitdefender 披露 Dropper 与载荷**：`fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140`、`5481908f7cf651fde7b902f70c5c6f900a413de5976e1e0ba2b60c44f2a060c4`、`5ee5894c2be17c542601c113225862129ed96da6e6bd0d80c5ef0d500ad21fe3`、`0fb6f45af7834c742db0c7b68a61d177c49bb4c59e19640c62723c6b38a777ad`、`6f1eb9c21b026eecfd65459ec4cffe3954d24619010741e18722108d7bacf3d1`、`5e858fa31abe3b048be815a96234daa1123a9aab113d6f80b95dbf9437fb7343`、`e2d2e7683e07c5ffa7b5475433057cec5c2993167f47ea650941f9871923792d`、`72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e`、`218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a`、`844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd`、`25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366`、`b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de`、`618ee1e79a927c57831527faf19739276f2706b6200ee8f52aa0eb0c66de6828`、`9a8345bcbc06fc4225d7b03d0a8a4c04c3e7b2fafbf9e00e7ca57dd95034ae34`（二阶段 `_File Manager` 主体）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合乎政策外衣的官方商店 Dropper 上架与多账号批量铺货

* **行为序列与强迫交互**：
  1. 面对 Google Play 对银行木马与 `REQUEST_INSTALL_PACKAGES` 权限的政策收紧，SharkBot 团伙分化出两条绕过谷歌商店审核的 Dropper 伪装路线：
     * **路线 A（文件管理器合法权限伪装）**：将一阶段释放器伪装成具有真实文件管理功能的 `X-File Manager`、`FileVoyager`、`File Manager Small, Lite` 等工具上架 Google Play（并由多个个人开发者账号批量换壳铺货，单款安装量突破 10,000 次）。由于“文件管理器”属于 Google Play 政策允许以“安装 APK 包”作为核心功能的品类，得以名正言顺保留 `REQUEST_INSTALL_PACKAGES` 权限；且开发者资料页在 Google Play 上被刻意限制为仅对意大利和英国用户可见。
     * **路线 B（极简 3 权限税号工具伪装）**：将 `Codice Fiscale 2022` 伪装为意大利税号计算工具上架 Google Play（安装量逾 10,000 次），彻底剔除 `REQUEST_INSTALL_PACKAGES` 等高危安装权限，全包仅声明 3 项常见权限以维持极低的静态风险特征。
  2. 此外，同源清理工具类 Dropper（如 `LiteCleaner M`、`Phone AID, Cleaner, Booster`）在官方商店下架后，仍在 `apksos[.]com`、`apkaio[.]com`、`modapkdown[.]com` 等第三方站点持续传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段商店宣传逐字文案（Bitdefender 报告显示大量意大利语受害用户在商店评论区留言指认该应用释放恶意软件）。

#### 阶段 2：端云双重地理围栏校验与目标银行清单探测

* **行为序列与强迫交互**：
  1. 受害者安装并打开 Dropper 后，应用首先执行反模拟器检测，阻断安全研究人员和沙箱的动态分析。
  2. 随后进入**端云双重地理围栏**：
     * 本地端检查设备 SIM 卡归属国家代码（SIM ISO / SIM country）：`Codice Fiscale 2022` 仅在 SIM 卡归属为 **`"it"`（意大利）** 时继续执行，否则保持静默正常功能；`X-File Manager`、`FileVoyager` 与 `File Manager Small, Lite` 则严格校验 SIM ISO 是否匹配 **`IT`（意大利）** 或 **`GB`（英国）**。
     * 服务端校验：当 `Codice Fiscale 2022` 向 C2 发起请求时，若来访 IP 非意大利归属，C2 仅返回默认的 `"exit"` 退出指令；只有命中意大利 IP 时才下发包含二阶段载荷 URL 的配置数据。
  3. 针对 `X-File Manager` 与 `FileVoyager`，应用还会利用加密存储的目标清单与 `QUERY_ALL_PACKAGES` 权限扫描受害者手机是否已安装至少一款列表内的英国或意大利目标银行 App（如 Barclays、HSBC UK、Lloyds、Santander UK、Intesa Sanpaolo、Fineco、BNL、BancoPosta 等 36 款金融应用），未命中则不触发投毒。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（检测过程在后台静默执行）。

#### 阶段 3：假“应用更新”与高仿 Google Play 商店页外包浏览器安装二阶段载荷

* **行为序列与强迫交互**：
  1. 环境与目标银行校验全部命中后，两条路线的 Dropper 采用差异化社会工程学话术诱导受害者安装二阶段完整的 SharkBot APK（如 `_File Manager` 或 `_Codice Fiscale`）：
     * **文件管理器路线（`X-File Manager` 等）**：向 `http://94[.]198[.]53[.]205/loader_08_2022_03e19619736ebb206d5dc24b6ca3a84f/` 发起请求下载二阶段载荷包并写入本地，随后弹出**伪装成当前应用更新（`"update"`）**的提示，诱骗用户亲自确认安装所释放的 `_File Manager` APK。
     * **极简 3 权限路线（`Codice Fiscale 2022`）**：为规避应用自身申请安装权限，Dropper 在内部打开一个**高仿 Google Play 商店的伪造页面**（冒充 `Codice Fiscale` 官方详情页，展示虚假的安装量与好评数），催促用户立即执行应用更新；页面打开不久即自动触发浏览器下载 APK，将“下载与安装确认”步骤外包给系统浏览器，让受害者误以为来源可信而手动放行安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Bitdefender & ThreatFabric 报告披露）】**
> * `X-File Manager` 释放 `_File Manager` 安装包后，向受害者弹出假冒“当前应用需要更新”的提示，诱使其确认安装所释放的 APK。
> * `Codice Fiscale 2022` 弹出高仿 Google Play 商店的应用更新页（附带伪造的安装数与用户评价），催促受害者立即点击更新，随后通过浏览器自动下载安装 SharkBot 载荷。

#### 阶段 4：无障碍强迫授权、网页覆盖窃密与本机 ATS 自动转账

* **行为序列与强迫交互**：
  1. 二阶段 SharkBot 载荷安装启动后，立即诱导受害者授予 **无障碍服务（Accessibility Services）** 等高危权限，并自动/引导放行短信读取与悬浮窗覆盖权限；同时通过内置 DGA 算法计算并回连 C2 服务器。
  2. 当受害者在英国、意大利、德国、西班牙、波兰、奥地利、美国或澳大利亚使用列表中的 40 余款主流银行及加密货币 App（含 Barclays、HSBC、Lloyds、Santander、Intesa Sanpaolo、Commerzbank、Sparkasse、N26、CaixaBank、Wells Fargo、Citi、Binance、PayPal、Revolut 等）时，木马弹出高仿登录覆盖层窃取网银凭据与银行卡信息。
  3. 最终，木马驱动低交互自动化转账系统（ATS）在受害者手机正版银行 App 内自动填写转账单并静默拦截短信/通知栏 OTP 验证码，无需攻击者人工全程值守即可完成盗转收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段二阶段载荷的逐字弹窗文本。

---


![阶段 1 实景（报告原图）：Google Play 商店中伪装为 File Manager All-in-one 的 SharkBot 银行木马下载器页面（开发者 Vogel Michael Werner，下载量 5K+，更新于 2022 年 11 月 28 日）](../../../../assets/report_screenshots/p1_perm/www-kaspersky-com-3ae6fde5cd_e18a1eed.png)


![阶段 1 实景（同序列机制参照）：工具/安全类应用外壳以设备风险与状态异常提示制造紧迫感并引导前往系统权限设置的流转参照](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

![阶段 2 实景（同序列机制参照）：Android 系统「允许安装未知应用（Install unknown apps / Allow from this source）」授权切换及安装确认弹窗流转参照](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

### 真实样本静态逆向与代码对抗特征

* **加密配置与抗分析设计（Bitdefender & ThreatFabric 逆向）**：
  * **配置列表加密**：`X-File Manager`（`com.victorsoftice.llc`）与 `FileVoyager`（`com.potsepko9.FileManagerApp`）共享完全相同的加密国家代码、载荷下载 URL 与目标银行列表，运行前先在本地执行反模拟器检查与解密例程。
  * **权限极简与浏览器外包投放**：`Codice Fiscale 2022`（`com.iatalytaxcode.app`）为应对 Google Play 对 `REQUEST_INSTALL_PACKAGES` 的限制，主动删减权限至仅 3 项常规权限，通过内置高仿 Play 商店 HTML/Web 页面外包浏览器完成 APK 下载。
* **本地在野实样 `FileVoyager`（`900fe34d`）静态取证锚点**：
  * **文件结构与零壳特征**：包名 `com.potsepko9.FileManagerApp`，桌面名 `FileVoyager`；APK 共 1,151 个条目，内含 `2` 个未加壳 `classes.dex`（`total_dex_bytes = 9,886,288`），无 `.so` 与 `.html` 资产，未加壳混淆。
  * **权限与 DEX 敏感原语**：`AndroidManifest.xml` 声明 16 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`MANAGE_ACCOUNTS`、`GET_ACCOUNTS`，且刻意**不包含 `BIND_ACCESSIBILITY_SERVICE` 声明**；DEX 字节码包含 `package_installer_session`、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_text` 及明文 `hxxps://play[.]google[.]com/store` 字符串。
  * **签名伪装**：证书主题伪造为 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif`，与 `X-File Manager`（`25e2a148`）同源换壳铺货特征高度一致。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender Labs: Android SharkBot Droppers on Google Play Underline Platform's Security Needs](https://www.bitdefender.com/en-us/blog/labs/android-sharkbot-droppers-on-google-play-underlines-platforms-security-needs)
  * [ThreatFabric: Malware Wars — The Attack of the Droppers](https://www.threatfabric.com/blogs/the-attack-of-the-droppers)
* **真实下载样本**：
  * 本地样本实测档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] SharkBot_FileVoyagerDropper_900fe34d.md`
  * 完整 SHA-256：`900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_900fe34d5394689c.apk` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_900fe34d5394_900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip`
* [Kaspersky: Mobile Banking Trojan Installers Report](https://www.kaspersky.com/about/press-releases/200000-new-mobile-banking-trojan-installers-discovered-double-the-2021)
* 本地样本实测档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] SharkBot_XFileManagerOEMCoach_25e2a148.md`
* 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_25e2a148a586acc6.apk` 及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_25e2a148a586_25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip`
* **权威网页报告**：本案为本地捕获安装包独立静态与实测剖析档案，未关联外部单篇网页报告。
* 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_25e2a148a586_25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_25e2a148a586acc6.apk`
