# [sample] Android 2026-12 社交婚礼请柬木马 Wedding Invitation（零无障碍多 DEX 内存加载与伪造 Google Play 更新及假证书实样）

* **攻击类型**：高危权限诱导 · 零无障碍两阶段释放器与 WebView 金融凭据钓鱼（借社交软件「婚礼请柬」诱饵侧载，内部弹出高仿 Google Play 更新界面并利用 `InMemoryDexClassLoader` 内存加载载荷及采集银行卡/登录凭据）
* **活跃时间与地区**：`2026-12-02`（首次捕获；签名证书签发于 `2026-12-01`） · 东南亚与南亚高发 · 捕获当日另观测到 `Samir`、`Jisan`、`usdt-1111`、`meow-11` 等 `6` 份完全同构换皮体（无具体受害人数或涉案金额披露）
* **涉事软件与样本**：
  * **伪装应用 / 桌面名**：`Wedding Invitation`（原始文件名 `Safwan.apk`，体积 `1,569,327` 字节；包名 `io.kvhjcp.cxptppme.jjh64`，`targetSdk=34`，`minSdk=26`；同日同构换皮体包括 `Samir`、`Jisan`、`usdt-1111`、`meow-11` 等）
  * **恶意家族**：`WeddingInvite-InMemoryDEX-Dropper`
  * **签名证书主体**：`CN=Adda, OU=Human Kinetics, O=NBC Universal, L=Brownington, ST=Washington, C=SI`（证书 SHA-256：`C7 33 E3 B4 B5 C3 4C B1 9A 27 C6 AF 14 B2 7A EE 12 01 08 20 AF A4 0D C3 30 D6 83 77 2C 91 20 E5`）
  * **外联 URL 特征（已去活）**：`hxxp://instagram…`（截断字符串）
  * **高危权限与关键组件**：`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=1`；原摘要统计 `15` 项权限，本地 `AndroidManifest.xml` 实测共声明 `20` 项权限，含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`BIND_VPN_SERVICE`、`DUMP` 等
  * **样本 SHA-256**：`50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76`
  * **本地样本归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvite-InMemoryDEX-Droppe_50482811406a_50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WeddingInvite-InMemoryDEX-Droppe_50482811406ada83.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp / Telegram 社交投递「婚礼邀请函」诱饵侧载

* **行为序列与强迫交互**：
  1. 攻击者通过 WhatsApp、Telegram 等即时通讯软件向东南亚与南亚地区受害者发送名为 `Safwan.apk` 的文件（桌面显示为 `Wedding Invitation`），将其包装为亲友婚礼邀请函。
  2. 该释放器不申请无障碍服务权限（`a11y=0`），在侧载安装阶段可规避部分仅盯防无障碍权限的终端拦截，诱导受害者顺利完成安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本分析档案显示，攻击者通过 WhatsApp/Telegram 投递名为 `Safwan.apk` 的文件并将其应用名设为 `Wedding Invitation`（婚礼请柬），同时在同日以 `Samir`、`Jisan`、`usdt-1111`、`meow-11` 等名称批量换皮分发（原文未摘录即时通讯聊天框中的具体诱骗文本）。

#### 阶段 2：启动跳转假 Google Play 更新页与「允许安装未知应用」拆盾

* **行为序列与强迫交互**：
  1. 受害者打开 `Wedding Invitation` 后，应用并未展示正常婚礼请柬内容，而是读取内置 `assets/play_install.html` 与 ARSC 资源，在端内伪造一套高仿 Google Play 商店「应用需要更新」弹窗，以更新或补丁组件名义催促用户放行权限。
  2. 结合 `REQUEST_INSTALL_PACKAGES` 权限，此类两阶段释放器引导受害者进入 Android 系统「Install unknown apps（允许安装未知应用）」设置页手动放行来源开关，以进一步释放二阶段核心载荷。
  3. 同时，本样本注册了桌面启动器能力（`Launchers=1`）并携带 `assets/launcher.html`，真机/模拟器实采确认其在系统 `Default home app`（默认主屏幕应用）列表中以 `Wedding Invitation` 身份与 `Pixel Launcher` 并列，具备接管桌面启动器的能力。
* **真实诱骗原话 / 界面文案**：

> **【端内伪造弹窗与资产元素（原文及包内资产实证）】**
> * 安装包 ARSC 资源完整定义了高仿 Google Play 更新弹窗键位（`play_brand_title`、`play_update_title`、`play_update_subtitle`、`play_whats_new_body`），配合 `assets/play_install.html` 逼迫受害者点击「更新组件」（旧档未逐字转录渲染后的具体英文正文）。

![阶段 2 实景（本机实拍）：Android 系统 Default home app 设置页中，Wedding Invitation 与 Pixel Launcher 并列呈现，验证其具备桌面启动器替换能力](../../../../assets/samples/android/50482811406a_emu_step2.png)

![阶段 2 机制参照（本机实拍同类样本 44f9d5c684fb UTG 序列）：展示同序列释放器从伪造 Google Play“Update Available”更新页流转至系统 VPN 连接请求与“Install unknown apps / Allow from this source”开启的典型拆盾路径](../../../../assets/samples/android/44f9d5c684fb_utg_storyboard.png)

#### 阶段 3：纯内存 DEX 脱壳加载与 WebView 凭据/银行卡信息采集

* **行为序列与强迫交互**：
  1. 获得安装/网络等相关授权后，恶意应用调用 `InMemoryDexClassLoader`（`inmemory_dex_loader`）与动态加载器（`dynamic_dex_loader`），在内存中解密并加载隐匿的二阶段功能代码，结合四架构原生库 `libnsk.so` 与多 DEX 结构逃避静态查杀。
  2. DEX 原语同时命中 `webview_js_interface` 与 `device_admin_reset_pwd`（设备管理器重置锁屏密码原语）；本地字节检查在 UI/字符串中命中 `password`、`login`、`credential`、`credit_card`、`cvv`、`bank`、`webview` 等凭据采集要素，表明其具备在应用内通过 WebView 钓鱼页面直接诱导输入账号密码与银行卡 CVV 信息的能力，并可通过 `BIND_VPN_SERVICE` 介入本地网络流量。
* **真实诱骗原话 / 界面文案**：原文未披露 WebView 凭据采集页面的逐字展示文案（仅在二进制静态扫描中命中 `password`、`login`、`credential`、`credit_card`、`cvv`、`bank` 等字段关键字）。

---

### 真实样本静态逆向与代码对抗特征

* **多 DEX 与原生库内存释放结构**：
  * 本地磁盘二进制实测共包含 `dex_count=192` 项 DEX 条目，并配套 4 种 CPU 架构的 `libnsk.so` 原生库，属于典型的内存中动态释放并加载二阶段 DEX 的投放器架构；真实攻击载荷仅在运行时内存解密释放。
  * `assets/` 目录下包含 `play_install.html` 与 `launcher.html` 两个核心诱饵页面资产。
* **DEX 高敏调用原语与 UI 凭据字符串命中**：
  * 静态字节扫描命中 4 项高危原语：`inmemory_dex_loader`、`dynamic_dex_loader`、`device_admin_reset_pwd`、`webview_js_interface`。
  * UI 与凭据关键字命中：`password`、`login`、`credential`、`credit_card`、`cvv`、`bank`、`webview`。
  * `AndroidManifest.xml` 声明 `20` 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`BIND_VPN_SERVICE`、`DUMP` 等。
* **伪造名企 X.509 签名证书对抗**：
  * 证书字段随意拼接知名跨国媒体企业名称：`Common Name: Adda, Organizational Unit: Human Kinetics, Organization: NBC Universal, Locality: Brownington, State/Province: Washington, Country: SI`，签发于 `2026-12-01`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报道（本案为 MalwareBazaar 在野捕获单包实样解析）。
* **真实下载样本**：
  * MalwareBazaar 样本档案：[50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76](https://bazaar.abuse.ch/sample/50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76/)
  * 完整 SHA-256：`50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76`
  * 本地加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvite-InMemoryDEX-Droppe_50482811406a_50482811406ada839ccad052f4a2c3142955d24cf8782e2f25b7ac251b958e76.zip`
  * 本地解包实样：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WeddingInvite-InMemoryDEX-Droppe_50482811406ada83.apk`
