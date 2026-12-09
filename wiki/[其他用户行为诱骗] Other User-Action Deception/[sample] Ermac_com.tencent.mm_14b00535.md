# [sample] ERMAC/Hook 冒用微信包名与 10 大品牌桌面入口窃密木马（`com.tencent.mm` / `14b00535`）

* **攻击类型**：其他用户行为诱骗（静默窃密与包名仿冒） · 盗用微信包名、色情直播社工诱饵、全开启十品牌桌面入口与压缩对抗打包 Android 银行/钱包窃密木马
* **活跃时间与地区**：2024 年 11 月 2 日（MalwareBazaar 捕获时间 `2024-11-02 20:28:47`） · 土耳其语区（以土耳其语色情直播诱饵 `Canlı Show İfşa` 传播，签名证书填报虚构北京主体信息） · 样本文件大小 `2,922,654` 字节，`targetSdk=28`，早期逆向记录涵盖 `16` 项高危行为 API、10 个品牌桌面启动入口及多款主流加密钱包与 Google 账号服务
* **涉事软件与样本**：
  * **恶意家族**：`ERMAC / Hook`（2024-11 变体）
  * **样本元数据**：包名 `com.tencent.mm`（盗用微信官方包名），显示名 `Canlı Show İfşa`，主入口 `com.tencent.mm.retovasewenepo`，`targetSdk=28`，SHA-256 `14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5`
  * **非官方自签证书（逆向记录）**：`CN=Hao Wang, OU=Rhythm, O=Rhythm, L=beijing, ST=beijing, C=china`（SHA-256: `FC:21:1B:D2:36:38:D4:C8...`，有效期 `2024-10-22` 至 `2049-10-16`）
  * **C2 与目标应用（已去活 / 逆向记录）**：C2 `hxxp://154[.]216[.]20[.]57:3434`；目标包涵盖 `com.wallet.crypto.trustapp`（Trust Wallet）、`com.bitcoin.mwallet`、`com.mycelium.wallet`、`com.samourai.wallet`、`org.telegram.messenger`、`com.k7computing.android.security`；目标账号端点涵盖 `accounts.google.com/_/signin/challenge`、`passwords.google.com`、`pay.google.com`
  * **三大特权服务与全开启桌面入口（逆向记录）**：`AccessibilityService`（`label="Canlı Show İfşa"`）、`DeviceAdminReceiver`（`com.kapotewovefokuge...lure`，单空格 `label=" "`）、`NotificationListenerService`；10 个同时设为 `enabled="true"` 的启动入口分别为 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/ERMAC_Hook_14b005352c07_14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/ERMAC_Hook_14b005352c07490b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：色情直播诱饵侧载与微信包名伪装

* **行为序列与强迫交互**：
  1. 攻击者以土耳其语色情直播隐私泄露诱饵 `Canlı Show İfşa` 诱导用户侧载安装恶意 APK。
  2. 样本盗用国民级应用微信的包名 `com.tencent.mm`（主入口为 `com.tencent.mm.retovasewenepo`），企图绕过基于包名白名单的粗放检测；其自签证书却填报虚构的北京主体信息（`CN=Hao Wang, O=Rhythm, L=beijing, C=china`），与腾讯官方签名完全不符。
  3. 不同于常规将伪装图标设为休眠状态的做法，逆向记录显示该样本在 `AndroidManifest.xml` 中将 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram` 共 10 个知名品牌 `launcher_activity` 同时设为 `enabled="true"`。
* **真实诱骗原话 / 界面文案**：

> **【样本应用名称与无障碍服务显示标签】**
> * `"Canlı Show İfşa"`（土耳其语，意为“直播隐私泄露视频”）
>
> **【同时启用的 10 个主流应用桌面启动图标名称】**
> * `"Facebook"` / `"Google Play"` / `"Gmail"` / `"Contacts"` / `"WhatsApp"` / `"Youtube"` / `"Chrome"` / `"Instagram"` / `"TikTok"` / `"Telegram"`

#### 阶段 2：无障碍诱导与单空格隐身设备管理器自授防卸载

* **行为序列与强迫交互**：
  1. 样本诱导用户为名为 `Canlı Show İfşa` 的 `AccessibilityService` 开启无障碍权限。
  2. 获权后，样本通过 `ActivityAdmin activateDeviceAdmin` 自动激活设备管理器（`DeviceAdminReceiver` 类名 `com.kapotewovefokuge...lure`），并将其显示标签设为单空格 `" "` 实现视觉隐身以抵抗用户卸载。
  3. 同步夺取默认短信角色（`role_sms_default` / `default_sms_change`）、通知监听权限（`NotificationListenerService` / `notif_listener_jump`）以及剪贴板读写权限（`READ_CLIPS` / `WRITE_CLIPS`）。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器隐身标签（`DeviceAdminReceiver`）】**
> * `" "`（单空格不可见字符）

#### 阶段 3：多通道凭据、助记词与双因子认证收割（逆向记录及静态核验边界）

* **行为序列与强迫交互**：
  1. 早期逆向记录表明样本在运行期集成了四类并行窃密机制：
     - **高危覆盖与 WebView 劫持**：利用 `TYPE_ACCESSIBILITY_OVERLAY` 与 `webview_js_interface` 针对 Google 登录挑战页（`accounts.google.com/_/signin/challenge`）、`passwords.google.com`、`pay.google.com` 及本地金融应用实施交互劫持；
     - **加密钱包与社交应用靶向刮取**：监测 `com.wallet.crypto.trustapp`、`com.bitcoin.mwallet`、`com.mycelium.wallet`、`com.samourai.wallet` 及 `org.telegram.messenger` 前台状态，窃取 12/24 词助记词，并包含针对安全软件 `com.k7computing.android.security` 的对抗逻辑；
     - **隐藏虚拟屏与实时远控**：调用 `MediaProjection`（`mediaprojection_capture`）与 `VirtualDisplay`（`virtual_display`）及 `VpnService`（`vpn_service_prepare`）建立后台隐蔽操作通路，配合 `keyguard_pin_check`、`device_admin_lock` 与 `a11y_dispatch_gesture` 实施远控与转账；
     - **USSD 呼叫转移与短信拦截**：利用 `call_forwarding_ussd` 与默认短信劫持拦截语音和短信双因子验证码，回传至 `hxxp://154[.]216[.]20[.]57:3434`。
  2. **静态核验边界说明**：在后续标准化离线字节核验中，因 APK 采用了非标准 ZIP 压缩方式导致标准自动化解包器报错 `"That compression method is not supported"`，本地静态包内亦未检出明文 HTML 覆盖层文件（`html_assets` 与 `cert_files` 在自动化解析器下为空）。因此上述覆盖层与 16 项全栈窃密 API 逻辑属于早期逆向档案记录，受打包格式对抗限制尚待动态沙箱进一步实证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **抗解析打包特征（Parser-Evasive Packaging）**：APK 体积为 `2,922,654` 字节，ZIP 容器内共包含 400 个条目，仅含单一 `classes.dex`。由于部分条目采用了非常规压缩方法，标准 ZIP/APK 自动化解析器会触发 `"That compression method is not supported"` 报错而中断，导致自动化静态管道无法直接抽出明文 DEX 指令、`so` 或证书资源。
* **早期逆向命中 16 项高危 API 列表**：
  * 无障碍控制与覆盖：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`
  * 屏幕捕获与通道代理：`mediaprojection_capture`、`virtual_display`、`vpn_service_prepare`
  * 通信与锁屏/系统权限夺取：`call_forwarding_ussd`、`default_sms_change`、`role_sms_default`、`device_admin_lock`、`keyguard_pin_check`、`notif_listener_jump`、`webview_js_interface`
  * 剪贴板操作指令：`READ_CLIPS`、`WRITE_CLIPS`
* **包名与标签伪装特征**：包名复用微信官方 ID `com.tencent.mm`，而签发者为非腾讯自签证书；同时将 10 个主流应用入口在 Manifest 中全部设为 `enabled="true"`，并将 `DeviceAdminReceiver` 标签置为空格 `" "`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于 MalwareBazaar 捕获样本及本地静态与逆向分析档案整理）
* **真实下载样本**：
  * **样本来源与 SHA-256**：MalwareBazaar（捕获时间 `2024-11-02 20:28:47`） · `14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/ERMAC_Hook_14b005352c07_14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/ERMAC_Hook_14b005352c07490b.apk`
  * **关联归档文件**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\14b005352c07490b\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\14b005352c07490b\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip`（归档解压密码 `infected`）
