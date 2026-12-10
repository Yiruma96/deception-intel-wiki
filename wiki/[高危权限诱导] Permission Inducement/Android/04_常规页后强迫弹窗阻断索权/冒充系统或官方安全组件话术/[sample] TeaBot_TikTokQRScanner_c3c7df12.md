# [sample] TeaBot_TikTokQRScanner_c3c7df12（改包 TikTok 伪装二维码扫描器 + 五空白 Activity 标签 + 加密 mitggS.json 反射注入）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（合法应用代码库重打包伪装 + 仿系统无障碍菜单漏斗 + 加密 JSON 反射加载二阶段远控）
* **活跃时间与地区**：2022 年收录在野样本（源自 MalwareBazaar 2022–2026 样本池，本机分析日期 2026-12-06）· 具体投放地区与受害规模未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `QR-Code Scanner: Add-On`（Manifest 包名 `com.bracket.original`，体积 `1,255,453` 字节）；恶意家族 `TeaBot`（归属 `Anatsa / TeaBot`）；底层盗用代码库 `com.ss.android.ugc.*`（TikTok 源码结构）；二阶段异源注入组件包名 `in.makaek.tezbak`（静态记录亦见前缀 `in.makaek.tezba`）；加密载荷资产 `mitggS.json`；高仿系统页 Activity `InioawndOIADNwaiond`；声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`）；SHA-256 `c3c7df127552aa2594ad335d7cc955cb1274cc322455a89b1856a2adf9f83ded`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_c3c7df127552aa25.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：二维码插件伪装、TikTok 重打包与加密资产反射加载

* **行为序列与强迫交互**：
  1. 样本以实用工具附加组件 `QR-Code Scanner: Add-On` 为外壳，底层直接复用 `com.ss.android.ugc.*`（TikTok）代码库进行改头换面，试图混淆来源归属。
  2. `AndroidManifest.xml` 中预埋了无标签、无说明的无障碍服务声明，但真实引导界面与恶意核心并不在静态明文代码中，而是在运行期解密包内资产 `mitggS.json`，再通过 `DexClassLoader` 反射注入包名为 `in.makaek.tezbak` 的二阶段远控组件。
* **真实诱骗原话 / 界面文案**：原文未披露投递渠道或宿主安装引导页具体话术。

#### 阶段 2：应用内高仿系统「无障碍」菜单诱导点击跳转

* **行为序列与强迫交互**：
  1. 样本启动并加载二阶段界面后，在自有 Activity `InioawndOIADNwaiond` 中渲染出高度仿冒三星 One UI 风格的「Accessibility」设置菜单，顶部显示自身伪装名 `QR-Code Scanner: Add-On`。
  2. 页面内完整复刻 `Screen reader`、`Visibility enhancements`、`Hearing enhancements`、`Interaction and dexterity`、`Advanced settings`、`Installed services（5 services）`、`About Accessibility` 与 `Contact Us` 条目，并在底部叠加灰圈右箭头图标与红底提示条 `Tooltip: You need enable Accessibility`。
  3. 当受害者按指引点击伪造列表中的 `Installed services` 条目（真机实测点击坐标 `[240, 900]`）时，应用随即调起系统设置跳转到真实 Android 无障碍列表页，利用「已在系统设置内部操作」的错觉消解戒心。
* **真实诱骗原话 / 界面文案**：

> **【应用内高仿系统无障碍菜单文案（真机 UTG 实采 `InioawndOIADNwaiond`）】**
> * `"QR-Code Scanner: Add-On"`（顶部标题：二维码扫描器附加组件）
> * `"Accessibility"`（页面标题：无障碍）
> * `"Screen reader — Get spoken audio guidance and special controls that help you navigate without needing to see the screen."`（屏幕阅读器——获取语音音频引导和特殊控制，帮助您在无需查看屏幕的情况下进行导航。）
> * `"Visibility enhancements — Change size, contrast, and colour to meet your needs."`（可见性增强——更改大小、对比度和颜色以满足您的需求。）
> * `"Hearing enhancements — Adjust the audio to help your hearing, or use alternatives like text."`（听力增强——调整音频以辅助您的听力，或使用文本等替代方式。）
> * `"Interaction and dexterity — Enhance or replace touch interactions and other controls."`（互动与敏捷度——增强或替换触控交互及其他控制。）
> * `"Advanced settings — Manage Direct access and other advanced functions."`（高级设置——管理直接访问及其他高级功能。）
> * `"Installed services — 5 services"`（已安装的服务——5 项服务）
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 2 实景（本机实拍）：真机 UTG 实采高清单帧，显示恶意应用自有 Activity InioawndOIADNwaiond 伪造的 QR-Code Scanner: Add-On 系统风格 Accessibility 菜单与底部红底诱导条 Tooltip: You need enable Accessibility](../../../../assets/samples/android/c3c7df127552_raw_frame.png)

#### 阶段 3：系统无障碍列表跳转、无描述服务详情与拒权后静默降级

* **行为序列与强迫交互**：
  1. 点击假菜单的 `Installed services` 后，设备跳入系统 `Accessibility` 列表页，在 `DOWNLOADED APPS` 栏下展示处于关闭状态的 `QR-Code Scanner: Add-On (Off)`；跳后 `+0.8s` 与 `+2.0s` 探针确认页面停留且未叠加外部遮罩或通知横幅。
  2. 进入服务详情页后，界面展示 `Use QR-Code Scanner: Add-On` 开关与 `QR-Code Scanner: Add-On shortcut (Hold volume keys)` 快捷方式；由于无障碍服务自身未设 `android:label` 且配置缺失 `android:description`，详情页仅显示 `No description provided.`（未提供任何用途说明）。
  3. 尝试开启开关后，系统弹出无障碍完全控制警告框，提示该应用可读取屏幕全部内容并在其他应用上方显示内容、跟踪交互并代为执行操作（提供 `Allow` 与 `Deny` 选项）。
  4. 真机动态实测点击 `Deny` 拒绝授权后，应用在 `+2.0s` 与 `+10.5s` 均安静退回手机桌面，未实施强制重拉设置页或死循环骚扰，呈现静默停留/降级特征以规避动态暴力循环检测。
* **真实诱骗原话 / 界面文案**：

> **【系统服务详情页与全权控制警告弹窗实录（真机 UTG 实采）】**
> * `"Use QR-Code Scanner: Add-On"`（使用 QR-Code Scanner: Add-On）
> * `"QR-Code Scanner: Add-On shortcut — Hold volume keys"`（QR-Code Scanner: Add-On 快捷方式——按住音量键）
> * `"No description provided."`（未提供描述。）
> * `"Allow QR-Code Scanner: Add-On to have full control of your device?"`（允许 QR-Code Scanner: Add-On 完全控制您的设备吗？）
> * `"View and control screen — It can read all content on the screen and display content over other apps."`（查看和控制屏幕——它可以读取屏幕上的所有内容并在其他应用上方显示内容。）
> * `"View and perform actions — It can track your interactions with an app or a hardware sensor, and interact with apps on your behalf."`（查看和执行操作——它可以跟踪您与应用或硬件传感器的交互，并代表您与应用交互。）

![阶段 3 实景（本机实拍）：真机 UTG 9 帧全链路实采，完整记录从高仿无障碍引导页（Step 1–2）点击 Installed services 跳入系统无障碍列表（Step 3 及 +0.8s/+2.0s 探针）、无描述服务详情页、系统全权控制警告弹窗到点击 Deny 后静默回落桌面（+2.0s/+10.5s）的全过程](../../../../assets/samples/android/c3c7df127552_utg_storyboard.png)

#### 阶段 4：二阶段远控授权后的屏幕控制、安装释放与短信窃密

* **行为序列与强迫交互**：
  1. 一旦用户在前序弹窗中点击 `Allow` 授出全权控制无障碍能力，由 `mitggS.json` 反射注入的二阶段组件即可调用 `AccessibilityNodeInfo` 与 `AccessibilityService` 读取全屏内容并模拟手势操作。
  2. 结合 Manifest 声明的 `QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES` 以及内嵌的 4 份 HTML/JS 资产，载荷具备开展跨应用覆盖层钓鱼、短信拦截转发及后续应用投递的能力。
* **真实诱骗原话 / 界面文案**：原文未披露内嵌 HTML/JS 覆盖层具体钓鱼文案。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 容器与权限面**：本地实测为未加壳标准 APK，含 1 个未加壳 DEX 文件（`1,948,404` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 35 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`，并内嵌 4 份 HTML/JS 资产。
* **多源异构包名与重打包伪装**：
  * 底层混入 `com.ss.android.ugc.*` TikTok 代码库伪装架构；Manifest 声明包名为 `com.bracket.original`，而运行期解密 `mitggS.json` 经 `DexClassLoader` 反射注入的二阶段组件包名为 `in.makaek.tezbak`，制造内外归属割裂。
* **空标签与缺省配置对抗**：
  * 5 个 Activity 与无障碍服务均采用 `android:label=""` 空白标签以隐匿/挤出提示文本。
  * 无障碍服务配置同时缺失 `android:description`、`android:label` 与 `android:settingsActivity`，导致系统无障碍列表回落显示应用名与包名，且详情页无任何用途描述。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `TeaBot` APK（SHA-256：`c3c7df127552aa2594ad335d7cc955cb1274cc322455a89b1856a2adf9f83ded`）：
    * 样本总库归档：[TeaBot_c3c7df127552aa25.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_c3c7df127552aa25.apk)
    * 原始样本文件：[TeaBot__c3c7df1275.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__c3c7df1275.apk)
    * 真机 UTG 实测目录：[TeaBot__c3c7df1275](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/TeaBot__c3c7df1275)
