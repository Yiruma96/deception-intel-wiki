# [事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马

* **攻击类型**：Android 移动银行木马与高危权限诱导（官方商店假杀软释放器上架 + 通知栏 Direct Reply 裂变扩散 + 假已开启开关遮罩与空行排版诱导无障碍权限 + 网页覆盖层与键盘记录 + 本机 ATS 自动填单转账绕过 MFA）
* **活跃时间与地区**：2021 年 10 月底首次由 Cleafy 发现（2021 年 11 月 11 日公开披露） → 2022 年 2 月 10 日最后更新、2 月 28 日 NCC Group 在 Google Play 发现多款精简版 Dropper（累计下载量均超过 1,000 次） → 2022–2024 年持续变种活跃 · 主要针对英国、意大利、美国及欧洲多国银行与应用与加密货币交易所（初始遥测命中 22 家英国与意大利银行及 5 家加密货币服务平台）。
* **涉事软件与样本**：
  * **伪装应用与 Google Play 涉事包名**：
    * 假杀毒/清理释放器（Google Play）：`Antivirus, Super Cleaner`、`Atom Clean-Booster, Antivirus`（包名 `com.abbondioendrizzi.antivirus.supercleaner`、`com.abbondioendrizzi.tools.supercleaner`、`com.pagnotto28.sellsourcecode.alpha`、`com.pagnotto28.sellsourcecode.supercleaner`）
    * 侧载与在野完整版伪装：`Media Player HD`（包名 `com.pycdvgljmfgh3hgp8jo72giu.omflsx1q2g`，MD5 `f7dfd4eb1b1c6ba338d56761b3975618`）、`Google Play Protect` / 残留 `Weather PRO++` 界面（包名 `com.esqftazog8dbotp2fx.fihbgevw2svjeq0d`）
  * **恶意家族**：`SharkBot`（二进制中频繁包含 `"sharked"` 字符串）
  * **签名证书（实测在野样本）**：`b4a031c10801` / `20e8688726e8` 伪造 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`；`4f1822817690` 使用泄露 AOSP 测试钥 `android@android.com`
  * **高危权限与系统组件**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`
  * **C2 与分发域名**：
    * Google Play 释放器 C2：`hxxp://statscodicefiscale[.]xyz/stats/`
    * Direct Reply 短链分发：`hxxps://bit[.]ly/34ArUxI`
    * 完整版 SharkBot C2：`n3bvakjjouxir0zkzmd[.]xyz`（`185.219.221.99`）、`mjayoxbvakjjouxir0z[.]xyz`（`185.219.221.99`）、`sharkedtest1[.]xyz`、`sharkedtestuk[.]xyz`、`hxxp://c2hhcmtlzdq3cg9qqkk[.]info/`（Base64 解码含 `sharked47poqb`）、`hxxp://nddwb2pcstlmsedgzgz[.]top/`
  * **报告及本地实样 SHA-256 哈希**：
    * `a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c`（Google Play SharkBotDropper `Antivirus, Super Cleaner` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot-Cleaner_a56dacc093823dc1.apk` 及 `raw_archives/SharkBot-Cleaner_a56dacc09382_a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip`）
    * `9701bef2231ecd20d52f8fd2defa4374bffc35a721e4be4519bda8f5f353e27a`（Dropped SharkBot v1.64.1）
    * `b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0`（`Atom Clean-Booster, Antivirus` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_b4a031c10801de4e.apk` 及 `raw_archives/SharkBot_b4a031c10801_b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0.zip`）
    * `20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc`（Google Play SharkBot Dropper `Atom Clean-Booster, Antivirus` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_20e8688726e843e9.apk`）
    * `4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee`（仿冒 `Google Play Protect` 实样 · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_4f1822817690d899.apk` 及 `raw_archives/SharkBot_4f1822817690_4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip`）
    * `187b9f5de09d82d2afbad9e139600617685095c26c4304aaf67a440338e0a9b6`（Google Play SharkBot Dropper）
    * `e5b96e80935ca83bbe895f6239eabca1337dc575a066bb6ae2b56faacd29dd`（Google Play SharkBot Dropper，报告原载校验值）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假杀软上架 Google Play 与 Direct Reply 通知裂变引流

* **行为序列与强迫交互**：
  1. 攻击者将精简版释放器（`SharkBotDropper`）伪装为合法手机杀毒与清理加速工具（如 `Antivirus, Super Cleaner`、`Atom Clean-Booster, Antivirus`），直接上架官方 **Google Play Store**；商店页面配合虚假好评刷单（如 `"It works good"`），累计获取逾千次下载，并针对英国、意大利、美国等目标区域用户实施投毒。
  2. 除官方商店自然下载外，SharkBot 仿效 Flubot 的扩散模式，在感染设备后滥用 Android 的 **Direct Reply（通知快捷回复）** 功能：Dropper 从 C2 接收 `autoReply` 指令及伪装话术，当受害者收到任意即时通讯或短信通知时，木马在后台静默自动回复包含 `hxxps://bit[.]ly/34ArUxI` 短链的消息，将联系人重新引流至 Google Play 下载假杀软。
  3. 在部分非商店侧载渠道中，SharkBot 还伪装为 `Media Player HD` 或直接冒用系统安全组件 **`Google Play Protect`** 名义诱导用户下载安装包。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 假杀软商店刷评与运行界面展示原文】**
> * 商店虚假好评：`"It works good"`（“它很好用”）
> * 实样 `a56dacc09382` 伪装安全仪表盘界面文案：`"Antivirus, Super Cleaner"` / `"Memory used"` / `"Storage used"` / `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`
> * 实样 `a56dacc09382` 虚假防护状态横幅：`"Antivirus, Super Cleaner has protected your phone 1 day(s)"`（“Antivirus, Super Cleaner 已保护您的手机 1 天”）

![阶段 1 实景（本机实拍）：SHA-256 a56dacc09382 Antivirus, Super Cleaner 假杀软清理主界面](../../../../assets/samples/android/a56dacc09382_emu_step1.png)

![阶段 1 实景（本机实拍）：SHA-256 a56dacc09382 假杀软防护状态与设置入口页](../../../../assets/samples/android/a56dacc09382_emu_step2.png)

#### 阶段 2：冷启动/按需扫描诱弹授权框与跨窗遮罩逼开无障碍

* **行为序列与强迫交互**：
  1. 受害者打开假杀软后（如 `b4a031c10801` 在 `MainActivity.onResume` 冷启动即判定远端会话 `status=needInstall`，或 `20e8688726e8` 在用户点击垃圾清理/病毒扫描功能后触发），应用立即弹出带机器人 Lottie 动画（`robo_permission.json`）的原生授权对话框 `DialogAskPermission`，以“全面手机扫描”或“运行恶意软件扫描”为幌子要求授权，界面仅设唯一按钮 `"Grant Now"`，不提供任何取消或跳过按钮。
  2. 点击 `"Grant Now"` 后，应用在同一次回调中一边调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转系统无障碍设置列表，一边立即压栈启动半透明遮罩引导页 `GuildPermissionActivity`（布局 `activity_guide_setting.xml`）叠在系统设置页上方。
  3. 遮罩底部卡片伪造出“应用图标 + 应用名 + `checked=true` 且 `clickable=false` 的已开启状态 `SwitchCompat` + 手指点击示意图”，指示用户在系统列表中找到对应条目并照此打开开关。
  4. 为规避系统自带无障碍风险警告并躲避关键字检查，攻击者在 `res/values/strings.xml` 的 `accessibility_service_description` 中插入多段空行将警告文案向下推挤，并将 `"Accessibility"`、`"warnings"`、`"following"`、`"other"` 故意错拼为 `"Accessiblility"`、`"warinings"`、`"tollowing"`、`"orther"`，且文案中残留着移植自 `"Super Cleaner"` / `"Clean master"` 的品牌痕迹（甚至在 `4f1822817690` 等 `Google Play Protect` 伪装样本中保留着 `"WEATHER PRO+"` 的三步图文 WebView 引导页）。
  5. 若用户未授权便按返回键退出设置页，`MainActivity.onResume` 重新检测未授权状态并再次弹出 `"Permission Needed"` 对话框，形成持续索权回环。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `b4a031c1` / `20e86887` 应用内诱导弹窗与遮罩卡片原文（`res/values/strings.xml`）】**
> * 弹窗标题（`permission_needed`）：`"Permission Needed"`（“需要权限”）
> * 弹窗正文（`b4a031c1` `grant_app_permission`）：`"Grant App Usage Permission for a comprehensive phone scan effect"`（“授予应用使用权限，以获得全面的手机扫描效果”）
> * 弹窗正文（`20e86887` `accessibility_setting_permission`）：`"Grant permission to Running a malware scan"`（“授予权限以运行恶意软件扫描”）
> * 加速诱导备选文案（`20e86887` `content_permission_1`）：`"Please grant Accessibility to close tollowing auto start apps. Acceleration could be increased by 50%"`（“请授予无障碍权限以关闭以下自启动应用，加速效果可提升 50%”）
> * 唯一操作按钮（`grant_now`）：`"Grant Now"`（“立即授权”）
> * 系统设置叠层遮罩卡片（`find_and_grant`）：`"Find Atom Clean-Booster, Antivirus and grant accessibility permission"`（“找到 Atom Clean-Booster, Antivirus 并授予无障碍权限”）
>
> **【本地实样 `b4a031c1` / `20e86887` 系统无障碍列表描述原文（`accessibility_service_description`，含故意错拼与空行推挤）】**
> * `"Tap on top right use to Accessiblility service.\n\nThis will allow Super Cleaner to:\n\n- Deep clean hidden junk\n- Hibernate draining apps\n\nYou will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（“点击右上角以使用无障碍服务。这将允许 Super Cleaner：深度清理隐藏垃圾、休眠耗电应用。启用无障碍服务时您必须在 Android 系统警告中点击接受。Clean master 不会将这些权限用于此处列明之外的任何其他用途。”）
>
> **【本地实样 `4f182281` 内嵌 WebView 引导页原文（残留换皮界面）】**
> * `"ENABLE WEATHER PRO+ SERVICE IN ACCESSIBILITY SETTINGS! GO TO SETTINGS AND FOLLOW THESE STEPS: 1. Accessebility 2. Weather PRO++ 3. Use service"` / `"GO TO SETTINGS"`（“在无障碍设置中启用 WEATHER PRO+ 服务！前往设置并按以下步骤操作：1. 无障碍 2. Weather PRO++ 3. 使用服务” / “前往设置”）

![阶段 2 实景（本机实拍）：SHA-256 b4a031c10801 Atom Clean-Booster 冷启动弹出 Permission Needed 并在设置页叠层显示带假开启开关与手指指引的遮罩卡片](../../../../assets/samples/android/b4a031c10801_utg_storyboard.png)

![阶段 2 实景（本机实拍）：SHA-256 20e8688726e8 Atom Clean-Booster 按需触发 Permission Needed 弹窗与系统设置指引流转](../../../../assets/samples/android/20e8688726e8_utg_storyboard.png)

![阶段 2 实景（本机实拍）：SHA-256 4f1822817690 伪装 Google Play Protect 样本内嵌的三步无障碍开启 WebView 引导界面](../../../../assets/samples/android/4f1822817690_emu_step1.png)

#### 阶段 3：ATS 静默下载安装完整主体、覆盖钓鱼与 MFA 截获

* **行为序列与强迫交互**：
  1. 一旦受害者开启无障碍服务，`ForceStopAccessibility.onServiceConnected()` 立即执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）退出系统设置页；同时 Dropper 将自身图标隐藏并利用无障碍服务阻止用户从设置中卸载应用。
  2. Dropper 向 C2（`hxxp://statscodicefiscale[.]xyz/stats/`）发送由 RC4+RSA 加密的 JSON 请求后，接收指令 **`b`**（附带完整版 SharkBot APK 的下载 URL 及对应的 ATS 模拟点击事件数组），随后利用无障碍模拟点击自动完成完整版 SharkBot（如 v1.64.1）的下载、安装与二阶段无障碍授权。
  3. 完整版 SharkBot 进一步通过指令或无障碍自动点击获取 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（绕过 Doze 休眠保持 C2 长连）、`getNotify`（开启通知监听权限）及默认短信权限，并结合以下能力全面窃取凭据与绕过强客户认证（SCA/MFA）：
     * **网页覆盖攻击（Overlay / `sendInject`）**：监听 `TYPE_WINDOW_STATE_CHANGED` 等无障碍事件，检测到目标银行或加密货币 App 启动时，立即弹出 WebView 仿冒登录页窃取账号密码与银行卡信息。
     * **无障碍键盘记录（Keylogging / `enableKeyLogger`）**：记录 `TYPE_VIEW_CLICKED`、`TYPE_VIEW_SELECTED`、`TYPE_VIEW_TEXT_CHANGE` 与 `TYPE_VIEW_TEXT_SELECTION_CHANGE` 等全部 UI 交互并打包 JSON 回传 C2。
     * **短信与通知截获（`smsSend` / `getNotify`）**：拦截并隐藏银行下发的 SMS 一次性验证码及推送通知，实时转发至攻击者服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段二阶段下载确认框及具体银行覆盖层页面的逐字文本（NCC Group 与 Cleafy 报告以截图和指令字段形式披露机制）。

#### 阶段 4：本机 `localATS` 自动填单转账与钱骡网络收割

* **行为序列与强迫交互**：
  1. 攻击者通过前期日志收集目标设备的账户余额、已启用的 2FA/SCA/MFA 类型以及即时转账（如 SEPA、Instant payments）可用状态。
  2. 触发盗转时，攻击者不再需要人工值守远程控制，而是直接向设备下发 **`localATS`** 指令（包含按顺序排列的 JSON 动作序列：点击、滑动手势、输入框定位与文本填充）。
  3. 当受害者在信任设备上登录正版移动银行 App 时，SharkBot 在本机利用无障碍服务自动向收款表单填入钱骡账户（money mule）与转账金额，并模拟用户手势点击确认发送转账。
  4. 由于整笔交易完全发起于受害者本机已绑定且受信任的设备、无需“新设备注册（new device enrollment）”，且由本机自动拦截 SMS/推送验证码或配合当前登录态直接通过生物识别后的会话授权，从而系统性绕过银行的行为生物特征识别与反欺诈风控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（本机静默自动填单交互直接作用于正版银行 App 控件树）。

---

### 真实样本静态逆向与代码对抗特征

* **C2 混合加密协议与核心字段（NCC Group 逆向）**：
  * 采用明文 HTTP POST 通信，但在应用层实施 **RSA + RC4** 双层加密：每次请求随机生成 RC4 密钥加密 JSON 载荷，填入 `rdata` 字段；再用硬编码在样本中的 RSA 公钥加密该 RC4 密钥，填入 `rkey` 字段。请求体内包含硬编码的 `ownerID` 与 `botnetID` 用于标识团伙/买家归属。
  * **完整版 SharkBot 硬编码 RSA 公钥**：
    ```text
    MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA2R7nRj0JMouviqMisFYt0F2QnScoofoR7svCcjrQcTUe7tKKweDnSetdz1A+PLNtk7wKJk+SE3tcVB7KQS/WrdsEaE9CBVJ5YmDpqGaLK9qZhAprWuKdnFU8jZ8KjNh8fXyt8UlcO9ABgiGbuyuzXgyQVbzFfOfEqccSNlIBY3s+LtKkwb2k5GI938X/4SCX3v0r2CKlVU5ZLYYuOUzDLNl6KSToZIx5VSAB3VYp1xYurRLRPb2ncwmunb9sJUTnlwypmBCKcwTxhsFVAEvpz75opuMgv8ba9Hs0Q21PChxu98jNPsgIwUn3xmsMUl0rNgBC3MaPs8nSgcT4oUXaVwIDAQAB
    ```
  * **Google Play `SharkBotDropper` 硬编码 RSA 公钥**：
    ```text
    MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAu9qo1QgM8FH7oAkCLkNO5XfQBUdl+pI4u2tvyFiZZ6hMZ07QnlYazgRmWcC5j5H2iV+74gQ9+1cgjnVSszGbIwVJOQAEZGRpSFT7BhAhA4+PTjH6CCkiyZTk7zURvgBCrXz6+B1XH0OcD4YUYs4OGj8Pd2KY6zVocmvcczkwiU1LEDXo3PxPbwOTpgJL+ySWUgnKcZIBffTiKZkry0xR8vD/d7dVHmZnhJS56UNefegm4aokHPmvzD9p9n3ez1ydzfLJARb5vg0gHcFZMjf6MhuAeihFMUfLLtddgo00Zs4wFay2mPYrpn2x2pYineZEzSvLXbnxuUnkFqNmMV4UJwIDAQAB
    ```
* **DGA 域名生成算法与指令集（NCC Group & Cleafy 逆向）**：
  * 将当前日期的“年中第几周（`v1.get(3)`）”与“年份（`v1.get(1)`）”作为整数相加（例如 2022 年第 2 周计算为 `2 + 2022 = 2024`），拼接固定盐值 `"pojBI9LHGFdfgegjjsJ99hvVGHVOjhksdf"`，经 Base64 编码后截取前 19 个字符并附加不同 TLD 构成候选 C2 域名。
  * **关键 C2 指令集**：`localATS` / `ats`（下发并执行本机自动转账动作数组）、`autoReply`（通知快捷回复自动群发短链）、`b`（Dropper 下载完整木马并模拟点击安装）、`sendInject` / `overlay` / `overlay2`（下发并启用 WebView 覆盖钓鱼）、`enableKeyLogger`（记录按键步骤）、`getNotify`（索取通知监听权限）、`getDoze` / `doze`（绕过省电限制）、`changeSmsAdmin`（篡改默认短信应用）、`APP_STOP_VIEW`（阻断目标应用打开）、`updateConfig` / `updateSQL`（更新 SQLite 配置库与目标银行名单）、`smsSend`、`downloadFile`、`uninstallApp`、`openPackage`、`stopAll`、`unlockPhone` / `unlockPhone1`。
* **本地在野样本静态逆向与反检测特征**：
  * **假开关遮罩叠加（`b4a031c10801` / `20e8688726e8`）**：`MainActivity.onResume` 调用 `d.a.a.a.j.s.Y()` 向 `http://statscodicefiscale.xyz/stats/` 上报 `APP_NAME=cleaner1`、设备型号、已安装应用列表 `apps2`；当远端返回 `status=needInstall` 时拉起 `DialogAskPermission`（`res/layout/dialog_ask_permission.xml`）；点击 `Grant Now` 后 `d.a.a.a.j.c#a` 跳转 `android.settings.ACCESSIBILITY_SETTINGS` 并立即覆盖全屏半透明（`#66000000`）`GuildPermissionActivity`（`res/layout/activity_guide_setting.xml`），内含 `checked="true"` 且 `clickable="false"` 的 `SwitchCompat` 假开关与 `pointing_hand` 引导手势。无障碍服务 `com.abbondioendrizzi.tools.supercleaner.service.ForceStopAccessibility` 运行于独立进程 `:BackgroundService`，`canRetrieveWindowContent=true`，全局监听并支持通过 `performAction(16)` 按下发脚本自动点击确认。
  * **双品牌混淆与 9 项 DEX 高危原语（`4f1822817690`）**：包名 `com.esqftazog8dbotp2fx.fihbgevw2svjeq0d`（`targetSdk=30`，4,353,808 字节，单个明文 `classes.dex` 7,198,012 字节），外部伪装为 `Google Play Protect`，内部却保留 `Weather PRO++` HTML/JS 资产；DEX 明文包含 `dispatchGesture`、节点文本/ID 查找、`performGlobalAction`、`getRootInActiveWindow`、`TYPE_ACCESSIBILITY_OVERLAY`、锁屏 PIN 探测、`WebView.addJavascriptInterface` 与 `DexClassLoader` 动态加载。
  * **免杀对抗**：早期样本采用 Allatori Java 混淆器演示版、字符串加密、反模拟器检测及外置 `.jar` 动态加载 ATS 模块（Cleafy 披露其初期 AV 检出率仅 `3/62`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SharkBot: a new generation Android banking Trojan distributed on Google Play - NCC Group](https://www.nccgroup.com/research/sharkbot-a-new-generation-android-banking-trojan-being-distributed-on-google-play-store)
  * [SharkBot: a new generation of Android Trojans targeting banks in Europe - Cleafy](https://www.cleafy.com/cleafy-labs/sharkbot-a-new-generation-of-android-trojan-is-targeting-banks-in-europe)
* **真实下载样本**：
  * 本地样本实测档案：
    * `wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_SharkBot_AtomCheckedSwitchLoop_b4a031c1.md`（SHA-256：`b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_b4a031c10801de4e.apk` 及 `raw_archives/SharkBot_b4a031c10801_b4a031c10801de4e89d7d66f26824d9066c4c217c06386dc102a08c26a81d4f0.zip`）
    * `wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_SharkBot_AtomCleanerTypos_20e86887.md`（SHA-256：`20e8688726e843e9119b33be88ef642cb646f1163dce4109b8b8a2c792b5f9fc`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_20e8688726e843e9.apk`）
    * `wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_SharkBot_FakeGooglePlayProtect_Base64DGA_9DEX_4f182281.md`（SHA-256：`4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_4f1822817690d899.apk` 及 `raw_archives/SharkBot_4f1822817690_4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip`）
  * 关联实样落盘（`Antivirus, Super Cleaner` Dropper）：SHA-256 `a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c`，本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot-Cleaner_a56dacc093823dc1.apk` 及 `raw_archives/SharkBot-Cleaner_a56dacc09382_a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip`
* 本地真实样本总库归档（SHA-256 `187b9f5de09d82d2afbad9e139600617685095c26c4304aaf67a440338e0a9b6`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_187b9f5de09d82d2afbad9e139600617685095c26c4304aaf67a440338e0a9b6.zip`；静态特征：BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, REQUEST_INSTALL_PACKAGES, BIND_NOTIFICATION_LISTENER_SERVICE, QUERY_ALL_PACKAGES, FOREGROUND_SERVICE
