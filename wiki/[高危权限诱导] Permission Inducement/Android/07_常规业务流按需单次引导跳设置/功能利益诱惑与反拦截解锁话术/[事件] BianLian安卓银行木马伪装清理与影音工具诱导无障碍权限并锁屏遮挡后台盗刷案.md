# [事件] BianLian安卓银行木马伪装清理与影音工具诱导无障碍权限并锁屏遮挡后台盗刷案

* **攻击类型**：高危权限诱导 · 伪装实用/影音与银行应用上架商店及侧载，诱导开启 Android 无障碍服务、隐藏图标、伪造系统恢复锁屏遮罩并叠加网银/Photo TAN 覆盖层窃密
* **活跃时间与地区**：2018 年 7 月起活跃（2018-10 披露早期 Google Play 释放器向全功能木马演进；2022-04 披露在欧洲针对移动银行及 Photo TAN 的僵尸网络多起并行活动） · 土耳其、德国、奥地利及全球多地 · 2022 年初起同期监控到至少 3 起独立行动；2018 年其释放的 Anubis 木马已致全球数千名 Android 用户受损、波及超 300 款应用；共披露 12 个恶意样本 SHA-256 及 36 个以上目标银行/加密交易所/厂商锁屏组件包名
* **涉事软件与样本**：
  * **恶意家族**：`BianLian`（又名 `Hydra`；检出名 `Android/BianLian.10484!tr`、`Android/Agent.FRJ!tr`），早期关联投放 `Anubis` 银行木马
  * **伪装应用与包名**：视频播放器、Google Play 应用、手机银行应用；2018 年 Google Play 伪装应用含 `Canlı Döviz Takip & Çevir` (`com.ganatolii.android.apps`)、`Döviz ve Altın Kurları` (`com.yktop.android.apps`)、`Google Protect (Services) / Wechselkurse in Echtzet` (`com.antonsilin.android.apps`)、`Dövizmerkezi` (`com.neliseev.android.app`)、`Gucci Outlet & Sale` (`com.onid.gucciapp.android`)、`Währungsrechner` (`com.belovtimam.creative.studio`)、`PhoneCleaner App` (`com.marin.adackova.cleaner`)、`Device Cleaner` (`com.cvetk.cleaner.android`)、`Currency Rates` (`com.brianwillis.devteam.android`)、`Rates App` (`com.link.devsteams.android`)、`Crypto Rates LiveApp` (`com.rcrypt.panov.dev.android`)
  * **C2 与基础设施**：`hxxp://loa5ta2rso7xahp7lubajje6txt366hr3ovjgthzmdy7gav23xdqwnid[.]onion/api/mirrors`、`hxxp://zhgggga[.]in`；Firebase Cloud Messaging (FCM) / GCM 推送及 `http://ip-api.com/json` 环境探测
  * **高危权限**：`Accessibility Services`（无障碍服务）、短信收发与拦截、电话拨打与 USSD 执行、系统推送与前台覆盖层弹窗
  * **样本 SHA-256 哈希**：
    * 2022 年欧洲银行/Photo TAN 样本：`a3b826de0c445f0924c50939494a26b0d99ef3ccac80faacca98673625656278`
    * 2018 年全功能启用变种 (`Döviz ve Altın Kurları`)：`4cc68830a108b03171c01e0b0f42d5257982c51f3e39bbe7a3b712a7e4baa256`
    * 2018 年其余 10 个关联样本：`b2398fea148fbcab0beb8072abf47114f7dbbccd589f88ace6e33e2935d1c582`、`f877c8e7d0e4efc2e583ecf0fcfe6e2470c23adf61f65b88e38042534ed77ddf`、`1096915523dbf1aa5b4b9269da5b6a3567d257d62b0bd6328c369c27d6ef6e76`、`3059e9ba1a6d2b17b40ad03ea507c3eddd3ea4fb2a45983a6763de9cff8ae8c4`、`0d0fc1ed4798e6c85ab7d693cc980f252d9b30d6d5acbbcab2e99bf7977f3c02`、`a39b93b5e51521541de8df6f8965247ca7fbe628cae4a9e4cbf54cec508296a5`、`c61da78ce2caf452196bdfc7d1e8f69a8b8ffc2ff316e4eb78ad92231f719d36`、`a8aaf028e6e17886b22381a5a94d5a34c8e6848227b31edfa2855a603ba797ce`、`a6e1b96156c8e2e3998af1c2a693a06f26d99eb6d2f7255abc7b34171ea8edc4`、`54db80da9b3b9137f61d3e844686ee1a675eb1d6dae9b0366cad5300c2767da3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装实用/影音应用与延迟激活渗透

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为市场刚需的清理工具（`PhoneCleaner App`、`Device Cleaner`）、货币汇率计算器、折扣购物应用或视频播放器、Google Play 服务与移动银行应用；在 Google Play 变体中甚至使用商店图标/名称与桌面实际展示图标/名称不一致的手法，并保留真实可用功能与高评分以延长留存。
  2. 样本内嵌激活日期（`unlockDate`）并在上线前查询 `http://ip-api.com/json`，若检测到 `countryCode` 为 `"US"` 且 `org` 为 `"Google"` 则静默蛰伏，不触发 C2 通信，从而绕过平台安全审核。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录伪装应用名如 `Google Protect (Services) / Wechselkurse in Echtzet`、`PhoneCleaner App`、`Device Cleaner` 等）。

#### 阶段 2：诱导手动开启无障碍服务与图标隐藏

* **行为序列与强迫交互**：
  1. 恶意视频播放器或工具应用安装完成后，弹出提示要求受害者前往系统设置激活「无障碍服务（Accessibility Services）」。
  2. 一旦受害者手动授予无障碍权限，应用立即从桌面及应用列表中消失，令受害者误以为软件崩溃或无法启动；实际上木马已在后台驻留，接入 C2 服务器并上报已安装应用列表，或直接接收指令释放下载 Anubis 等二阶段载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装后弹出提示，要求受害者为该应用激活无障碍服务（Accessibility Services），并声称这是应用 `"work correctly"`（“正常工作”）所必需的权限。

#### 阶段 3：伪造系统恢复锁屏遮罩与厂商 PIN/网银覆盖窃密

* **行为序列与强迫交互**：
  1. **系统恢复假锁屏遮挡（Locker 模块）**：当后台需要发起电话拨号或静默操作时，木马调用全屏伪装锁屏界面阻止用户触摸与查看屏幕，按系统区域语言动态展示英文或土耳其语「Android 系统损坏文件恢复」警告，要求用户切勿关机或等待重启。
  2. **网银与双因素认证覆盖层（Injects 模块）**：木马监听受害者打开的目标银行、加密货币交易所（如 `com.binance.dev`、`com.btcturk`）或欧洲银行 Photo TAN 应用（如 `Com.db.pbc.phototan.db`、`Com.commerzbank.photoTAN`）以及三星/华为系统锁屏 PIN 组件（`samsung.settings.pas`、`huawei.settings.pin`），随即从 C2 拉取或从加密资产解包对应高仿 HTML 登录页叠加在真实应用上方。
  3. **持续截屏与手势代操**：后台利用已获批的无障碍权限捕获交互手势、自动点击表单并定期截取屏幕画面，同步将受害者输入的网银账号、密码与锁屏 PIN 回传至 C2。
* **真实诱骗原话 / 界面文案**：

> **【英文假冒系统恢复锁屏界面文案】**
> * `"Android system corrupted files recovery <3e>\nKernel version 2.1.0.3\nDO NOT TURN THE SYSTEM OFF"`（“Android 系统损坏文件恢复 <3e> / 内核版本 2.1.0.3 / 请勿关闭系统”）
> * `"SYSTEM STATUS: Official\nKNOX KERNEL STATUS: 0x8\nSYSTEM VOID: 0x8\nSTORAGE STATUS: Protected\nBATTERY STATUS: Good"`（“系统状态：官方 / KNOX 内核状态：0x8 / 系统作废标记：0x8 / 存储状态：受保护 / 电池状态：良好”）
> * `"All data successfully restored.\nPlease reboot your device"`（“所有数据已成功恢复。/ 请重启您的设备”）
>
> **【土耳其语假冒系统恢复锁屏界面文案】**
> * `"Android Sistemi bozuk dosyaları kurtarma <3e>\nKernel version 2.1.0.3\nTELEFONU KAPATMAYIN"`（“Android 系统损坏文件恢复 <3e> / 内核版本 2.1.0.3 / 请勿关闭手机”）
> * `"SİSTEM DURUMU: Resmi\nKNOX KERNEL STATUS: 0x8\nSİSTEM KODU: 0x8\nDEPOLAMA DURUMU: Korumalı\nPİL DURUMU: İyi"`（“系统状态：官方 / KNOX 内核状态：0x8 / 系统代码：0x8 / 存储状态：受保护 / 电池状态：良好”）
> * `"TÜM VERİLER BAŞARIYLA GERİ YÜKLENDİ.\nLÜTFEN CİHAZINIZI YENİDEN BAŞLATIN."`（“所有数据已成功恢复。/ 请重启您的设备。”）
>
> **【测试中观测到的 Photo TAN 注入占位页文本】**
> * `"This is the message!"`（“这是一条消息！”）

#### 阶段 4：短信/OTP 截获、USSD 操控与无交互表单提交盗刷

* **行为序列与强迫交互**：
  1. 借助短信模块（`TextComponent`）窃取收到的短信 OTP 验证码并回传至 C2 接口（`device/sms`），同时可按攻击者指令向任意号码发送短信以滥用短信银行或订购付费服务。
  2. 通过 USSD 与通话模块（`UssdComponent`）在后台拨打指定号码或执行 USSD 代码（例如查询 SIM 卡余额）。
  3. 结合窃取的网银凭证、锁屏 PIN、短信验证码以及开发中的 Photo TAN 矩阵验证拦截能力，利用无障碍权限无需用户交互即可自动校验并提交转账表单完成资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段动态加载与反分析机制**：早期变体将加密 DEX 载荷存放于 `assets` 目录，运行后经 `DexClassLoader` 解密加载；通过 `SdkProperties` 预置 `unlockDate`、`baseUrl` 与 `components` 配置开关，并借助 `http://ip-api.com/json` 过滤 Google 美国分析网段。
* **核心组件架构（`getComponents`）**：包含 `InstallsComponent`（下载安装外部 APK 并隐藏图标）、`TextComponent`（基于 FCM `"sms"` 指令与 `SmsManager` 收发/外传短信）、`UssdComponent`（通过 `Intent("android.intent.action.CALL")` 发起 USSD 调用）、`LockerComponent`（内置 `Const` 双语恢复界面文案锁屏遮罩）、`InjComponentBuilderImpl`（监听 FCM `"notification"` 与 `"request_credentials"` 指令，依托 `AndroidProcesses` 探测前台应用并在早期版本从加密 ZIP 资产加载覆盖层；2022 僵尸网络版本则改为从 C2 动态拉取最新 HTML 与图片注入）以及 `CountryCodeComponent`。
* **欧洲银行及 Photo TAN 目标清单（2022 Fortinet 报告）**：针对奥地利与德国 12 个金融/验证包名（`At.aerztebank.aerztebankmobile`、`At.bank99.meine.meine`、`At.ing.diba.client.onlinebanking`、`At.volksbank.volksbankmobile`、`Com.bankaustria.android.olb`、`Com.bawagpsk.bawagpsk`、`Com.commerzbank.photoTAN`、`Com.db.pbc.phototan.db`、`Com.db.pwcc.dbmobile`、`Com.easybank.easybank`、`De.comdirect.app`、`Mobile.santander.de.smartsign`）及 2 个厂商锁屏 PIN 组件（`samsung.settings.pas`、`huawei.settings.pin`）。
* **土耳其银行与加密货币覆盖目标（2018 ThreatFabric 报告）**：覆盖 `com.binance.dev`、`com.btcturk`、`com.akbank.android.apps.akbank_direkt`、`com.finansbank.mobile.cepsube`、`com.garanti.cepsubesi`、`com.htsu.hsbcpersonalbanking`、`com.ingbanktr.ingmobil`、`com.kuveytturk.mobil`、`com.magiclick.odeabank`、`com.pozitron.albarakaturk`、`com.pozitron.vakifbank`、`com.pozitron.iscep`、`com.teb`、`com.tmob.denizbank`、`com.vakifbank.mobile`、`com.ykb.android`、`finansbank.enpara`、`tr.com.sekerbilisim.mbank`、`com.ziraat.ziraatmobil`、`com.tmobtech.halkbank` 等 24 项包名条目。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fortinet FortiGuard Labs: Android/Bianlian Botnet Trying to Bypass Photo TAN Used for Mobile Banking](https://www.fortinet.com/blog/threat-research/android-bianlian-botnet-mobile-banking)
  * [ThreatFabric: BianLian - from rags to riches, the malware dropper that had a dream](https://www.threatfabric.com/blogs/bianlian_from_rags_to_riches_the_malware_dropper_that_had_a_dream)
* 本地真实样本总库归档（SHA-256 `a3b826de0c445f0924c50939494a26b0d99ef3ccac80faacca98673625656278`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_a3b826de0c445f0924c50939494a26b0d99ef3ccac80faacca98673625656278.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS
