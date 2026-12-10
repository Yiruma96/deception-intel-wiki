# [事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包

* **攻击类型**：恶意软件即服务（MaaS）Android 远控木马（RAT）· 高危权限诱导（假流媒体/矿机/政务钓鱼侧载 + 无障碍服务自动赋权 + 锁屏凭据窃取与手势解锁 + 黑屏/WebView 覆盖层注入盗刷）
* **活跃时间与地区**：2024 年 12 月（前身 SpySolr 活跃）至 2026 年 5 月（Cyble 于 2025 年 2 月首次完整披露，ESET 于 2026 年 5 月追踪披露） · 活跃于土耳其、巴西、阿根廷等拉美地区并波及全球；Cyble 在 2025 年 1 月底至 2 月初约两周内即发现约 15 个 `BT-v2.5` 变体样本，ESET 累计公开 36 个关联样本 SHA-256、21 个关联 IP 及 C2 域名；作者在 Telegram 以 `$5,000` 一次性终身授权外加 `$300/月` 更新支持费兜售 APK 生成器（2026 年 1 月曾有暗网论坛声称免费流出相关文件）
* **涉事软件与样本**：
  * 恶意家族：`BTMOB RAT`（演化自 `SpySolr`，后者基于 `EVLF` 开发的 `Crax RAT`；ESET 检出名包括 `MSIL/BtmobRat`、`Android/Spy.Agent.EED`、`Android/Spy.Agent.EIJ`、`Android/Spy.Agent.EIK`、`Android/Spy.Spysolr.A`、`Android/TrojanDropper.Agent.NES` 等）
  * 伪装应用与平台：仿冒土耳其流媒体平台 `iNat TV`（样本 `lnat-tv-pro.apk`）、虚假加密货币挖矿平台、仿冒 Google Play 假应用商店、冒充阿根廷税务与海关机构的应用；本地实样伪装包括 `Cine TV`（`net.logic.manager`）、同形字伪装 `'сіⲛе тѵ'`（劫持包名 `com.cleanmaster.mguard`）、葡语航班提醒 `alerta de voos`（`com.iit.nonfinding`，插入 217 个零宽字符）以及冒充系统通知中心 `Notificações`（`com.infoworks.notificationhub`）
  * 钓鱼域名与 C2：`hxxps://tvipguncelpro[.]com/`（`/protv/`）、`hxxp://server[.]yaarsa.com/con`、`hxxp://78[.]135.93.123/yaarsa/private/yarsap_80541.php`、`hxxp://78[.]135.93.123:8080`、`hxxps://spysolr[.]com/private/SpySolr_80541.php`、`arbsniper.com`、`t.me/BT_MOB/8`
  * 核心样本哈希：
    * Cyble 报告实样（`lnat-tv-pro.apk`）：`13341c5171c34d846f6d0859e8c45d8a898eb332da41ab62bcae7519368d2248`、`8dbfcf6b67ee6c5821564bf4228099beaf5f40e4a87118cbb1e52d8f01312f40` 等
    * 本地实样 1（`alerta de voos` / `com.iit.nonfinding`）：SHA-256 `c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c7944bdac5ce_c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c7944bdac5ce3255.apk`）
    * 本地实样 2（`Cine TV` / `net.logic.manager`）：SHA-256 `bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_bbc1809a1928_bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_bbc1809a19283824.apk`）
    * 本地实样 3（`сіⲛе тѵ` Dropper / `com.cleanmaster.mguard`）：SHA-256 `658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_658892301a5c_658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_658892301a5cb773.apk`）
    * 本地实样 4（`Notificações` / `com.infoworks.notificationhub`）：SHA-256 `2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_2320b50f4084_2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_2320b50f40847173.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼站点、假应用商店与区域定制诱饵引流下载

* **行为序列与强迫交互**：
  1. 攻击者通过 BTMOB 配套的无代码 APK 生成器快速定制针对不同国家的社会工程诱饵，利用电子邮件、短信、社交平台及定向广告向受害者推送钓鱼链接。
  2. 在土耳其攻击活动中（2025 年 1 月 31 日由 Cyble 捕获），钓鱼站点 `hxxps://tvipguncelpro[.]com/protv/` 仿冒土耳其热门流媒体平台 **iNat TV**，以免费观看全网体育赛事（界面展示 `beIN Sports 1/2/3` 频道列表）为噱头诱导用户点击下载按钮侧载 `lnat-tv-pro.apk`。
  3. 在拉美及其他地区活动中，攻击者还将受害者引导至高仿 Google Play 的假应用商店、虚假加密货币挖矿平台，或直接冒充阿根廷税务与海关机构（ESET 引述安全研究员发现），以及利用 `Cine TV`、`alerta de voos`（葡语航班提醒）和 `Notificações`（葡语系统通知中心）诱骗下载安装。
* **真实诱骗原话 / 界面文案**：

> **【土耳其流媒体钓鱼页 `tvipguncelpro.com/protv/` 界面原文】**
> * `"Tüm Maçları Ve Yayınları Ücretsiz İzleyin"`（免费观看所有比赛和直播）
> * `"Ücretsiz İnat Tv ile Binlerce Yayın Ve Maç Elinizin Altında Sınırsız Eğlencenin Keyfini Çıkarın"`（借助免费 İnat Tv，数千个频道与赛事尽在掌握，尽享无限娱乐）
> * 下载按钮：`"İnat TV PRO İNDİR"` / `"İNAT TV PRO TIKLA İNDİR"`（下载 İnat TV PRO / 点击下载 İnat TV PRO）
>
> **【MaaS 商业推广频道（SpySolr Telegram）原话】**
> * `"BTMOB V2 COMING SOON - Hello Everyone, As you all know, I announced a new project recently, and I managed to complete BTMOB in just one month."`（BTMOB V2 即将发布——大家好，正如各位所知，我近期宣布了一个新项目，并在短短一个月内完成了 BTMOB。）

![阶段 1 实景（报告原图）：仿冒土耳其流媒体 iNat TV 的钓鱼分发页面（tvipguncelpro.com/protv/）](../../../../assets/report_screenshots/p1_perm/cyble-com-27061cac0a_232181ed.png)

![阶段 1 实景（报告原图）：SpySolr Telegram 频道发布 BTMOB RAT 远控面板与售卖公告](../../../../assets/report_screenshots/p1_perm/cyble-com-27061cac0a_7a4bfc8a.png)

#### 阶段 2：安装后权限引导、两阶段释放器绕过受限设置与系统伪装

* **行为序列与强迫交互**：
  1. 在面向 Android 13–15 的规避变体中（如本地实样 `com.cleanmaster.mguard`，`targetSdk=35`），一阶段释放器先劫持知名清理软件包名并采用同形字 `'сіⲛе тѵ'` 混淆显示名称，在清单层仅声明极少权限且完全隐藏无障碍服务，专门利用 `REQUEST_INSTALL_PACKAGES` 结合 `PackageInstaller.Session` 诱导用户放行「允许安装未知应用」后投放携带无障碍服务的二阶段载荷，借此绕过 Android 受限设置保护。
  2. 在葡语 `Notificações`（`com.infoworks.notificationhub`）与 `alerta de voos`（`com.iit.nonfinding`）等实样中，恶意应用冒用系统通知中心名称或常规工具身份申请文件存储、通知权限等常规权限，降低受害者对后续高危授权的警惕。
* **真实诱骗原话 / 界面文案**：

> **【本地实样运行期系统权限弹窗文案】**
> * `"Allow alerta de voos to access photos, media, and files on your device?"`（允许 alerta de voos 访问您设备上的照片、媒体内容和文件吗？——`com.iit.nonfinding` 实机弹出）
> * 系统伪装标识：`"Notificações"` / `"update"`（冒充系统通知中心分类设置界面——`com.infoworks.notificationhub` 实机截图）

![阶段 2 实景（本机实拍）：BTMob 伪装航班提醒 alerta de voos 请求存储权限弹窗（c7944bdac5ce）](../../../../assets/samples/android/c7944bdac5ce_emu_step1.png)

![阶段 2 实景（本机实拍）：BTMobRat 冒充系统 Notificações（通知中心）设置页实景（2320b50f4084）](../../../../assets/samples/android/2320b50f4084_emu_step1.png)

#### 阶段 3：应用内强迫诱导开启无障碍服务并自动授予连环高危权限

* **行为序列与强迫交互**：
  1. 恶意载荷安装启动后，立即在应用内弹出引导界面，敦促受害者进入系统设置开启 Android 无障碍服务（Accessibility Service）。
  2. 一旦受害者手动启用无障碍服务，BTMOB RAT 随即滥用无障碍自动点击能力，在无需用户额外交互的情况下自动为自身授予其余高危系统权限（包括录屏 `MediaProjection`、悬浮窗 `SYSTEM_ALERT_WINDOW`、读取短信与联系人、后台自启及电池优化白名单等），并监听 `BOOT_COMPLETED` 实现开机自启持久化。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Cyble & ESET 技术报告披露）】**
> * 安装启动后立即展示专门引导界面，催促并诱导用户启用 Android 无障碍服务；一旦用户打开无障碍开关，木马即自动为自身授予后续全部高危系统权限，并可抑制或隐藏应用桌面图标以掩盖存在。

#### 阶段 4：WebSocket 实时控屏、锁屏窃密自动解锁、黑屏遮罩与 WebView 覆盖层盗刷

* **行为序列与强迫交互**：
  1. 获权后，木马首先连接 HTTP 注册接口并建立 WebSocket 通道（`hxxp://server[.]yaarsa.com/con` 或 `hxxp://78[.]135.93.123:8080`），上报设备型号、壁纸 Base64、网络、电量、SIM 卡状态以及已安装应用与访问链接记录。
  2. 攻击者通过 C2 下发 16 类远控指令（如 `optns`、`screen`、`ject`、`brows`、`lock`、`mic`、`clip`、`wrk` 等）：
     * **锁屏解锁**：通过 `LockActivity` 提前提取存储于 `mob_lck` 的密码/图案/PIN 码；下发 `screen -> L` 指令后，若设备为密码锁屏则调用 `ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE` 自动填入密码，若为图案或 PIN 锁屏则调用 `dispatchGesture` API 模拟滑动或点击九宫格键盘远程解锁设备。
     * **黑屏隐蔽操作**：开启 `MediaProjection` 实时屏幕共享后，通过 `screen -> block` 指令在受害者屏幕上显示黑屏遮罩（或如本地实样 `2320b50f` 调用 `screen_brightness_zero` 将屏幕亮度归零并配合 `virtual_display`），彻底掩盖后台点击与盗刷操作。
     * **覆盖层注入与浏览器窃密**：通过 `upload` 指令将注入 ZIP 包下载解压至 `/protected` 目录；无障碍服务持续监听前台运行应用包名，一旦匹配目标网银或加密钱包应用，即启动 `WebInjector.class` 在 WebView 中加载仿冒 HTML 登录页面窃取账号凭据；同时利用 `brows` 指令在 WebView 中加载 URL 并注入 JavaScript 自动收集表单输入并回传 C2。
* **真实诱骗原话 / 界面文案**：

> **【C2 远控指令与服务端交互原话（Cyble 协议逆向披露）】**
> * 客户端上线注册 JSON 关键字段：`{"type":"add","phone_name":"30ocak inattv","android_version":"Pie ","model":"Pixel",...,"BTVR":"BT-v2.5"}`
> * 核心下发指令集：`optns` / `fetch` / `brows` / `lock` / `ject` / `file` / `clip` / `chat`（弹出带编辑框的消息窗口采集受害者回复并回传）/ `wrk` / `srh` / `mic` / `add` / `bc`（弹出告警窗或系统通知展示服务器消息）/ `upload` / `screen` / `scread`

![阶段 4 实景（报告原图）：BTMOB RAT 向 server.yaarsa.com/con 上报设备信息与 BT-v2.5 标识的 WebSocket 请求体](../../../../assets/report_screenshots/p1_perm/cyble-com-27061cac0a_c83a683d.png)

---

### 真实样本静态逆向与代码对抗特征

* **WebSocket 协议架构与核心类结构（Cyble 报告逆向）**：
  * 客户端通过 `pid`（设备 ID）、`idf`（BotID）、`subc`（连接类型，如 `join` / `msg`）及 `msg` 字段与 C2 通信，处理 `proxy`、`stop`、`join`、`com`、`connected`、`Unauthorized access` 六类会话状态，并将 `optns` 与 `lock` 参数持久化至 SharedPreferences（如 `mob_lck`）。
  * 远程解锁与输入注入分别依赖 `LockActivity`、`ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE` 以及 `AccessibilityService.dispatchGesture`；网页覆盖层劫持由 `WebInjector.class` 驱动，动态匹配前台应用包名并加载 `/protected/<jctid>` 目录中的钓鱼 HTML 资产。
* **本地实样多维度抗静态检测演变特征**：
  * **Zero-Width 字符与清单加密对抗**（`com.iit.nonfinding` / `c7944bdac5ce`）：在仅 14 个可见字符的葡语应用名 `alerta de voos` 中穿插 **217 个零宽字符**（`U+200B`/`U+200C`）干扰基于字符串匹配的检测；同时在压缩层对 `AndroidManifest.xml` 施加密码加密标记阻止静态解析，并携带双架构原生库 `libpalliatively.so`（`arm64-v8a` / `armeabi-v7a`）与 `14,557,807` 字节单 DEX。
  * **同形字与极简无障碍释放器**（`com.cleanmaster.mguard` / `658892301a5c`，`targetSdk=35`）：桌面应用名混用西里尔字母与科普特字母 `'сіⲛе тѵ'`（U+2C9B）视觉仿冒 `Cine TV`，并盗用知名清理软件包名；磁盘内 `classes.dex` 仅 `5,156` 字节（APK 膨胀至约 `17.5 MB`），签名证书为 `META-INF/TESTKEY.RSA`（`CN=Android`），清单仅含 7 项权限（含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`），静态无无障碍声明，通过 `InMemoryDexClassLoader` 与安装会话投递二阶段载荷。
  * **假流媒体膨胀伪装 + VPN 域名阻断 + 内存 DEX 加载**（`net.logic.manager` / `bbc1809a1928`，`targetSdk=34`）：内部填充 `license_x264.txt`、`license_x265.txt`、`license_libvidstab.txt` 等 20 份音视频开源许可文件将包体膨胀至 `9.60 MB`，内嵌 9 份 HTML/JS 资产，磁盘仅保留 `5,156` 字节引导 DEX，Manifest 声明 21 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CAMERA`）、随机名无障碍服务 `net.logic.manager.tangentghbrhibhgopr` 与 `DomainBlockerVpnService`。
  * **全栈黑屏远控与系统通知冒名**（`com.infoworks.notificationhub` / `2320b50f4084`，`targetSdk=34`）：冒充系统 `Notificações`，使用 `CN=Android Debug` 调试证书签名，含 5 个未加壳 DEX（共 `4,382,864` 字节）及 1 份 HTML/JS 资产；随机名无障碍服务为 `com.infoworks.notificationhub.xtvrfkprasrpqlibl`，DEX 完整包含 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`virtual_display` 与 `webview_js_interface` 全部 10 项控屏接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble: BTMOB RAT: Newly Discovered Android Malware Spreading via Phishing Sites](https://cyble.com/blog/btmob-rat-newly-discovered-android-malware)
  * [ESET: BTMOB: A stealthy RAT burrowing deep into Android devices](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/btmob-stealthy-rat-burrowing-deep-android-devices)
* **真实下载样本**：
  * **样本 1（BTMob / `com.iit.nonfinding`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_c7944bdac5ce_c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_c7944bdac5ce3255.apk`
  * **样本 2（BTMob / `net.logic.manager`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMob_bbc1809a1928_bbc1809a19283824f219f96bc237acd03d22aba54aba4db308127619577827a0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMob_bbc1809a19283824.apk`
  * **样本 3（BTMobRat / `com.cleanmaster.mguard`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_658892301a5c_658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_658892301a5cb773.apk`
  * **样本 4（BTMobRat / `com.infoworks.notificationhub`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BTMobRat_2320b50f4084_2320b50f408471735ed7a5f4b186c406daabd40e9a10f5d7db91b40855478127.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BTMobRat_2320b50f40847173.apk`
