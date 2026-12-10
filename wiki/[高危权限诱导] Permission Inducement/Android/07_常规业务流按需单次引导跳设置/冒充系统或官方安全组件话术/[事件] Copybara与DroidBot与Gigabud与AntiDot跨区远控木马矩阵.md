# [事件] Copybara与DroidBot与Gigabud与AntiDot跨区远控木马矩阵

* **攻击类型**：Android 银行木马与远控恶意软件即服务（MaaS）跨区矩阵 · 语音钓鱼（Vishing）/ 短信钓鱼（Smishing）/ 仿冒钓鱼站引流 + 双语变脸与系统工具伪装诱开无障碍服务（Accessibility Service）+ 覆盖层（Overlay）、MQTT/HTTPS 双通道远控、隐藏 VNC（hVNC）、屏幕录制及文件加密勒索
* **活跃时间与地区**：2021-11（Copybara 初现）→ 2023-11 至 2024-08（Copybara 意/西/英战役及 MQTT 变体）→ 2024-06 至 2024-12（DroidBot 欧洲与土耳其 MaaS 战役）→ 2024-08 至 2024-09（Gigabud & SpyNote 协同战役）→ 2025-06（AntiDot IOC 发布）→ 2025–2026（Zimperium 2026 年报及本地 Copybara 实样 `5fc08b4c4197`）· 欧洲（意大利、西班牙、英国、法国、德国、波兰）、土耳其、拉美、东南亚（越南、泰国、马来西亚等）及全球 `90` 个国家/地区
  * **定量指标**：
    * **Zimperium 2026 年报宏观统计**：追踪 `34` 个活跃银行木马家族，靶向 `90` 国 `1,243` 个金融品牌（`1,131` 个传统银行 App + `112` 个支付/加密/交易类金融科技 App，涉及超 `30 亿` 次下载）；2025 年 Android 银行木马攻击量同比增长 `56%`，独立木马安装包增至 `255,090` 个（较 2024 年激增 `271%`）；`TsarBot`、`Copybara`（靶向 `600` 个传统银行 App 与 `88` 个金融科技 App）及 `Hook` 三大家族合计覆盖超 `60%` 的银行与金融科技应用；美国受靶向银行 App 数量居首（`162` 个），其次为英国 `69`、西班牙 `65`、土耳其 `55`、意大利 `52`、澳大利亚 `50`、德国 `48`、印度 `42`、法国 `38`、波兰 `35`、阿联酋 `35`；`34` 个家族中 `85%` 具备账户与交易接管能力、`85%` 具备持久化与对抗逃逸能力、`73%` 具备完整设备接管（DTO）、`50%` 具备金融勒索（Financial Extortion）能力、`38%` 具备上下文劫持能力。
    * **DroidBot**：已识别 `17` 个关联运营分支（Affiliates），靶向 `77` 个金融机构、加密货币交易所与国家组织；截获单个活跃 MQTT 僵尸网络包含 `776` 台独立受感染设备（覆盖英国、意大利、法国、土耳其、德国，其中英国受害设备最多）；地下论坛 MaaS 月订阅费为 `3,000` 美元。
    * **Gigabud & SpyNote**：识别 `11` 台 C2 服务器与 `79` 个钓鱼网站，靶向超 `50` 个金融移动应用（含 `40+` 家银行与 `10+` 个加密货币平台）。
    * **AntiDot（LARVA-398）**：公开 `11` 个后端服务器 IP、`24` 个 Gate 域名及 `300+` 个样本 SHA-256 哈希。
* **涉事软件与样本**：
  * **Copybara**：基于 B4A 框架开发；伪装 `Caixa Sign Nueva`（`CaixaBankSignNueva.apk`）、`BBVA Codigo`（`BBVACodigo.apk`）、`Sabadell Codigo`、`BNLToken.apk` / `BNLApp.apk` / `MyBNL.apk` / `appbnl.apk`、`MediobancaToken.apk`、`CheBancaToken.apk`、`agricole.apk`、`ibl.apk`、`popso.apk`、`ing.apk`、`bbva.apk`、Google Chrome 及 IPTV 应用；使用 `Mr. Robot` 钓鱼管理面板与 `JOKER RAT` C2 面板；Cleafy 披露 IOC 含 `22483da70e998a316e9ac5b905b0fc9e`、IP `176.124.32[.]39` 及 `proceder-al-modulo[.]com` 等 9 个钓鱼域名；Zscaler 披露 79 个样本 SHA-256（含 `01b0e9cb7e864e753261b94e3e652254968d8188562a5abfc240d19fa783bc5f` 等）、14 个 C2 IP（如 `146.103.41[.]28`、`176.124.32[.]39`）及 44 个托管 URL（如 `scarica-app[.]icu/ZTk1ODliMTAwNTdiYjQwYjJjZDVmMDg2OTEzOTM5MWY/MyBNL.apk`）。
    * **本地归档 Copybara 实样**：`Copybara_5fc08b4c4197d940.apk`（包名 `com.ilmybnlapp.apk`，应用名 `Star Patcher`，`android@android.com` 测试证书签发，SHA-256 `5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715`｜样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_5fc08b4c4197d940.apk`）。
  * **DroidBot**：B4A 框架开发，土耳其语团伙运营；伪装为 `Chrome`、`Google Play Store`、`e-ifade` 与通用安全工具；靶向 `77` 个品牌包名（含 `com.bbva.bbvacontigo`、`es.bancosantander.apps`、`it.bnl.apps.banking`、`com.unicredit`、`tr.gov.turkiye.edevlet.kapisi`、`com.binance.dev`、`io.metamask` 等）；C2 域名 `dr0id[.]best`、`k358a192.ala.dedicated.aws.emqxcloud[.]com`、`ie721f2d.ala.dedicated.aws.emqxcloud[.]com`；样本 MD5：`fe8d76ba13491c952f7dd1399a7ebf3c`（Chrome）、`2ce47ed9653a9d1e8ad7174831b3b01b`（Chrome）、`e6f248c93534d91e51fb079963c4b786`（Google Play Store）、`0137a72f0cb49a73e13b30c91845d42d`（Chrome）、`2f66f5bb7d3e8267b01cf1edfbf7384e`（e-ifade）。
  * **Gigabud & SpyNote**：`79` 个钓鱼网站仿冒埃塞俄比亚航空（Ethiopian Airlines）、越南贷款平台及政府服务；采用 `Virbox` 加壳器保护。
  * **AntiDot（LARVA-398）**：三合一 MaaS（内置 Loader、Packer 与 Botnet）；11 个后端 IP（`5.231.25.202`、`191.96.166.61`、`162.249.173.129` 等）、24 个 Gate 域名（`neuroflux42.com`、`trustcdncloud.space`、`openkitchen22.site` 等）及 300+ 个 SHA-256（如 `c62faa663c6989f63aa8bb821ee5aa293cb3a185c68ee9bf16058d36247c8e8b`、`9f4f6b2967f8fa1bfb0bee0b29443c7469a7ceef7d913f270b9a00f71b700f96`、`60d52fe816305756a8c9e49b935ceee6eca639de860bd4367a289802d37de6b0`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多向量接触与引流（Vishing / Smishing / 仿冒站点）

* **行为序列与强迫交互**：
  1. **Copybara（Vishing + `Mr. Robot` 钓鱼面板协同）**：团伙通过 Cloudflare 反向代理隐藏真实服务端，借助 `Mr. Robot` 面板同时调度多国银行钓鱼套件（按地理围栏、设备指纹与黑名单 ASN 过滤，仅向英国、西班牙、意大利的移动端访客释放动态随机子目录钓鱼页）。钓鱼页先套取受害者登录凭据、手机号及账户余额估算值并推送至 Telegram 群组；随后母语欺诈话务员（在面板中按 `"Da chiamare"` 未拨打 / `"Fatto"` 已拨打 / `"Elimina"` 删除状态分拣名单）冒充目标银行反诈/安全团队来电实施语音钓鱼，诱导受害者点击短信链接下载伪装成银行安全令牌（名称含 `"Token"`、`"Sicuro/Seguro"`，如 `"Caixa Sign Nueva"`、`"BBVA Codigo"`、`"Sabadell Codigo"`）、Google Chrome 或 IPTV 的 APK。
  2. **DroidBot**：通过社工侧载分发伪装为通用安全工具、Google 服务（`Google Play Store`）、`Chrome` 或土耳其司法政务应用 `e-ifade` 的恶意 APK；其运营者在俄语地下论坛以每月 3,000 美元招揽 MaaS 下线（含加壳器与服务器访问权限），且不屏蔽 CIS 国家。
  3. **Gigabud & SpyNote**：依托同一批背后域名与 `79` 个仿冒钓鱼站（仿冒埃塞俄比亚航空等大型航司、电商平台、政府服务及越南贷款网站），协同分发 `Gigabud` 与 `SpyNote` 恶意安装包，重点收割超过 `50` 个银行及加密货币应用用户。
  4. **AntiDot**：由 `LARVA-398` 作为包含专用加载器（Loader）、加壳器（Packer）与僵尸网络基础设施的三合一 MaaS 套件向地下买家交付投放。
* **真实诱骗原话 / 界面文案**：

> **【Copybara 面板跟进状态与伪装令牌命名原话】**
> * `"Caixa Sign Nueva"` / `"BBVA Codigo"` / `"Sabadell Codigo"`（伪装西班牙银行安全签名与验证码客户端命名）
> * `"Da chiamare"` / `"Fatto"` / `"Elimina"`（`Mr. Robot` 面板用于追踪语音钓鱼来电回访状态的菜单标签：待拨打 / 已拨打 / 删除）
>
> **【原文转述话术】**
> * Copybara 语音钓鱼操作员伪造目标银行官方来电号码，在电话中自称为银行反诈/安全团队（anti-fraud / security team），诱导 Android 用户点击短信中的钓鱼链接侧载安装恶意银行应用；Gigabud 则在仿冒航空公司、政府或越南贷款站点中诱骗受害者下载安装恶意应用。

#### 阶段 2：冷启动双语变脸与初始索权引导

* **行为序列与强迫交互**：
  1. **Copybara**：冷启动后若尚未获得无障碍权限，应用首先展示攻击者定制的引导界面，并在后台持续触发通知与 Toast 消息催促开启权限。在本地归档实样 `Copybara_5fc08b4c4197`（桌面名称 `Star Patcher`，包名 `com.ilmybnlapp.apk`）中，同一份内置 HTML 诱导页会根据设备系统语言动态切换完全不同的伪装身份：面对意大利语用户伪装为“Chrome 更新”，面对英语用户则伪装为高阶系统修改工具 `Shizuku LP Integration`，宣称由于近期 Android 更新必须开启无障碍服务才能修改其他应用及 Google Playstore 等系统应用内存，且明确欺骗用户“本应用不会使用读取屏幕和模拟点击等常规功能”。
  2. 此外，实测中还观察到该实样在页面上叠加阻塞式 `"No internet"`（无网络连接）模态对话框（仅提供 `OK` 按钮，剥离取消选项），迫使用户反复点击交互。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍 Copybara 实样 `5fc08b4c4197` 英语环境 `Shizuku LP Integration` 引导页原话】**
> * `"Shizuku LP Integration"` — `"Required to edit other apps memory with ADB/Shizuku after recent android updates. Also needed to edit system apps like the Google Playstore."`（Shizuku LP 集成——近期 Android 更新后需用于通过 ADB/Shizuku 编辑其他应用内存，也是编辑 Google Playstore 等系统应用所必需的。）
> * `"Click the \"Continue\" button and follow the steps to enable the service. The normal functions of the service (reading the screen and emulating taps) is not used by this app, but the service must exist for android to let us edit other apps memory and edit any system apps."`（点击“继续”按钮并按步骤启用服务。本应用不会使用该服务的常规功能（读取屏幕和模拟点击），但 Android 要求必须存在该服务才能允许我们编辑其他应用内存和任何系统应用。）
> * `"1 Open settings"` / `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."` / `"3 Activate the \"Star Patcher\" option."`（1 打开设置 / 2 在无障碍中打开“已下载的服务”或“已安装的服务” / 3 激活“Star Patcher”选项。）
> * `"No internet"` / `"Please make sure you are connected to the internet"`（无网络 / 请确保您已连接到互联网）

![阶段 2 实景（本机实拍）：Copybara 实样 5fc08b4c4197 英语环境弹出 Shizuku LP Integration 无障碍诱导教学页及 No internet 阻断弹窗](../../../../assets/samples/android/5fc08b4c4197_utg_storyboard.png)

#### 阶段 3：无障碍强迫授权、默认短信接管与防卸载自保

* **行为序列与强迫交互**：
  1. 四大家族（Copybara、DroidBot、Gigabud、AntiDot）在端内均以诱导开启 Android 无障碍服务（`AccessibilityService`）为核心枢纽。
  2. **防卸载与设置阻断**：一旦无障碍服务被开启，Copybara 通过 `isAutoSystDalogClker` 拦截并阻断用户访问系统设置菜单中的特定选项（防止卸载应用）；DroidBot 则内置多语言防卸载页面 `security.html`（支持英语、意大利语、西班牙语、土耳其语），直接向试图卸载的用户弹出安全阻吓警告。
  3. **默认短信接管（Copybara `SMS RAT`）**：攻击者在 `JOKER RAT` 面板点击 `"SMS RAT"` 后，受感染设备弹出伪装为目标银行名称与图标的系统提示或设置页，要求将恶意应用设为默认短信管理器，从而静默拦截并隐藏所有银行短信 2FA OTP。
* **真实诱骗原话 / 界面文案**：

> **【DroidBot 内置 `security.html` 防卸载页面原话（支持英/意/西/土四语）】**
> * `"The application cannot be uninstalled for security reasons"`（出于安全原因，无法卸载此应用）
>
> **【Copybara 实样 `5fc08b4c4197` 无障碍服务系统列表意大利语描述（静态提取）】**
> * `.backgroundservice` 声明意大利语描述，自称用于“保护设备、查找并拦截病毒”。

#### 阶段 4：覆盖层窃密、实时录屏/hVNC 操控与盗刷勒索收割

* **行为序列与强迫交互**：
  1. **动态覆盖层与假通知诱捕（Copybara / DroidBot）**：Copybara 连接 C2 MQTT 服务器（端口 `52997`，订阅 `commands_FromPC` 队列）后，从 C2 拉取包含伪造加密货币交易所与银行登录页的 ZIP 包，或根据已安装应用列表上传定制 HTML/CSS/JS 覆盖层；同时利用 `Send_Create_Notification` 推送伪造银行通知诱骗受害者主动点开目标银行 App 触发覆盖层。
  2. **黑屏 VNC 与无声设备上欺诈（Copybara / DroidBot）**：Copybara 支持 `Send_LockScreen_Overlay` 将屏幕亮度降至最低并铺设纯黑遮罩（或加载 `urllink` / 自定义 HTML 遮罩），配合 `Send_Click_FromPCToAndroidDevice`、`Send_Swipe_Action_ACS`、`Send_Text_FromPCToAndroidDevice` 及 `Send_DeviceScreenShot_Permission`（向 `med` 队列推流屏幕）实现隐蔽远控操作；DroidBot 除借助无障碍执行模拟点击、填表、强制挂断或转移来电外，还支持带 `"blank-screen"`（黑屏模式）的 hVNC 远控操作。
  3. **屏幕录制与全量监控（AntiDot / Copybara / SpyNote）**：AntiDot 利用无障碍滥用进行屏幕录制、短信拦截与应用日志窃取；Copybara 支持前后摄像头开启（`send_custom_opencam` / `send_custom_opencam2`）、麦克风窃听（`send_custom_openmics`）及全时按键记录。
  4. **文件加密与设备锁死勒索（Zimperium 2026 趋势）**：Zimperium 2026 报告揭示银行木马已从单纯资金盗刷升级至勒索变现——在盗取金融账户后进一步加密手机本地文件、修改设备解锁图案将受害者锁在设备外，并索要比特币解锁赎金；Copybara 指令集中亦包含 `FormatthisDevice`（清除浏览器历史并擦除设备数据）与 `send_admn_lckdvcs_on`（要求设置新锁屏密码并锁定设备）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层或勒索窗逐字文案（Copybara 覆盖层直接高仿主流加密货币交易所及欧洲银行官方登录表单，且可通过 `send_custom_pagebuilder` 动态拼接 `PB_Data` 文本与输入框字段）。

---

### 真实样本静态逆向与代码对抗特征

* **Copybara MQTT 远控架构与 59 项指令集（Zscaler ThreatLabz）**：
  * **开发框架与通信协议**：基于 B4A（Basic4Android）开发，使用轻量级 MQTT 协议连接 C2 服务器端口 `52997`，订阅指令队列 `commands_FromPC`，并使用 `med`（屏幕流）、`divap_topc`（已安装应用列表）、`Device_Calls_Logs_Save`（通话与联系人）、`Send_SMS_To_Admin_From_Android`（短信上报）等主题回传数据。
  * **核心对抗与远控指令摘要**：防卸载阻断（`isAutoSystDalogClker`）、强制设锁屏密码锁机（`send_admn_lckdvcs_on`）、黑屏遮罩与伪装 WebView（`Send_LockScreen_Overlay` / `Send_LockScreen_Overlay_URL` / `Send_LockScreen_Overlay_CO` / `send_custom_pagebuilder`）、动态下发覆盖层（`send_inj_lst`）、隐藏桌面图标（`Hide_AppData_Info`）、屏蔽/删除特定应用与通知（`Send_blocknoti_CertainApp` / `Send_Block_Certain_App` / `Send_Uninstall_CertainApp`）、远程手势与键盘注入（`clickbyid` / `Send_Click_FromPCToAndroidDevice` / `Send_Text_FromPCToAndroidDevice` / `Send_Pattren_Action_ACS`）、前后摄与麦克风采集（`send_custom_opencam` / `send_custom_openmics`）以及数据擦除（`FormatthisDevice`）。
* **DroidBot 双通道通信与加密/解密机制（Cleafy Labs）**：
  * **动态寻址**：向硬编码域名的 `/GETM5662` 端点发起 HTTP 请求获取 MQTT Broker 地址（新版响应先加密再 Base64 编码）。
  * **MQTT 载荷加解密链**：明文按 UTF-8 序列化为字节数组 → 使用重复密钥模式 `PO0000000000000000000L` 进行逐字节异或（XOR）加密 → `zlib` 压缩后发布至按主题隔离的 MQTT 通道（另预留未启用主题 `applicationlog`、`pinsave`、`injectionlog`）。
  * **动态字符串解密依赖**：内嵌 C2 凭据字符串解密函数依赖包名（package name）、版本与名称（version and name）及特定整数（integer）共 4 个参数。
* **本地归档实样 `Copybara_5fc08b4c4197d940.apk`（SHA-256：`5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715`）静态逆向实证**：
  * **基础信息与权限面**：体积 `4,731,711` 字节，包名 `com.ilmybnlapp.apk`，桌面显示名 `Star Patcher`，`targetSdk=33`，使用泄露的 `android@android.com` 测试证书签发；包含 1 个未加壳 `classes.dex`（`5,169,520` 字节）及 `12` 份内嵌 HTML/JS 资产，实测 Manifest 声明 `35` 项权限（含 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`）。
  * **动态换标与跨语种对抗**：内置 HTML 诱导页内的 `Chrome Update` / `Google Chrome` 占位符在运行时被动态替换为自身应用标签；同一套 HTML 对意大利语环境展示 Chrome 更新诱饵、对英语环境展示 `Shizuku LP Integration` 诱饵，而 `accessibility_service_config` 中的 `settingsActivity` 指向不存在的 `com.com.android.rr.main`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: 2026 Mobile Banking Heist Report (34 Families Across 90 Countries) (2026)](https://lp.zimperium.com/hubfs/MAPS/REPORT/FIN/2026%20Mobile%20Banking%20%20Report.pdf)
  * [Cleafy Labs: On-Device Fraud on the Rise — Exposing a Recent Copybara Fraud Campaign (2024-03-04)](https://www.cleafy.com/cleafy-labs/on-device-fraud-on-the-rise-exposing-a-recent-copybara-fraud-campaign)
  * [Zscaler ThreatLabz: Technical Analysis of Copybara (59 MQTT Commands) (2024-08-21)](https://www.zscaler.com/tw/blogs/security-research/technical-analysis-copybara)
  * [Cleafy Labs: DroidBot — Insights from a New Turkish MaaS Fraud Operation (2024-12-04)](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
  * [Zimperium: Coordinated Gigabud & SpyNote Campaign Targeting 50+ Banking Apps (2024-09-12)](https://zimperium.com/resources/zimperium-identifies-coordinated-mobile-malware-campaign-targeting-banking-apps-worldwide)
  * [PRODAFT GitHub IOC: AntiDot Android 3-in-1 MaaS Botnet Analysis & 12 SHA-256 Hashes](https://github.com/prodaft/malware-ioc/blob/master/AntiDot/README.md)
* **真实下载样本**：
  * `Copybara_5fc08b4c4197d940.apk`（`Copybara`）：SHA-256 `5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_5fc08b4c4197d940.apk`
