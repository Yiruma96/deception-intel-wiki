# [sample] TeaBot_com.stone.observe_767c218b（借反射脱壳在运行期一比一复刻系统无障碍菜单诱导授权）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（`: Add-On` 插件伪装 + `BaseDexClassLoader.pathList` 反射加载二阶段 DEX + 应用内高仿系统无障碍菜单漏斗）
* **活跃时间与地区**：2023 年 6 月活跃变体关联（本机深度实测分析日期 2026-12-06）· 覆盖海外英语用户，其中同源变体 `554e71b4` 混入中文 QQ 邮箱及华为 HMS 诱饵配置，具体感染规模未在单包档案中披露
* **涉事软件与样本**：
  * 核心样本 `767c218b`：伪装应用名 `QR-Code Scanner: Add-On`（包名 `com.stone.observe`，`targetSdk=28`，1 个 DEX 共 `2,007,368` 字节，自签名）；Manifest 幽灵启动入口 `in.makaek.tezbak.KAopneaoniAoiasM`、无障碍服务类 `in.makaek.tezbak.UIDNwaidobaWIODb`、仿系统页 `InioawndOIADNwaiond`、壳类 `com.stone.observe.IRhBiBuZoUrAiZjMfHtTyRrSzYtBaKuAdXcBwWeYqBlRqAuEr` 与反射类 `NQlZrBjUpUkOkHnCwSbWaEx`；无障碍配置 `res/xml/asclllservizio.xml`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`（共声明 35 项权限）；SHA-256 `767c218be4e7d2c99ee9c8b36128ac932d2dac0e3792ce638b804083f75e1096`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_767c218be4e7d2c9.apk`）
  * 同源对比变体 `554e71b4`：伪装应用名 `Document AI Text Recognizer: Add-On`（包名 `com.lbugkgtau.iuzdlpqzr`）；Manifest 幽灵入口 `in.makaek.galbak.KAopneaoniAoiasM`；**NP Manager 南京默认签名证书**（`CN=np, L=南京, ST=江苏, C=中国`，有效期 `2021` 至 `3020`）；混入 22 个 QQ 邮箱（`com.tencent.androidqqmail`）与华为 HMS 资源；另增 `REQUEST_PASSWORD_COMPLEXITY`、`USE_BIOMETRIC`、`USE_FULL_SCREEN_INTENT`、`RECEIVE_MMS`；SHA-256 `554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef`（本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Unclassified_Raw/554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以 `: Add-On` 功能插件名义诱导安装与壳层反射加载

* **行为序列与强迫交互**：
  1. 两枚同源样本分别以 `QR-Code Scanner: Add-On` 与 `Document AI Text Recognizer: Add-On` 命名，采用 TeaBot 家族常见的 `: Add-On` 扩展插件话术，配合一阶段合法工具应用以「需要安装 OCR/扫码附加组件」为由诱导用户安装，借此降低防备并绕过部分系统限制。
  2. 在 `767c218b` 中，`AndroidManifest.xml` 声明的全部 `in.makaek.tezbak.*` 核心类在包内唯一 `classes.dex` 中均不存在；应用启动时由随机超长类名 `com.stone.observe.IRhBiBuZoUrAiZjMfHtTyRrSzYtBaKuAdXcBwWeYqBlRqAuEr#attachBaseContext` 将加密载荷释放至私有目录，并调用 `NQlZrBjUpUkOkHnCwSbWaEx.lazyinflict` 反射改写 `BaseDexClassLoader.pathList`，随后在 `onCreate` 中伪造替身 `Application` 完成二阶段注入。
* **真实诱骗原话 / 界面文案**：

> **【扩展插件名称伪装话术（双变体应用名）】**
> * `"QR-Code Scanner: Add-On"`（二维码扫描器：附加组件）
> * `"Document AI Text Recognizer: Add-On"`（文档 AI 文字识别器：附加组件）

#### 阶段 2：自有页面一比一复刻三星 One UI「无障碍」菜单消解戒心

* **行为序列与强迫交互**：
  1. 真机（`emulator-5556`）实测完整捕捉到 `767c218b` 解密运行后的高仿菜单引导：在恶意应用自有 Activity `com.stone.observe/InioawndOIADNwaiond` 中，界面一比一克隆了三星 One UI 的「Accessibility（无障碍）」设置菜单结构。
  2. 该假页面包含 12 个 UI 节点、562 字符的高密度原生英文设置文案，顶部显示伪装名 `QR-Code Scanner: Add-On`，底部叠加 `Tooltip: You need enable Accessibility` 红色提示条与箭头图标，并高亮引导受害者点击 `[9] View text="Installed services — 5 services" (id=this)`。
  3. 攻击者通过让受害者在恶意 App 内部先完成一次贴近原生「设置」界面视觉与交互习惯的点击，消解随后真正跳入系统设置时的认知摩擦。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍菜单逐字文案（真机 `InioawndOIADNwaiond` XML 直采）】**
> * `"QR-Code Scanner: Add-On"` / `"Accessibility"`（顶部伪装标题与页面名）
> * `"Screen reader — Get spoken audio guidance and special controls that help you navigate without needing to see the screen."`（屏幕阅读器——获取语音音频引导和特殊控制，帮助您在无需查看屏幕的情况下进行导航。）
> * `"Visibility enhancements — Change size, contrast, and colour to meet your needs."`（可见性增强——更改大小、对比度和颜色以满足您的需求。）
> * `"Hearing enhancements — Adjust the audio to help your hearing, or use alternatives like text."`（听力增强——调整音频以辅助您的听力，或使用文本等替代方式。）
> * `"Interaction and dexterity — Enhance or replace touch interactions and other controls."`（互动与敏捷度——增强或替换触控交互及其他控制。）
> * `"Advanced settings — Manage Direct access and other advanced functions."`（高级设置——管理直接访问及其他高级功能。）
> * `"Installed services — 5 services"`（已安装的服务——5 项服务，对应控件 `id=this`）
> * `"About Accessibility"` / `"Contact Us"`（关于无障碍 / 联系我们）
> * `"Tooltip: You need enable Accessibility"`（提示：您需要启用无障碍功能）

![阶段 2 实景（本机实拍）：真机实采高清单帧，展示恶意应用自有页面 InioawndOIADNwaiond 内像素级复刻的三星 One UI Accessibility 设置菜单、Installed services (5 services) 高亮入口及底部红底诱导提示 Tooltip: You need enable Accessibility](../../../../assets/samples/android/767c218be4e7_raw_frame.png)

#### 阶段 3：跳转真实系统无障碍列表、空白描述与拒权后静默退回

* **行为序列与强迫交互**：
  1. 点击假菜单中的 `Installed services` 条目后，应用立即触发跳转进入真实系统设置页 `com.android.settings/Settings$AccessibilitySettingsActivity`，在 `DOWNLOADED APPS` 下展示 `QR-Code Scanner: Add-On (Off)`。跳转后 `+0.8s` 与 `+2.0s` 探针确认页面无外部遮罩（`overlays=0`）或通知横幅。
  2. 进入服务详情页后，界面展示 `Use QR-Code Scanner: Add-On` 与音量键快捷方式开关；由于 `res/xml/asclllservizio.xml` 刻意省略 `android:description` 与 `android:label`，详情页仅显示 `No description provided.`（未提供描述）。
  3. 勾选开关后系统弹出高危全权控制确认框，告知应用可读取屏幕全部内容并代为执行操作。
  4. 真机测试点击 `Deny` 拒权并返回后，在 `+2.0s` 与 `+10.5s` 探针中页面停留在 `NexusLauncherActivity` 桌面，未强制死循环重拉设置页，采用隐蔽持久化策略等待用户再次启动「插件」或由一阶段 Dropper 唤醒。
* **真实诱骗原话 / 界面文案**：

> **【系统服务详情页与高危全权警告弹窗文案（真机 UTG 实采）】**
> * `"Use QR-Code Scanner: Add-On"`（使用 QR-Code Scanner: Add-On）
> * `"No description provided."`（未提供描述。）
> * `"Allow QR-Code Scanner: Add-On to have full control of your device?"`（允许 QR-Code Scanner: Add-On 完全控制您的设备吗？）
> * `"View and control screen — It can read all content on the screen and display content over other apps."`（查看和控制屏幕——它可以读取屏幕上的所有内容并在其他应用上方显示内容。）
> * `"View and perform actions — It can track your interactions with an app or a hardware sensor, and interact with apps on your behalf."`（查看和执行操作——它可以跟踪您与应用或硬件传感器的交互，并代表您与应用交互。）

![阶段 3 实景（本机实拍）：真机 UTG 8 帧全链路实采，依次呈现 Step 1 仿系统引导页、Step 2 系统无障碍列表（+0.8s/+2.0s 无遮罩）、无描述服务详情页、系统全权控制警告弹窗及点击 Deny 后静默返回桌面（+2.0s/+10.5s）](../../../../assets/samples/android/767c218be4e7_utg_storyboard.png)

#### 阶段 4：全权无障碍接管、银行覆盖层注入与敏感信息窃取

* **行为序列与强迫交互**：
  1. 一旦受害者在系统警告框点击 `Allow`，配置文件 `res/xml/asclllservizio.xml` 中预设的全局事件监听（`eventTypes=0xFFFFFFFF`）、全屏窗口内容读取（`canRetrieveWindowContent=true`）与手势模拟（`canPerformGestures=true`）能力即被激活。
  2. 结合 `SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`RECORD_AUDIO` 与包内 4 份 HTML/JS 资产，二阶段核心 `in.makaek.tezbak.*` 可对目标应用发起覆盖层凭据窃取、拦截短信验证码并实施远控操作。
* **真实诱骗原话 / 界面文案**：原文未披露内嵌 HTML/JS 覆盖层具体钓鱼文案。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 容器与组件结构**：`767c218b` 为未加壳标准 APK，含 1 个未加壳 DEX（`2,007,368` 字节），`AndroidManifest.xml` 声明 35 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`，并携带 4 份内嵌 HTML/JS 资产。
* **双层壳与替身反射机理**：
  * Manifest 声明的 `in.makaek.tezbak.*` 组件（启动页、无障碍服务 `UIDNwaidobaWIODb`、短信监听、银行覆盖层）在 `classes.dex` 中均缺失；实际在 `com.stone.observe.IRhBiBuZoUrAiZjMfHtTyRrSzYtBaKuAdXcBwWeYqBlRqAuEr#attachBaseContext` 释放载荷，经 `NQlZrBjUpUkOkHnCwSbWaEx.lazyinflict` 修改 `BaseDexClassLoader.pathList` 并在 `onCreate` 伪造替身 `Application`。
* **无障碍配置与覆盖层隐藏**：
  * 两枚变体均复用标志性意大利语命名配置文件 `res/xml/asclllservizio.xml`，设置 `eventTypes=0xFFFFFFFF`、`flags=0x53`、`canRetrieveWindowContent=true`、`canPerformGestures=true`，同时刻意省略 `android:description` 与 `android:label`。
  * 4 个覆盖层 Activity 均置 `android:label=""`，并附加 `excludeFromRecents=true`、`singleTask` 与 `Theme.NoTitleBar`。
* **跨地域良性噪声投毒（变体 `554e71b4`）**：
  * 使用 NP Manager 南京默认证书（`CN=np, L=南京, ST=江苏, C=中国`，有效期 `2021`–`3020`），并在资源目录中混入 22 个 QQ 邮箱页面（如 `sync_error_network_unavailable_zh_CN.html`、`greeting_card.html`）与华为 HMS 平行视界配置文件（`easygo.json`、`grs_sdk_global_route_config_opendevicesdk.json`），用以稀释静态资源特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库实测逆向与真机 UTG 复现归档）
* **真实下载样本**：
  * 核心样本 `TeaBot` APK（`767c218b`，SHA-256：`767c218be4e7d2c99ee9c8b36128ac932d2dac0e3792ce638b804083f75e1096`）：
    * 样本总库归档：[TeaBot_767c218be4e7d2c9.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TeaBot_767c218be4e7d2c9.apk)
    * 原始样本文件：[TeaBot__767c218be4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__767c218be4.apk)
    * 真机 UTG 实测目录：[TeaBot__767c218be4](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/TeaBot__767c218be4)
  * 同源变体 `TeaBot` 归档包（`554e71b4`，SHA-256：`554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef`）：
    * 样本总库归档：[554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Unclassified_Raw/554e71b4e5d2a172707b51edc8e0e22cba40858b69884e75228c12718c47e1ef.zip)
