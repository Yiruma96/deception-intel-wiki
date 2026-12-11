# [sample] Android Joker 纸牌与清理双面伪装刷榜点击木马实样（2019 · 81d784ee）

* **攻击类型**：高危权限诱导 · “完全安全”清理承诺弹窗、系统描述栏教唆忽视隐私警告、多入口伪装与 Google Play 5 星刷榜点击木马（Joker-ClickFraud 变体）
* **活跃时间与地区**：2019 年在野捕获（来源：`MalRadar_2014_2021`，关联 CSIS TechBlog 对 Google Play 上 Joker 间谍及付费订阅机器人分析）；具体受害地区与感染量指标未在单包实样中披露
* **涉事软件与样本**：桌面主入口名 `Reward Clean`，并行多别名入口 `Solitaire`（`com.starlight.cleaner.GameLauncher`，Gdx 纸牌游戏壳）与 `Promotion`（`com.starlight.cleaner.ui.activity.StarActivity`，`excludeFromRecents` 推广页）；包名 `com.building.castle.bster`（`targetSdk=28`，Manifest 实测声明 `29` 项权限）；恶意家族 `Joker-ClickFraud`；无障碍服务 `com.starlight.cleaner.device.ram.AccessibilityFroceService`（独立进程 `:accessibility`）；签名证书主题全字段为 `Unknown`；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`MediaProjection` 及运行期 VPN 连接请求（`ConfirmDialog`）；SHA-256 `81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114`（体积 `26,390,415` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker-ClickFraud_81d784ee65a8dc11.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动伪装与通知/VPN 权限前置诱导

* **行为序列与强迫交互**：
  1. 用户点击桌面图标 `Reward Clean`（经 `AliasLauncher` → `StartActivity` → `MainActivity`）进入手机清理/内存加速界面（主屏显示存储与内存占用百分比及 `PHONE BOOST`、`CACHE CLEANER`、`WHATSAPP CLEANER` 入口）。
  2. 真机 UTG 动态实测显示，应用在 `FiActivity` 入口即弹出 `"Warn / Please open this necessary access. / GO SET"` 伪警告框，点击 `GO SET` 后跳转系统 `Notification access`（通知使用权）设置页；若未授予权限返回应用，`FiActivity` 再次重弹同一警告框循环索权；随后在 `ConfirmDialog` 阶段触发系统 VPN 连接请求询问是否允许监控网络流量。
* **真实诱骗原话 / 界面文案**：

> **【真机实测入口警告弹窗文案（`FiActivity`）】**
> * 标题：`"Warn"`（警告）
> * 正文：`"Please open this necessary access."`（请开启此必要访问权限。）
> * 按钮：`"GO SET"`（去设置）
>
> **【系统 VPN 连接授权框文本（`ConfirmDialog`）】**
> * `"Connection request — Reward Clean wants to set up a VPN connection that allows it to monitor network traffic. Only accept if you trust the source."`（连接请求 — Reward Clean 想要建立一个允许其监控网络流量的 VPN 连接。仅在您信任该来源时接受。）

![阶段 1 实景（本样本实采）：Reward Clean 运行期真机 8 帧 UTG——FiActivity 弹出“Warn / Please open this necessary access. / GO SET”反复引导进入系统 Notification access 页，并在末两帧触发系统 VPN“Connection request”授权框](../../../../assets/samples/android/81d784ee65a8_utg_storyboard.png)

#### 阶段 2：清理/加速功能触发“完全安全”原生授权框

* **行为序列与强迫交互**：
  1. 用户进入深度清理页（`CleanFragment`）或加速页（`SpeedUpFragment2`）点击 `Deep clean` / `Optimizing applications` 按钮时，程序执行 `cleanCache()` / `boost()` 并调用 `fms.c.ac()` / `fms.a.ac()` 判定无障碍权限是否开启。
  2. 检测到未获权后，通过自定义 `DialogFragment`（`com.starlight.cleaner.fnm`）弹出原生引导框，动态填充用户设备的 Android SDK 版本号与剩余内存数值，以“完全安全”话术消除用户顾虑并提供 `Enable` 按钮（虽带有 `btn_close` 关闭按钮，但关闭后每次点击清理/加速功能都会重新弹出该对话框）。
* **真实诱骗原话 / 界面文案**：

> **【功能触发原生授权弹窗文案（`com.starlight.cleaner.fnm` / `res/values/strings.xml#L650-L655`）】**
> * 标题：`"Optimizing applications"`（优化应用） / `"Deep clean"`（深度清理）
> * 正文：`"Android %s user, we need your permission to clean %s more of RAM memory. It is entirely safe."`（Android %s 用户，我们需要您的授权，才能再多清理 %s 的内存。这完全安全。）
> * 主按钮：`"Enable"`（启用）

#### 阶段 3：裸跳无障碍设置与系统描述栏教唆忽视警告

* **行为序列与强迫交互**：
  1. 点击 `Enable` 后，`fnm` 的 `btn_positive` 监听按 `fms` 枚举分支直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 裸跳至系统无障碍服务列表，应用侧未叠加任何悬浮遮罩或高仿开关页，同时写入埋点 `fmu.a(new fmj("ACCESSIBILITY","SCREEN_POSITIVE"/"SCREEN_SHOWN"))`。
  2. 系统列表中服务显示名为 `Reward Clean`，其 `android:description` 直接充当操作教程与安抚话术载体：指引用户点击右上角滑块，并声明“开启时可能收到隐私警告，这是 Android 标准流程，Reward Clean 绝不收集任何个人数据”。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明文案（`res/values/strings.xml#accessibility_service_description`）】**
> * `"Tap the top right slider to enable Reward Clean Cleaning.\n\nEnable to use:\n1) Thorough Reward Clean junk and cache files cleaning\n2) Effective phone boosting\n3) Battery life extending\n\nAttention: you may receive warnings about privacy - it is a standard Android OS procedure when enabling Accessibility Services. (Reward Clean does NOT collect any personal data)"`（点右上角滑块即可开启 Reward Clean 清理。开启后可使用：1) 彻底的 Reward Clean 垃圾与缓存清理 2) 有效的手机提速 3) 延长电池续航。注意：开启无障碍服务时你可能会收到隐私警告——这是 Android 系统的标准流程。（Reward Clean 不收集任何个人数据））

#### 阶段 4：事件驱动复跳与 Google Play 5 星刷榜静默点击

* **行为序列与强迫交互**：
  1. 若用户未授权并返回应用，当 EventBus 事件 `fnc.yw == true` 时，`MainFragment#onMessageEvent` 再次拉起 `android.settings.ACCESSIBILITY_SETTINGS`，`SpeedUpFragment2#onCreate` 亦会尝试通过 `startService` 预拉起 `AccessibilityFroceService`。
  2. 一旦无障碍服务获权，运行于 `:accessibility` 独立进程且监听范围仅锁定 `com.android.settings` 与 `com.android.vending` 的 `AccessibilityFroceService#onAccessibilityEvent` 立即针对 Google Play 商店页面执行自动化点击：展开 `"Contains ads"`，自动点击第 5 颗星（`com.android.vending:id/star5`）打出 5 星好评，点击 `com.android.vending:id/post_review_button` / `SUBMIT` 提交评价，并自动点击 `ACCEPT` 与 `INSTALL` 完成静默刷榜与安装确认，全程不涉及任何内存或垃圾清理动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的诱骗话术（后台代码自动匹配 Play 商店控件文本 `"Contains ads"`、`"Rate this app"`、`"SUBMIT"`、`"ACCEPT"`、`"INSTALL"` 并执行连点）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 实现**：APK 全包 `26,390,415` 字节，含 2 个未加壳 DEX（合计 `13,045,840` 字节），全部无障碍引导与自动点击逻辑均以明文 Java 位于 `com.starlight.cleaner.*` 包内（`assets/full_licenses.html` 为 OpenVPN 开源许可文本，另有 1 份内嵌 HTML/JS 资产）。
* **多 `activity-alias` 身份伪装**：包名 `com.building.castle.bster` 与清理工具品牌无关联，Manifest 内并行存在 `AliasLauncher`（`Reward Clean`）、`com.starlight.cleaner.GameLauncher`（`android:label="Solitaire"`，Gdx 纸牌游戏壳）以及 `com.starlight.cleaner.ui.activity.StarActivity`（`android:label="Promotion"`，`excludeFromRecents` 推广入口），构成多入口变脸隐藏。
* **定向商店点击机器人配置与防抖连点**：`res/xml/accessibilityconfig.xml` 声明 `canRetrieveWindowContent="true"` 与 `flagRequestFilterKeyEvents`，但 `android:packageNames` 仅包含 `com.android.settings,com.android.vending`；`AccessibilityFroceService#onAccessibilityEvent` 专门针对 `com.android.vending:id/star5`、`com.android.vending:id/post_review_button`、`SUBMIT`、`ACCEPT`、`INSTALL` 执行 `removeMessages` 防抖与 `1000ms / 2000ms` 延迟连点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of Joker, a spy & premium subscription bot on Google Play（CSIS TechBlog / MalRadar 原始来源分析）](https://medium.com/csis-techblog/analysis-of-joker-a-spy-premium-subscription-bot-on-googleplay-9ad24f044451)
* **真实下载样本**：
  * `Joker-ClickFraud` 实样（SHA-256：`81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker-ClickFraud_81d784ee65a8dc11.apk`（另存及静态审计目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Joker__81d784ee65/静态审计报告.md`）
