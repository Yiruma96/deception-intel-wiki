# [事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层

* **攻击类型**：高危权限诱导 · 官方应用商店/侧载伪装投递、运动传感器逃逸与无障碍服务滥用（覆盖层钓鱼 + 击键记录 + 短信劫持）
* **活跃时间与地区**：2016 年源码初现（2018–2019 年及 2021 年大规模变种活跃，在野变种延续至 2025 年）· 全球 93 个国家与地区（含欧洲、土耳其、法国、意大利及亚洲等）· 2019 年变种波及 377 款金融应用变体（`BatterySaverMobi` 单款上架期间累计超 5,000 次下载、73 条评分达 4.5 星）；2021 年法国变种扩充至针对 394 款金融、银行卡与加密钱包应用
* **涉事软件与样本**：
  * 恶意家族：`Anubis`（`ANDROIDOS_ANUBISDROPPER` / `Anubis II` / `Anubis 2.5`）
  * 公开报告伪装应用与包名：`Currency Converter`（开发者 `CurrencyConve`）、`BatterySaverMobi`（v3.0，1.2 MB）、`Orange Service`（包名 `fr.orange.serviceapp`，仿冒法国电信应用 `Orange et Moi France`，恶意模块释放为 `FR.apk`）
  * 公开报告 C2 与关联网络：`aserogeege.space`（及同 IP `47.254.26.2` 关联 18 个恶意域名）、`https://quickbitrade[.]com`（经 Cloudflare 中转）；报告 SHA-1：`b012eb5538ad1d56c5bdf9fe9562791a163dffa4`、`bc87c9fffcdac4eea1b84c62842ce1138fd90ed6`、`7e025e21d445be9b6b12a9181ada4bab3db5819c`、`e29c814c2527ebbac11398877beea2bc75b58ffd`、`16fc9bc96f58ba35a04ade2d961b0108d135caa5`
  * 高危权限与接口：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`READ/RECEIVE/SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * 本地关联在野样本（`样本总库_All_Samples`）：
    1. 土耳其汇率投放器 `Currency Converter`（`com.finanscepte.dovizceviricimiz`，`2025-04-21`）｜SHA-256：`7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa7671_7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip`；`.../payloads/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa76710a4d.apk`）
    2. `Android Update` 隐写变种（`com.kcyhit.tjdedz`，`2024`）｜SHA-256：`b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd`（`.../payloads/Anubis_b4bd65520d764bea.apk`）
    3. `Chrome Güncellemesi` 变种（`wocwvy.czyxoxmbauu.slsa`，`2025`）｜SHA-256：`c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed`（`.../payloads/Anubis_c7411c0daff52046.apk`）
    4. `Fattura` 多语恐吓变种（`wocwvy.czyxoxmbauu.slsa`，`2020`）｜SHA-256：`c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70`（`.../payloads/Anubis_c38c675a4342052a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **商店伪装上架与刷评引流（2019 Trend Micro 案例）**：攻击者将释放器伪装成 `"Currency Converter"`（汇率换算）与 `"BatterySaverMobi"`（省电优化）上架 Google Play，利用水军刷出 4.5 星高分与大量好评吸引用户安装；应用运行后通过检测设备运动传感器步数识别真机，确认存在用户真实移动后才解析隐藏于 Telegram 或 Twitter 网页中的 C2 域名。
  2. **品牌像素级仿冒上架（2021 Lookout 案例）**：攻击者使用几乎一致的高仿图标，将包名为 `fr.orange.serviceapp` 的 `"Orange Service"` 冒充法国电信运营商官方客户端 `"Orange et Moi France"` 提交至 Google Play。
  3. **多语主题侧载分发（本地在野实样）**：后续在野变种直接以 `"Android Update"`（系统更新）、`"Chrome Güncellemesi"`（Chrome 浏览器更新）、`"Fattura"`（意大利发票）或 `"Currency Converter"` 名义诱骗下载安装。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 伪装商店页描述（2019 Trend Micro 原图）】**
> * `BatterySaverMobi`：`"Easy use this free application and give more a battery life your mobile devise"`（轻松使用这款免费应用，为您的移动设备提供更长电池续航）
> * `Currency Converter`：`"~ Calculate prices with the currency converter / ~ Monitor up to 5 currencies of your choice / ~ Access to top world currency / ~ Fast easy-to-use calculator functionality"`（使用汇率换算器计算价格 / 监控最多 5 种自选货币 / 获取全球主要货币汇率 / 快速易用的计算器功能）

![阶段 1 实景（报告原图）：Google Play 伪装省电应用 BatterySaverMobi 商店详情页](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-2d8a2fde43_381629c8.png)

![阶段 1 实景（报告原图）：BatterySaverMobi 伪造评论与超 5000 次安装记录详情](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-2d8a2fde43_db170886.png)

![阶段 1 实景（报告原图）：Google Play 伪装汇率工具 Currency Converter 商店详情页](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-2d8a2fde43_bb2c09ab.png)

#### 阶段 2：诱导进入与下载/侧载

* **行为序列与强迫交互**：
  1. **假系统更新诱导安装载荷（2019 投放链）**：投放器在真机环境下收到 C2 下发的 `"::apk::"` 指令后，在后台下载核心 Anubis 安装包，并在前台弹出伪造的系统更新提示框诱骗用户点击安装。
  2. **冷启动自隐身与周期强跳（本地实样实测）**：部分独立投放变种（`c7411c0daff5`、`c38c675a4342`）在首次冷启动时即调用组件禁用接口隐藏桌面图标，随后由后台服务每隔 1 秒周期性拉起无界面、标记 `excludeFromRecents` 的跳板页面直达系统设置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 投放器在后台拉取 Anubis 载荷后，向用户弹出伪造的系统更新通知，诱骗其手动确认安装二阶段恶意 APK。

#### 阶段 3：端内强迫交互与权限授权 / 凭据输入

* **行为序列与强迫交互**：
  1. **伪造系统服务名诱导开启无障碍（2021 Lookout 案例 & 本地实样）**：`Orange Service` 启动后直接向用户索要无障碍服务权限；本地实样 `b4bd65520d76` 将无障碍服务伪装为 `"Active Secure Service"`，`c7411c0daff5` 与 `c38c675a4342` 则冒名为 `"Android Security"`，均刻意留空 `android:description`（系统详情页显示 `"No description provided."`），并配合不可取消弹窗、7 国语言系统故障恐吓或居中悬浮 Toast 催促开启；在系统警告框被拒绝后，部分样本（`b4bd65520d76`、`c38c675a4342`）紧接着弹出请求忽略电池优化（后台常驻）的权限框。
  2. **静默自授权与诱导关闭 Google Play Protect**：一旦无障碍服务获批，`Orange Service` 立即利用辅助点击能力在极短时间内自动点击“同意”完成其余高危权限（短信、通讯录、悬浮窗等）的静默自授权，隐藏图标并拉取 `FR.apk` 建立 SOCKS5 代理；若检测到设备开启了 Google Play Protect，则弹出伪造的系统警告框，谎称其干扰系统正常功能，诱骗用户手动关闭安全防护。
  3. **银行覆盖层动态注入与击键窃取**：当受害者启动硬编码目标列表中的金融、支付或加密钱包应用时，客户端向 C2 上报目标应用关键词与 IMEI 国家码，获取定制 HTML 钓鱼页并叠加覆盖在真实应用上方诱骗输入账号密码；同时辅以击键记录（Keylogger）与截屏采集凭据。
* **真实诱骗原话 / 界面文案**：

> **【本地实样实拍弹窗、Toast 与无障碍服务伪装文案】**
> * 无障碍服务伪装名称：`"Active Secure Service"`（`b4bd65520d76`）、`"Android Security"`（`c7411c0daff5`、`c38c675a4342`）
> * 居中悬浮引导 Toast：`"Enable access for 'Active Secure Service'"`（请为“Active Secure Service”启用访问权限）、`"Enable access for 'Android Security'"`（请为“Android Security”启用访问权限）
> * 不可取消权限胁迫弹窗（`c7411c0daff5`）：`"Sorry! / You have no permission to use this app! / Get permission"`（抱歉！您没有使用此应用的权限！/ 获取权限）
> * 系统权限确认框（真机实拍）：`"Allow Active Secure Service to have full control of your device?"` / `"Allow Android Security to have full control of your device?"`（允许……完全控制您的设备？）
> * 拒权后级联后台常驻弹窗：`"Let app always run in background?"`（允许应用始终在后台运行吗？）
>
> **【原文转述话术（2021 Lookout 报告）】**
> * 检测到设备启用 Google Play Protect 时，Anubis 弹出伪造的系统警报窗口，声称其干扰设备系统功能，诱导用户手动关闭该防护服务。

![阶段 3 实景（本机实拍）：Anubis（b4bd65520d76）伪装 Active Secure Service 无障碍授权与后台常驻级联序列](../../../../assets/samples/android/b4bd65520d76_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Anubis（c7411c0daff5）冒充 Android Security 诱开无障碍及居中 Toast 引导序列](../../../../assets/samples/android/c7411c0daff5_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Anubis（c38c675a4342）Fattura 变种伪装 Android Security 跨步诱导及后台常驻序列](../../../../assets/samples/android/c38c675a4342_utg_storyboard.png)

#### 阶段 4：窃密、盗刷与收割（含防卸载与勒索锁屏）

* **行为序列与强迫交互**：
  1. **多维资产窃取与短信拦截**：依托已获得的权限，木马拦截银行双因素认证（2FA）短信并屏蔽通知、窃取通讯录与本地敏感文件、录制屏幕与麦克风音频、读取 GPS 与步数数据，并支持提交 USSD 查询银行账户余额及向外群发钓鱼短信。
  2. **防卸载阻断与勒索锁屏**：当受害者试图进入系统设置卸载或撤回权限时，本地样本 `c7411c0daff5` 通过监听设置界面文本触发 `GLOBAL_ACTION_HOME` 强制退回桌面阻断卸载，并弹出假系统错误提示；部分变种还可直接锁定设备屏幕并持久显示勒索赎金通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体勒索原话。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽信道与环境规避机制**：
  * **运动传感器反沙箱**：通过读取加速度/计步传感器数据判断设备是否处于物理移动状态，规避无传感器激励的静态或云端模拟器沙箱。
  * **社交平台隐藏 C2 寻址**：投放器在信任设备环境后请求特定 Telegram 或 Twitter 页面，通过解析网页 HTML 载荷提取真实 C2 域名。
* **载荷隐匿与清单对抗特征（基于本地落盘实样静动态分析）**：
  * **清单零无障碍投放器（`7ce3d3aa7671`）**：`AndroidManifest.xml` 仅声明 8–10 项极简权限（含 `REQUEST_INSTALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED`），完全省略 `BIND_ACCESSIBILITY_SERVICE`，证书文件名为 `META-INF/GOOGPLAY.RSA`，而 DEX 内部包含 `AccessibilityService` 与 `AccessibilityNodeInfo` 类引用及金融注册接口 `api[.]finanscepte[.]com`。
  * **资源隐写动态加载（`b4bd65520d76`）**：桌面名伪装 `"Android Update"`，包名 `com.kcyhit.tjdedz` 与 `Application` 类 `com.hatsdi.tiscpme.rkAOtE` 异源，清单残留模板 `com.example.root.myapplication.MainActivity`，冷启动由 `Application` 解密伪装图片资源 `image/mediumcrop` 加载后续逻辑。
  * **自禁用图标与无障碍劫持链（`c7411c0daff5`、`c38c675a4342`）**：入口组件 `myvbo` 首启自禁用桌面图标；后台服务 `jtfxlnc` 周期拉起 `excludeFromRecents` 空标签跳板页 `fymeshs`；无障碍服务 `egxltnv` 监听全局窗口事件（未限定 `packageNames`），并在 `com.android.settings` 中自动执行点击确认与返回桌面防卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Google Play Apps Drop Anubis, Use Motion-based Evasion - Trend Micro](https://www.trendmicro.com/en/research/19/a/google-play-apps-drop-anubis-banking-malware-use-motion-based-evasion-tactics.html)
  * [What You Need To Know About the Banking Trojan Anubis - Lookout](https://www.lookout.com/threat-intelligence/article/anubis-targets-hundreds-of-financial-apps)
* **真实下载样本**：
  * 土耳其汇率投放器实样（`live_malwarebazaar`，`2025-04-21`）｜完整 SHA-256：`7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa7671_7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa76710a4d.apk`
  * `Android Update` 隐写实样（`MalwareBazaar_2022_2026`，`2024`）｜完整 SHA-256：`b4bd65520d764bea63e2956f63cfe1e79109aa63efc39f3fd938e29df77cf0fd` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_b4bd65520d764bea.apk`
  * `Chrome Güncellemesi` 实样（`local_android_pool`，`2025`）｜完整 SHA-256：`c7411c0daff520468c3accff4318076a66034b2d14cbae08a5d3ecec2c6ce9ed` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c7411c0daff52046.apk`
  * `Fattura` 多语恐吓实样（`MalRadar_2014_2021`，`2020`）｜完整 SHA-256：`c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70` ｜ 本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_c38c675a4342052a.apk`
