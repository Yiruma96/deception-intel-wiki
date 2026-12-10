# [sample] SharkBot 伪装 Play 商店清理应用「LiteCleaner M」一阶段投放器变体样本剖析（218c6e23）

* **攻击类型**：Android 高危权限诱导 · 假清理杀软一阶段投放器（Manifest 零无障碍声明）+ 通知使用权诱导与 `PackageInstaller.Session` 二阶段投递（SharkBot）
* **活跃时间与地区**：2022-11-24 归档 · 曾伪装上架 Google Play 商店 · 单包实样独立剖析（体积 `16,492,770` 字节 / `16.49 MB`，共 `1,204` 个条目，单 `classes.dex`，无加壳、无 `.so`/HTML 资产）
* **涉事软件与样本**：伪装应用名 `LiteCleaner M` · 包名 `com.ltdevelopergroups.litecleaner.m`（`minSdk=21` → `targetSdk=30`，与 `72512e7d`、`fa794793` 为同包名多版本换壳变体） · 签名证书 `CN=Romans Makarovs, C=XX` · 恶意家族 SharkBot（一阶段投放器） · 核心服务组件 `NotificationListener`（`BIND_NOTIFICATION_LISTENER_SERVICE`） · 高危权限（Manifest 实测含 `33` 项，不含 `BIND_ACCESSIBILITY_SERVICE`）含 `REQUEST_INSTALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`QUERY_ALL_PACKAGES`、`BIND_NOTIFICATION_LISTENER_SERVICE` · 原分析报告记录的 DEX 能力 `package_installer_session`、`notif_listener_jump`、`dynamic_dex_loader`、`a11y_find_by_text`、`webview_js_interface` · SHA-256 `218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_218c6e2327c8_218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_218c6e2327c83421.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高拟真清理杀软外衣上架与功能展示

* **行为序列与强迫交互**：
  1. 样本以手机清理与杀毒工具 `LiteCleaner M`（`com.ltdevelopergroups.litecleaner.m`）外衣分发并曾上架 Google Play 商店，包体高达 `16.49 MB`（`1,204` 个条目）。据原逆向分析记录，其内嵌 `25` 套商业级 Lottie 动画（含 `antivirus_result.json`、`battery_scan.json`、`blue_done.json` 等）与 `80` 条精细诱导文案，以规避商店上架审核并博取用户信任。
  2. 真机运行主页显示内存占用 `40%`、存储占用 `8%`，提供 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六项功能图标；个人页展示 `"LiteCleaner M has protected your phone 1 day(s)"` 盾牌横幅及 `Settings`、`Feedback`、`Upgrade`、`Share`、`Like us on Facebook` 等常规菜单项。
* **真实诱骗原话 / 界面文案**：

> **【真机实测主界面与个人页文案】**
> * `"LiteCleaner M"` / `"Memory used"` / `"Storage used"`（应用名 / “已用内存” / “已用存储”）
> * `"Junk files"` / `"CPU Cooler"` / `"Phone boost"` / `"Antivirus"` / `"Power Saving"` / `"Game Booster"`（“垃圾文件” / “CPU 降温” / “手机加速” / “杀毒” / “省电” / “游戏加速”）
> * `"LiteCleaner M has protected your phone 1 day(s)"`（“LiteCleaner M 已保护您的手机 1 天”）

![阶段 1 实景 1（本样本实采）：LiteCleaner M 主界面实拍，蓝色头部含盾牌图标，显示内存占用 40%、存储 8% 及六项清理功能图标](../../../../assets/samples/android/218c6e2327c8_emu_step1.png)

![阶段 1 实景 2（本样本实采）：LiteCleaner M 个人中心页实拍，盾牌横幅宣称已保护手机 1 天，下方列出 Settings、Feedback、Upgrade、Share、Like us on Facebook 菜单](../../../../assets/samples/android/218c6e2327c8_emu_step2.png)

#### 阶段 2：借「一键清理垃圾通知」诱开通知使用权

* **行为序列与强迫交互**：
  1. 在正常清理功能掩护下，据原分析报告记录，应用内以「清理垃圾通知」为借口，引导用户点击 `"Enable now"` 触发通知使用权跳转（`notif_listener_jump`）。
  2. 一旦用户授予 `NotificationListener`（`BIND_NOTIFICATION_LISTENER_SERVICE`）权限，应用即可后台监听通知栏消息，窃取银行短信 OTP 验证码与推送回复内容。
* **真实诱骗原话 / 界面文案**：

> **【原分析报告记录的通知使用权诱导文案】**
> * `Notificationbarcleanup_Guide1`: `"Sort out spam notifications and clear them in one tap"`（“整理垃圾通知并一键清除”）
> * 按钮文案：`"Enable now"`（“立即启用”）

#### 阶段 3：`PackageInstaller.Session` 投递二阶段 SharkBot 载荷

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中不声明 `BIND_ACCESSIBILITY_SERVICE`，而是在申请 `REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`QUERY_ALL_PACKAGES` 等 `33` 项权限后，借助 `package_installer_session` 与 `dynamic_dex_loader` 以插件或功能更新名义引导安装二阶段完整 SharkBot ATS 银行木马。
  2. 原分析报告亦记录其包内预埋了无障碍引导语料（见下方引用），为后续二阶段启用无障碍自动填单与转账铺路。
* **真实诱骗原话 / 界面文案**：

> **【原分析报告记录的预埋无障碍引导语料】**
> * `accessibility_service_description`: `"Tap on top right use to Accessiblility service."`（“点击右上角以使用无障碍服务。”）
> * `accessibility_setting_permission`: `"Grant permission to use accessibility service"`（“授予权限以使用无障碍服务”）

---

### 真实样本静态逆向与代码对抗特征

* **二进制实测特征**：APK 共 `1,204` 个条目、体积 `16,492,770` 字节（`16.49 MB`），仅含 `1` 个 `classes.dex`，无 `.so` 或 HTML 资产、无加壳；证书署名为 `CN=Romans Makarovs, C=XX`。
* **清单权限与同源多版本换壳**：`AndroidManifest.xml` 声明 `BIND_NOTIFICATION_LISTENER_SERVICE` 及 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS` 等共 `33` 项权限，不含 `BIND_ACCESSIBILITY_SERVICE`；与 `72512e7d`（`15.6 MB`）、`fa794793`（`15.64 MB`）共享包名 `com.ltdevelopergroups.litecleaner.m`，属同源多版本换壳投放器变体。
* **证据边界说明**：在后续磁盘静态元信息索引复核中，Manifest 权限列表与 `password` 字符串命中已获直接印证；原分析报告中提及的 `25` 套 Lottie 动画计数及 `accessibility_service_description` 等引导串在最小化元数据摘要中未逐条复显，按原始分析档案记录予以保留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案为本地捕获安装包独立静态与实测剖析档案，未关联外部单篇网页报告。
* **真实下载样本**：
  * 完整 SHA-256：`218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_218c6e2327c8_218c6e2327c8342192dc58c6e793fc3d5cba7f15e4b2f188c98cd4ba48bf244a.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_218c6e2327c83421.apk`
