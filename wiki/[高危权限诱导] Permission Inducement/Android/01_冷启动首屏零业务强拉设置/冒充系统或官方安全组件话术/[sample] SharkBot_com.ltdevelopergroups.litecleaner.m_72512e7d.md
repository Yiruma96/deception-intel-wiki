# [sample] SharkBot 伪装清理应用「LiteCleaner M」通知监听诱导与预置无障碍消解话术样本剖析（72512e7d）

* **攻击类型**：Android 高危权限诱导 · 假清理杀软伪装 + 通知使用权（`NotificationListenerService`）诱导截获验证码 + 预置无障碍系统警告消解文案 + `PackageInstaller.Session` 二阶段投放（SharkBot）
* **活跃时间与地区**：2022 年 9 月首次捕获（MalwareBazaar）· 面向英文 Android 用户群 · 单包实样独立剖析（包体 `15.6 MB`，单 DEX，共 `1,040` 个条目，无加壳、无 `.so`）
* **涉事软件与样本**：伪装应用名 `LiteCleaner M`（无障碍配置文案冒称 `Super Cleaner` 与 `Clean master`） · 包名 `com.ltdevelopergroups.litecleaner.m`（`targetSdk=30`） · 恶意家族 SharkBot · 核心特权组件 `com.ltdevelopergroups.litecleaner.m.service.NotificationListener`（`NotificationListenerService`） · 清单与权限命中 `BIND_NOTIFICATION_LISTENER_SERVICE`、`BIND_JOB_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（实测 Manifest 未声明 `BIND_ACCESSIBILITY_SERVICE`，但资源内预置 `res/xml/accessibility_service_config.xml`） · DEX 敏感 API `ACTION_NOTIFICATION_LISTENER_SETTINGS`、`PackageInstaller$Session`、`DexClassLoader`、`findAccessibilityNodeInfosByText`、`KeyguardManager`、`WebView.addJavascriptInterface` · SHA-256 `72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_72512e7de809_72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_72512e7de8099e66.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高拟真清理杀软外壳伪装与主页信任构建

* **行为序列与强迫交互**：
  1. 样本以轻量化系统清理与省电优化应用 `LiteCleaner M`（`com.ltdevelopergroups.litecleaner.m`）外衣上架分发，包内嵌入 `assets/antivirus_result.json` 与 `assets/battery_blue.json` Lottie 动画资产，营造“正在执行病毒查杀与电池优化”的拟真界面效果。
  2. 真机运行后，应用主页显示内存占用 `41%`、存储占用 `7%` 及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六大功能图标，顶部设快捷切换栏，底部为 `Home`、`Toolbox`、`Personal` 导航；个人页显示盾牌横幅 `"LiteCleaner M has protected your phone 1 day(s)"`，强化安全工具信任感。
* **真实诱骗原话 / 界面文案**：

> **【主界面与个人页伪装展示文案】**
> * `"LiteCleaner M"` / `"Memory used"` / `"Storage used"`（应用名 / “已用内存” / “已用存储”）
> * `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`（“垃圾文件” / “CPU 降温” / “手机加速” / “杀毒” / “省电” / “游戏加速”）
> * `"LiteCleaner M has protected your phone 1 day(s)"`（“LiteCleaner M 已保护您的手机 1 天”）

![阶段 1 实景 1（本样本实采）：LiteCleaner M 主界面实拍，显示内存占用 41%、存储 7% 及垃圾清理、降温、加速、杀毒等功能入口](../../../../assets/samples/android/72512e7de809_emu_step1.png)

![阶段 1 实景 2（本样本实采）：LiteCleaner M 个人中心页实拍，盾牌横幅宣称已保护手机 1 天，下方列出 Settings、Feedback、Upgrade、Share 等菜单项](../../../../assets/samples/android/72512e7de809_emu_step2.png)

#### 阶段 2：「一键清理垃圾通知」话术诱开通知使用权

* **行为序列与强迫交互**：
  1. 样本以整理并一键清除通知栏垃圾消息为低心理门槛诱饵，向用户展示通知清理卡片。
  2. 用户点击 `"Enable now"` 按钮后，应用调用 `ACTION_NOTIFICATION_LISTENER_SETTINGS` 跳转至系统通知使用权设置页，诱导用户授予 `NotificationListener`（`BIND_NOTIFICATION_LISTENER_SERVICE`）权限，从而在不触碰 `READ_SMS` 审核红线的前提下，静默读取并取消银行短信与 App 推送中的 2FA 验证码通知，并具备自动回复恶意链接的能力。
* **真实诱骗原话 / 界面文案**：

> **【通知使用权诱导界面逐字原文】**
> * `Notificationbar_Spamnotification`: `"Spam notifications:"`（“垃圾通知：”）
> * `Notificationbarcleanup_Guide1`: `"Sort out spam notifications and clear them in one tap"`（“整理垃圾通知并一键清除”）
> * `Notificationbarcleanup_RightNow`: `"Enable now"`（“立即启用”）

#### 阶段 3：资源预置无障碍引导文案与系统警告消解话术

* **行为序列与强迫交互**：
  1. 实测该 APK 的 `AndroidManifest.xml` 并未注册 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`（属于以通知监听与释放二阶段载荷为主的投放器壳），但包内仍完整保留 `res/xml/accessibility_service_config.xml` 与对应 `resources.arsc` 引导文案，为二阶段载荷或同套模板激活无障碍铺路。
  2. 该预置说明文段直接指导用户点击右上角开启无障碍开关，将其包装为“深度清理隐藏垃圾、休眠耗电应用”，并预先声明开启时“必须接受 Android 系统警告”，企图提前消解系统风险警示弹窗；文案中亦保留了跨品牌抄袭破绽（冒称 `"Super Cleaner"` 与 `"Clean master"`）以及刻意错拼词（`Accessiblility`、`warinings`、`orther`）。
* **真实诱骗原话 / 界面文案**：

> **【包内预置 `accessibility_service_description` 逐字原文（含错拼与冒名字符）】**
> * `"Tap on top right use to Accessiblility service."`（“点击右上角以使用无障碍服务。”）
> * `"This will allow Super Cleaner to:"`（“这将允许 Super Cleaner：”）
> * `"- Deep clean hidden junk"`（“- 深度清理隐藏垃圾”）
> * `"- Hibernate draining apps"`（“- 休眠耗电应用”）
> * `"You will have to accept Android system warinings when enabling Accessibility service. Clean master will not use these for any orther purpose than listed here."`（“开启无障碍服务时你必须接受 Android 系统警告。Clean master 不会将其用于此处列明之外的任何其他用途。”）
>
> **【辅助授权按钮文案】**
> * `accessibility_setting_permission`: `"Grant permission to use accessibility service"`（“授予权限以使用无障碍服务”）

#### 阶段 4：`PackageInstaller$Session` 释放二阶段木马与 ATS 盗刷

* **行为序列与强迫交互**：
  1. 结合清单中的 `REQUEST_INSTALL_PACKAGES` 与 DEX 内的 `PackageInstaller$Session`、`DexClassLoader`，样本在端内通过会话安装机制绕过常规安装拦截，释放或动态加载二阶段 SharkBot 自动转账系统（ATS）载荷。
  2. 配合已窃取的通知栏银行 2FA 验证码与后续自动填单操作，在目标手机银行应用内实施资金盗刷。
* **真实诱骗原话 / 界面文案**：本阶段为后台静默投放与动态加载执行，原文未披露额外诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与权限实证边界**：样本为 `15.6 MB` 单 DEX APK（`1,040` 个条目，无加壳、无 `.so` 动态库）；Manifest 实测含 `BIND_NOTIFICATION_LISTENER_SERVICE`、`BIND_JOB_SERVICE`，且命中 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS`，**不含 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService` 声明**（`resources.arsc` 与 `res/xml/accessibility_service_config.xml` 为预置资源模板；字符串命中 `password`，无实测 UI 密码弹窗组件）。
* **DEX 行为 API 与动效资产**：检出 `ACTION_NOTIFICATION_LISTENER_SETTINGS`、`PackageInstaller$Session`、`DexClassLoader`、`findAccessibilityNodeInfosByText`、`KeyguardManager`、`WebView.addJavascriptInterface`，以及 Lottie 资产 `assets/antivirus_result.json`、`assets/battery_blue.json`。
* **多品牌套壳与拼写对抗**：应用桌面名为 `LiteCleaner M`，无障碍说明资源却冒用 `Super Cleaner` 与 `Clean master`，并带有 `Accessiblility`、`warinings`、`orther` 等拼写变形。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e）](https://bazaar.abuse.ch/sample/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e)
* **真实下载样本**：
  * MalwareBazaar 链接：https://bazaar.abuse.ch/sample/72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e
  * 完整 SHA-256：`72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_72512e7de809_72512e7de8099e66beb9b4395b8c4a5c1dfd413c85977a31480ff8bd68b2ca6e.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_72512e7de8099e66.apk`
