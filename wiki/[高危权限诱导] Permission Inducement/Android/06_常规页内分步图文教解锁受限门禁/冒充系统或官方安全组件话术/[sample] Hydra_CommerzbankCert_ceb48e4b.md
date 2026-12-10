# [sample] Hydra_CommerzbankCert_ceb48e4b：DexProtector 加壳仿德国商业银行安全证书及四步关盾诱开无障碍木马

* **攻击类型**：Android 银行覆盖层木马（Banking Overlay Trojan）· 仿冒德国商业银行（Commerzbank）官方安全证书，结合 `DexProtector` 整体加壳、四步图文教学与全屏悬浮指引诱开无描述无障碍服务，并教唆关闭 Google Play Protect 与设备扫描防护
* **活跃时间与地区**：2024 年在野捕获（来源池：`MalwareBazaar_2022_2026`） · 主要面向德语区及欧洲移动网银用户（资源池内置 `en` / `de` / `tr` / `es` / `it` / `pt` 多语言钓鱼与引导文案，重点仿冒德国商业银行 `Commerzbank`） · 定量指标：本档案为单包实样静态逆向与真机 UTG 复现记录（原文未披露全网统一发案数与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（内部构造残余命名空间 `com.grand.snail`）
  * **仿冒应用与多重身份**：桌面显示名与通知监听服务名均设为 `Commerzbank Sicherheitszertifikat`（德国商业银行安全证书）；无障碍引导话术另自称 `Portal service`；系统防护劝阻文案冒用 `Google - do not disable this app`；Manifest 另预埋休眠别名 `MainActivity2`（`enabled="false"`，使用独立 `@7F070001` 标签与 `@7F020003` 图标）及带 `HOME` category 的 `LockerActivity`
  * **涉案包名与体积**：宿主包名 `com.grand.dogla`（内部代码包 `com.grand.snail`，APK 体积 `1,125,884` 字节；外层 `classes.dex` `62,328` 字节仅含 `xyz.magicph.dexpro.ProxyApplication` 壳存根，核心加密载荷 `dp/a.a` 约 `987 KB`）
  * **高危权限与系统组件**：`AndroidManifest.xml` 共声明 `34` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`com.grand.snail.bot.components.injects.system.InjAccessibilityService`，配置 `res/o5.xml`）、`FullscreenOverlayService`、`ScreencastService`、`Socks5ProxyService`、通知监听 `NLService`、`WebViewActivity`（独立 `taskAffinity` `.webViewTask`）、`BIND_DEVICE_ADMIN`（`HelperAdmin`）、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`
  * **完整 SHA-256**：`ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_ceb48e4b9d82b2ab.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全证书投递与冷启动无痕拦截

* **行为序列与强迫交互**：
  1. 样本以 `Commerzbank Sicherheitszertifikat`（德国商业银行安全证书）为名称与黄黑三角银行图标诱导受害者侧载安装。
  2. 用户点击桌面图标启动入口 `com.grand.snail.MainActivity`（与同名 `activity-alias` 重叠，且与引导页 `com.grand.snail.bot.PermissionsActivity` 均设置 `excludeFromRecents="true"`），壳存根 `xyz.magicph.dexpro.ProxyApplication` 先解密加载 `dp/a.a` 加密业务载荷，随后在不留最近任务记录的情况下直接拉起原生权限引导页，不提供任何取消或跳过出口。
* **真实诱骗原话 / 界面文案**：原文未披露浏览器或短信下载前的外部投递话术；安装后应用图标及系统清单统一呈现为 `"Commerzbank Sicherheitszertifikat"`。

#### 阶段 2：四步无障碍图文教学与机型悬浮窗授权引导

* **行为序列与强迫交互**：
  1. 冷启动进入 `PermissionsActivity`（布局 `res/02.xml` / `res/dD.xml`）后，页面顶部展示德国商业银行黄黑三角标识，正文宣称必须开启无障碍才能使最新版证书组件工作，并分 4 步指引用户依次打开「设置 → 无障碍 → 已安装的服务 → 开启 Commerzbank Sicherheitszertifikat」，底部仅有单一蓝色 **`GO TO SETTINGS`** 按钮。
  2. 点击按钮后跳转系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`），同时系统通知栏常驻推送诱导横幅；针对悬浮窗与后台弹出授权需求，资源池还配套展示针对小米与三星机型的“允许后台弹窗”与“`Appear on top`”两步教学，配合 `FullscreenOverlayService` 在系统设置页上方叠加半透明提示层。
* **真实诱骗原话 / 界面文案**：

> **【仿德国商业银行安全证书四步引导页原话（`resources.arsc` 及真机实拍）】**
> * 引导主语：`"In order for the latest version of Commerzbank Sicherheitszertifikat to work, you will need to enable accessibility. Please follow the steps below:"`（“为了让最新版本的 Commerzbank Sicherheitszertifikat 正常工作，您需要开启无障碍功能。请按以下步骤操作：”）
> * 四步指引（`instruction_step_1..4`）：
>   * `"Step 1 - Go to “Settings”"`（“第 1 步 - 打开‘设置’”）
>   * `"Step 2 - Open “Accessibility”"`（“第 2 步 - 打开‘无障碍’”）
>   * `"Step 3 - Open “Installed Services”"`（“第 3 步 - 打开‘已安装的服务’”）
>   * `"Step 4 - Turn “Commerzbank Sicherheitszertifikat” on"`（“第 4 步 - 打开‘Commerzbank Sicherheitszertifikat’”）
> * 底部单一按钮：`"GO TO SETTINGS"`（“前往设置”）
> * 悬浮窗与列表指引（`resources.arsc`）：`"Please enable Portal service under Accessibility settings"`（“请在无障碍设置中启用 Portal 服务”） / `"Check in 'Downloaded Services' list: %s"`（“请在‘已下载的服务’列表中查找：%s”；德语版：`"Check in der Liste 'Heruntergeladene Dienste': %s"`，西语版：`"Compruebe en la lista 'Servicios descargados': %s"`）
> * 后台弹窗与顶层显示指引：`"Allow pop-up windows for the correct application work:"`（“请允许弹窗，以便应用正常工作：”） / `"Step 2 - Allow to display pop-up windows from background mode"`（“第 2 步 - 允许后台模式下显示弹窗”） / `"Step 2 - Give permission to \"Appear on top\""`（“第 2 步 - 授予‘显示在其他应用上层’权限”）

![阶段 2 实景（本机实拍）：Hydra 仿 Commerzbank Sicherheitszertifikat 样本 ceb48e4b 冷启动四步引导原帧画面，显示银行标识、Step 1–4 路径教学及单一 GO TO SETTINGS 按钮](../../../../assets/samples/android/ceb48e4b9d82_raw_frame.png)

#### 阶段 3：零描述无障碍服务开关欺骗与拒权残留提醒

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表（`DOWNLOADED APPS`）中，`InjAccessibilityService` 因刻意省略 `android:label` 与 `android:description`，列表条目与详情页均直接显示 `Commerzbank Sicherheitszertifikat`，详情页下方显示 **`No description provided.`**（未提供描述），隐藏其屏幕读取、手势注入与按键过滤能力。
  2. 当系统弹出完全控制警告框（`"Allow Commerzbank Sicherheitszertifikat to have full control of your device?"`）且测试点击 **`Deny`** 拒绝后，返回桌面仍可见伪装银行通知横幅持续驻留，底部同时弹出 Toast 提示用户检查「已下载的服务」列表中的 `Commerzbank Sicherheitszertifikat`。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回桌面后的持续提示文案（真机实拍）】**
> * 顶部常驻通知横幅：`"Commerzbank Sicherheitszertifikat / In order for the latest version of Commerzbank Sicherh.."`
> * 底部 Toast 提示：`"Check in 'Downloaded Services' list: Commerzbank Sicherheitszertifikat"`（“请在‘已下载的服务’列表中检查：Commerzbank Sicherheitszertifikat”）

![阶段 3 实景（本机实拍）：Hydra 样本 ceb48e4b 真机 UTG 8 帧流转图，展示 PermissionsActivity 跳转系统无障碍列表、No description provided. 服务详情页、完全控制警告弹窗点击 Deny 后返回桌面并持续驻留银行伪装通知与 Toast 的全过程](../../../../assets/samples/android/ceb48e4b9d82_utg_storyboard.png)

#### 阶段 4：教唆关闭 Play Protect 与假更新进度遮罩

* **行为序列与强迫交互**：
  1. 为绕过 Google Play Protect 与系统后台省电限制，样本内置反系统防护分支文案，诱导受害者以“安装安全更新”为名关闭 Google Play Protect 的 `'Scan device'` 设备扫描功能，并在电池优化弹窗中点击激活白名单权限；设备管理器提示亦使用 `"Google - do not disable this app"` 阻挠停用。
  2. 在获权前后或过渡期间，样本通过静态布局 `res/8C.xml` 渲染无任何按钮或取消选项的假更新进度页（`Installing updates...`），或由 `WebViewActivity`（`res/tR.xml`）加载远端 HTML 页面消磨用户等待时间，掩盖后台恶意行为。
* **真实诱骗原话 / 界面文案**：

> **【关盾诱导、电池白名单与假更新遮罩页原话（`resources.arsc` / `res/8C.xml`）】**
> * 关盾恐吓话术：`"To install Security update you must disable 'Scan device' option!"`（“要安装安全更新，您必须关闭‘扫描设备’选项！”） / `"Scan device for"`（德语等亦同步内置）
> * 防停用与电池优化话术：`"Google - do not disable this app"`（“Google - 请勿停用此应用”；土耳其语：`"Google - bu uygulamayı devre dışı bırakmayın"`） / `"Enable control over your battery usage. Press 'Activate' button in the next window"`（“请允许控制电池使用，在下一窗口点击‘激活’按钮”）
> * 假更新遮罩页（`res/8C.xml`）：`"Installing updates..."`（“正在安装更新…”） / `"It can takes a few moments"`（“可能需要一点时间”）

#### 阶段 5：多通道后台窃密与持久化控制

* **行为序列与强迫交互**：
  1. 获权绑定 `InjAccessibilityService` 后，木马即可结合 `WebViewActivity`、屏幕录制服务 `ScreencastService`、代理服务 `Socks5ProxyService`、通知监听 `NLService` 与短信读写权限实施远端控制、移动网银覆盖层窃密与交易验证码拦截。
  2. 持久化与抗卸载组件包括声明 `watch-login` / `force-lock` / `wipe-data` 策略的 `HelperAdmin` 设备管理器、监听 `BOOT_COMPLETED` / `USER_PRESENT` / `SCREEN_ON` / `PACKAGE_ADDED` 的 `MainReceiver` / `PeriodicJobReceiver`，以及可动态切换桌面入口的 `MainActivity2` 别名与 `LockerActivity`（具体运行期控制流程位于 `dp/a.a` 加密载荷内）。
* **真实诱骗原话 / 界面文案**：原文及本地静态分析未披露远端动态下发网银注入页的具体表单文字。

---

### 真实样本静态逆向与代码对抗特征

* **`DexProtector` 整体加壳与二次篡改水印**：
  * 外层 `classes.dex`（`62,328` 字节）仅包含 `xyz.magicph.dexpro.ProxyApplication` 与 `adrt.ADRTLogSender` 壳存根，真实业务与界面控制代码整体加密存放于 `dp/a.a`（约 `987 KB` 高熵密文，文件头 `2d7c73c1...`）；`assets/classes.dex.dat` 含 `37` 字节水印 `"Secured by dexprotector of magicph :)"`；`dexpro-build.properties` 暴露构造包名 `build.package_name=com.grand.snail`（与 APK Manifest 包名 `com.grand.dogla` 不一致）以及二次修改者水印 `Modded by 👽🅰︎🅝︎🅘︎🅚︎555`。
* **同名 `activity-alias` 重叠与资源短名混淆**：
  * `AndroidManifest.xml` 中 `com.grand.snail.MainActivity` 同时作为真实 `activity` 与 `activity-alias` 存在，并附加 `enabled="false"` 的 `MainActivity2` 别名（使用 `@7F070001` 与 `@7F020003` 独立图标/标签实现身份切换），两个入口均设置 `excludeFromRecents="true"`。
  * 无障碍配置文件与引导布局文件名全部经过短名混淆：无障碍配置 `res/o5.xml` 仅含 `settingsActivity`、`canRetrieveWindowContent`、`canPerformGestures`、`canRequestFilterKeyEvents` 而省略 `android:label` 与 `android:description`；引导页布局分别位于 `res/02.xml`、`res/dD.xml`、`res/8C.xml`（假更新页）与 `res/tR.xml`（纯 `WebView` 容器）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本档案依据本地在野实样静态取证与真机 UTG 复现整理（原归档无外部公开网页报告 URL；关联主事件档案见 `[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * **样本实体（`Hydra` 仿 `Commerzbank Sicherheitszertifikat`）**：完整 SHA-256 `ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_ceb48e4b9d82b2ab.apk`
  * **本地实验落盘路径**：[Hydra__ceb48e4b9d.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Hydra__ceb48e4b9d.apk)
  * **本地真机 UTG 复现目录**：[Hydra__ceb48e4b9d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Hydra__ceb48e4b9d)
