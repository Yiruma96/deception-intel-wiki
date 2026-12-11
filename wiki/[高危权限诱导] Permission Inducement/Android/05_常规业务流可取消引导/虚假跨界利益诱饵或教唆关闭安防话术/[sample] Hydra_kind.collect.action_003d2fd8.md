# [sample] Hydra 银行木马伪装 HD Video Player 诱导无障碍与拒权反复重拉设置页（kind.collect.action / 003d2fd8）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装影音播放器诱导无障碍权限 + 拒权后持续重拉无障碍设置页
* **活跃时间与地区**：2024 年 7 月 19 日首次捕获（样本时间戳 `2024-07-19 11:52:15`）· 英文引导界面面向海外用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（标签 `apk, bankbot, banker, dropper, hqwar, Hydra, signed`；隶属事件 `[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马`）
  * **伪装应用与包名**：显示名 `HD Video Player`，原始样本文件名 `49251_Video_Player.apk`，外壳包名 `kind.collect.action`（内部核心类命名空间使用 `deal.average.off.*`，`minSdk=19` / `targetSdk=24`）
  * **核心特权组件**：无障碍服务 `deal.average.off.bot.components.injects.system.InjAccessibilityService`、覆盖层注入组件 `deal.average.off.core.injects_core.Screen` / `Worker`、短信劫持 `ComposeSmsActivity` / `HeadlessSmsSendService`、SOCKS5 代理 `Socks5ProxyService`、录屏 `ScreencastService`、保活调度 `PeriodicJobService`
  * **声明高危权限（Manifest 共 24 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等
  * **SHA-256**：`003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_003d2fd8ef8f_003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_003d2fd8ef8fc9d4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装安装

* **行为序列与强迫交互**：
  1. 恶意程序以常见多媒体工具名义包装为 `49251_Video_Player.apk`（桌面显示名 `HD Video Player`，体积 `4,817,489` 字节），借助 `targetSdk=24` 降低高版本权限限制。
* **真实诱骗原话 / 界面文案**：原文未披露外部投递下载页面话术。

#### 阶段 2：假冒 HD Video Player 三步引导与拒权后重拉无障碍设置页

* **行为序列与强迫交互**：
  1. 启动后进入权限引导页（`PermissionsActivity`），白底页面上方展示红底白色播放三角图标（`HD Video Player`），提示“为使应用正常运行，请激活无障碍服务”，并列出 3 步指引诱导点击底部蓝色 `GO TO SETTINGS` 按钮。
  2. 真机 UTG 动态实测（`7` 帧完整流转）显示：点击按钮后直接跳转至系统 `Accessibility` 列表（`DOWNLOADED APPS` 中 `HD Video Player` 为 `Off`），进入服务详情页后可见 `Use HD Video Player`、`HD Video Player shortcut` 开关及 `No description provided.`（未提供服务描述）。
  3. 触发系统高风险权限确认弹窗询问是否允许 `HD Video Player` 完全控制设备；当用户点击 `Deny` 拒绝并返回时，应用在 `2.0` 秒内重新拉起系统无障碍设置列表（`RELAUNCHED_A11Y_SETTINGS`），对用户形成持续性引导施压。
* **真实诱骗原话 / 界面文案**：

> **【假冒 HD Video Player 三步无障碍引导页文案】**
> * `"Activate accessibility services for the correct application work:"`（为使应用正常运行，请激活无障碍服务：）
> * `"Step 1. - Go to Settings"`（第 1 步 - 前往设置）
> * `"Step 2. - Open \"Downloaded Services\" menu"`（第 2 步 - 打开“已下载的服务”菜单）
> * `"Step 3. - Activate services for the HD Video Player"`（第 3 步 - 为 HD Video Player 激活服务）
> * `"Enjoy your new opportunities"`（尽享您的全新体验）
> * `"GO TO SETTINGS"`（前往设置）

![阶段 2 实景 1（本机实拍）：假冒 HD Video Player 红白播放图标三步无障碍引导单帧画面](../../../../assets/samples/android/003d2fd8ef8f_raw_frame.png)

![阶段 2 实景 2（本机实拍）：7 帧真机 UTG 流转图，呈现引导页跳转系统无障碍列表、服务详情、完全控制弹窗及点击 Deny 后重新拉起无障碍设置的持久化施压行为](../../../../assets/samples/android/003d2fd8ef8f_utg_storyboard.png)

#### 阶段 3：高危权限与设备管理器提权

* **行为序列与强迫交互**：
  1. 样本声明请求 `BIND_DEVICE_ADMIN` 设备管理器、悬浮窗（`SYSTEM_ALERT_WINDOW`）、电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）及未知来源应用安装（`REQUEST_INSTALL_PACKAGES`）权限，配合 `PeriodicJobService` 实现保活与防卸载加固。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面引导文案。

#### 阶段 4：内嵌 WebView 覆盖层窃密、短信拦截与代理录屏

* **行为序列与强迫交互**：
  1. 借助内嵌的 `15` 份 HTML/JS 资产、`deal.average.off.core.injects_core.Screen` / `Worker` 与 `InjAccessibilityService` 实施覆盖层凭据窃取（DEX 语义关键词命中 `password`、`pin`、`otp`、`seed`、`overlay`、`security`、`verify`、`loan`、`credit`）。
  2. 通过 `ComposeSmsActivity` 与 `HeadlessSmsSendService` 读取及静默发送短信拦截验证码，并配合 `ScreencastService` 录屏与 `Socks5ProxyService` 建立代理通道完成远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层内具体钓鱼弹窗文本。

---

### 真实样本静态逆向与代码对抗特征

* **包体与字节码实证**：APK 体积 `4,817,489` 字节，未加壳（无商用加壳特征），含 `1` 个明文 `classes.dex`（`3,405,724` 字节）及 `15` 份内置 HTML/JS 资产，`AndroidManifest.xml` 声明 `24` 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`；无障碍服务未配置独立 XML 文件。
* **类名随机化混淆与包名分离**：外壳包名为 `kind.collect.action`，而核心组件位于 `deal.average.off.*` 命名空间，并生成大量随机驼峰混排 Activity 类名以干扰静态特征匹配；且静态提取未见明文外联 URL（推测 C2 配置经加密或位于原生资源中）。
* **核心组件拓扑**：
  * **Activities（混淆及核心节点）**：`deal.average.off.UTmEgQzJwZlKnNoIdMcUxBm`、`deal.average.off.SCaSdTfQfQoPrJsHiEgApKeSyTsOhBrKuXdCoHzYsOy`、`deal.average.off.EXcAwEsRyXxHgJlEh`、`deal.average.off.GMtYaKrEzHcAnAmLdRmQz`、`deal.average.off.DFeQpIiBzQnBhCsZiOrWpOkQpHkRxCsRoItXeCjNnRjNaNdEtXhRlYd`、`deal.average.off.NOuKfFoGeZcGi`、`deal.average.off.BElEeCpTmBdEwAp`、`deal.average.off.core.injects_core.Screen`、`deal.average.off.DCyUbKeQwSyDqSbUrLkMgMdOgNuRiIuUpPwPiDkPtYdUiOpDnHoOwKt`、`deal.average.off.bot.sms.ComposeSmsActivity`、`deal.average.off.UJnQnLpBlWtJzFkWyGfBeCcCfBtNtErAePdNjMmOmBcJkHlTiCr`、`deal.average.off.FAyJlNiRmQtCqMuTiXoJzIrFqZxDiZgQbSd`
  * **Services**：`deal.average.off.core.PeriodicJobService`、`deal.average.off.bot.components.injects.system.InjAccessibilityService`、`deal.average.off.bot.sms.HeadlessSmsSendService`、`deal.average.off.core.injects_core.Worker`、`deal.average.off.bot.components.socks5.Socks5ProxyService`、`deal.average.off.bot.components.screencast.ScreencastService`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（003d2fd8ef8f...）](https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/](https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/)
  * SHA-256：`003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_003d2fd8ef8f_003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip`（密码 `infected`）与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_003d2fd8ef8fc9d4.apk`
  * 扩展落盘与 UTG 目录：`corpus/samples/unpacked/003d2fd8ef8fc9d4/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__003d2fd8ef`
