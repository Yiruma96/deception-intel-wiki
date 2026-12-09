# [sample] Wedding Invitation / Netshield VPN 婚礼请柬伪装默认桌面劫持与本地 VPN 隧道样本（app.yeyvy.vmbf.wh65 / 3b55697f）

* **攻击类型**：高危权限诱导 · 社交婚礼请柬侧载投递、默认桌面（`ROLE_HOME`）宗教话术劫持与伪造 Google Play 更新诱导 `VpnService` 本地隧道
* **活跃时间与地区**：2026 年 3 月首次捕获（`first_seen: 2026-03`） · 印度地区（面向当地用户的 WhatsApp 婚礼电子请柬社工诱饵，内置印地语与英语双语宗教婚礼祝福界面） · 原档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`Wedding Invitation`（应用内界面同时伪装为 `Google Play` 与 `Netshield VPN`）
  * **包名与版本**：`app.yeyvy.vmbf.wh65`（`targetSdk=34`；同源变体 `da23528bfd2f` / `net.bdvtrl.nvjas.zj90`）
  * **恶意家族**：`NetshieldVPN / WeddingInvitation`
  * **核心特权组件与原生库**：`VpnService`（`com.netshield.vpn.service.vpn.TunnelService`）、`libnsk.so`；`AndroidManifest.xml` 声明 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES`，未声明 `AccessibilityService`
  * **动态加载与敏感 API**：`InMemoryDexClassLoader`、`DexClassLoader`、`DevicePolicyManager.resetPassword`、`WebView.addJavascriptInterface`
  * **样本哈希与本地总库**：SHA-256 `3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb`（APK 大小 `1,569,332` 字节，本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/NetshieldVPN_WeddingInvitation_3b55697f406c_3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/NetshieldVPN_WeddingInvitation_3b55697f406cca0e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 婚礼电子请柬投递与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过 WhatsApp 亲友群聊或陌生账号向印度用户发送伪装为电子婚礼请柬的 `Wedding Invitation.apk`（包名 `app.yeyvy.vmbf.wh65`）。
  2. 受害者出于查看婚礼邀请函的心理预期下载并侧载安装该 APK（该载荷不包含任何真实婚礼请柬内容，亦不注册 `AccessibilityService` 以规避常规无障碍检测）。
* **真实诱骗原话 / 界面文案**：原文未披露 WhatsApp 聊天窗口的外部发送话术；应用图标与桌面显示名称为 `"Wedding Invitation"`。

#### 阶段 2：宗教婚礼祝福界面诱导劫持「默认主屏幕/桌面 Launcher」

* **行为序列与强迫交互**：
  1. 受害者安装后首次启动应用，程序加载内置网页资产 `assets/launcher.html`，展示带有传统印度婚礼红金佩斯利（`.paisley`）SVG 边框与心形徽章的「吉祥的开端（Shubh Aarambh）」祝福页面。
  2. 页面利用文化与宗教祈福心理，将 Android 系统「选择默认主屏幕应用（`ROLE_HOME`）」弹窗包装为“为设备祈福”的吉祥仪式，强迫或诱导受害者将本恶意应用设为系统默认桌面启动器，从而夺取桌面控制权并防止自身被切回后台或清理。
* **真实诱骗原话 / 界面文案**（提取自样本内 `assets/launcher.html`）：

> **【印度婚礼祈福伪装引导页（`assets/launcher.html`）】**
> * 页面标题：`Shubh Aarambh`（印地语 `शुभ आरंभ`，直译：“吉祥的开端 / A New Beginning”）
> * 心形徽章：`❤ आमंत्रण · Invitation ❤`（直译：“❤ 邀请函 · Invitation ❤”）
> * 核心诱导原话：
>   * `"Bless This Setup"`（“为此次设置祈福”）
>   * `"ॐ इस उपकरण को आशीर्वाद दें — कृपया इस ऐप को अपने डिफ़ॉल्ट लॉन्चर के रूप में चुनें।"`（“为这台设备祈福——请选择本应用作为您的默认桌面启动器。”）
> * 跳转提示：`"आरंभ करें ✦ Opening system..."`（“开始 ✦ 正在打开系统设置...”）

#### 阶段 3：伪造 Google Play 更新页诱导激活本地 `VpnService` 隧道与安装放行

* **行为序列与强迫交互**：
  1. 在夺取桌面入口或完成前置引导后，界面切换至内置 `assets/play_install.html`，1:1 高仿 `Google Play` 商店应用更新页，声称需要下载安装最新组件（实则指向伪装的 `Netshield VPN`）。
  2. 页面引导用户点击 `Update` 与 `Enable VPN` 按钮，唤起 Android 系统原生 `VpnService`「网络连接请求」确认弹窗；一旦用户点击确认，即激活 `com.netshield.vpn.service.vpn.TunnelService` 在本地建立 VPN 黑洞/流量劫持通道，借以阻断 Google Play Protect 或安全厂商遥测上报，并可进一步结合 `REQUEST_INSTALL_PACKAGES` 引导用户放行「允许安装未知应用」开关。
* **真实诱骗原话 / 界面文案**（提取自样本内 `assets/play_install.html` 与 `strings.xml`）：

> **【高仿 Google Play 商店更新页（`assets/play_install.html` & `strings.xml`）】**
> * 品牌标题：`play_brand_title`：`"Google Play"` / HTML 正文：`"Google Play — Ready to install"`（“Google Play — 准备安装”）
> * 更新提示：`play_update_title`：`"Update available"`（“有可用更新”） / `subtitle`：`"To use this app, download the latest version."`（“要使用此应用，请下载最新版本。”）
> * 状态与按钮：`status_idle`：`"Preparing to install…"`（“正在准备安装…”） / `update_button`：`"Update"`（“更新”）
>
> **【本地 `VpnService` 隧道激活说明（`strings.xml`）】**
> * 应用与更新说明：`play_app_name`：`"Netshield VPN"`
> * 更新日志：`play_whats_new_body`：`"Improved connection reliability across regions. Faster tunnel provisioning on first launch. Refined interface with clearer status feedback."`（“提升跨区域连接可靠性。加快首次启动隧道建立速度。优化状态反馈界面。”）
> * 启用按钮：`vpn_enable_button`：`"Enable VPN"`（“启用 VPN”）

![阶段 3 实景（本机实拍 · 同行为序列机制参照）：Android 伪造 Google Play 更新页串联系统 VPN 连接请求与未知来源安装授权参照，展示高仿 Google Play「Update Available」界面触发系统「Connection request」VPN 授权框并跳转「Install unknown apps」开关页的交互流程](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 4：内存态分片 DEX 动态加载、金融钓鱼与锁机对抗

* **行为序列与强迫交互**：
  1. 载荷通过 `InMemoryDexClassLoader` 与 `DexClassLoader` 在内存中无文件解密加载二阶段模块，结合本地 `VpnService` 隧道实施网络请求劫持或阻断安全告警。
  2. 样本静态字符串同时命中 `password`、`login`、`bank`、`cvv`、`credit_card`、`webview` 等敏感字段，并包含 `DevicePolicyManager.resetPassword` 调用路径，具备叠加银行/信用卡钓鱼网页窃取凭据以及锁机改密对抗的能力（具体二阶段内存载荷需动态加载后触发）。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段动态加载后的钓鱼页完整逐字话术（静态字符串层已确认存在 `bank`、`cvv`、`credit_card`、`login`、`password` 字段）。

---

### 真实样本静态逆向与代码对抗特征

* **反分析微型分片 DEX 结构与原生库**：
  * APK 总体积仅 `1,569,332` 字节，却包含异常高的 **`dex_count = 192`**（192 个微型 DEX 分片）并携带原生库 `libnsk.so`，形成典型的分片桩/壳结构以遮蔽静态控制流与反编译分析。
* **`AndroidManifest.xml` 与内置 HTML 诱骗资产**：
  * **零无障碍权限面**：未注册 `AccessibilityService`；声明 `BIND_VPN_SERVICE`（`com.netshield.vpn.service.vpn.TunnelService`）与 `REQUEST_INSTALL_PACKAGES`，依赖默认桌面（`ROLE_HOME`）+ 本地 VPN 隧道实现长期驻留与流量接管。
  * **本地离线可渲染 HTML 诱骗资产**：内置 `assets/launcher.html`（印地语/英语婚礼祝福 + 默认桌面引导）与 `assets/play_install.html`（高仿 Google Play 更新界面），结合 `WebView.addJavascriptInterface` 实现网页按钮向原生 `ROLE_HOME` / `VpnService` / 安装意图的桥接。
* **敏感 API 与钓鱼字段静态命中**：
  * 静态命中 `InMemoryDexClassLoader`、`DexClassLoader`、`DevicePolicyManager.resetPassword`、`WebView.addJavascriptInterface`；界面凭据关键字扫描命中 `password`、`login`、`bank`、`cvv`、`credit_card`、`webview`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案未附带独立外部抓取网页链接，样本源自 MalwareBazaar（2026 年 3 月），分析依据本地落盘 APK 逆向提取的 `assets/launcher.html`、`assets/play_install.html`、`strings.xml` 与字节取证数据整理。
* **真实下载样本**：
  * SHA-256：`3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb`
  * 本地样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/NetshieldVPN_WeddingInvitation_3b55697f406c_3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/NetshieldVPN_WeddingInvitation_3b55697f406cca0e.apk`
