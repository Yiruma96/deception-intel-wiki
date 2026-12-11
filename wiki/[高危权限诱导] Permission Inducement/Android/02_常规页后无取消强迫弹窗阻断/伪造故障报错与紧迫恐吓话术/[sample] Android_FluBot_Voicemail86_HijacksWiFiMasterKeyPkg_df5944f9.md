# [sample] Android_FluBot_Voicemail86_HijacksWiFiMasterKeyPkg_df5944f9（FluBot 语音信箱木马 Voicemail86 借 Action Required 分步弹窗诱导无障碍与短信蠕虫传播案）

* **攻击类型**：高危权限诱导 · Android 短信蠕虫与银行木马（假冒语音信箱 `Voicemail` 诱导开启 `AccessibilityService` + 全套短信读写/发送/广播权限扩散 + `device_admin_reset_pwd` 与 `DexClassLoader` 动态加载）
* **活跃时间与地区**：首次捕获日期 `2021-11-26` · 国际英文语区分发（界面全英文 `Voicemail` / `Action Required (1/2)`） · 单包实样取证（文件体积 `5,226,532` 字节，单 DEX 架构）
* **涉事软件与样本**：伪装应用名 `Voicemail`；原始交付文件名 `Voicemail86.apk`；早期档案记录包名 `com.snda.wifilocating`（`TargetSDK 28`）；恶意家族 `FluBot`；签名证书 `META-INF/APKEASYT.RSA`（APK Easy Tool 默认签名特征；早期档案曾标注泄露 AOSP 密钥）；无障碍描述 `- Voicemail -`；Manifest 实测声明 `22` 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES` 等；早期摘要口径 `16` 项）；DEX 高危原语含 `device_admin_reset_pwd`、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface`；APK SHA-256 `df5944f9190614f04a8818a50438dfaf3339fa95289cdc0af54f8f239eb253fd`（加密归档 ZIP SHA-256 `63b0c7c03895cd7217da2a8d42e510eae97001e4544c33bfb933c25e429b945d`）；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot_df5944f91906_df5944f9190614f04a8818a50438dfaf3339fa95289cdc0af54f8f239eb253fd.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_df5944f9190614f0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒语音信箱（Voicemail）短信引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以“收到新语音信箱留言需安装应用收听”为由，通过短信钓鱼链接向英文区用户投递 `Voicemail86.apk`。
  2. 样本对外展示为英文工具 `Voicemail`，早期情报记录指出该变体通过盗用高装机量第三方合法应用包名（`com.snda.wifilocating`）来规避基于纯包名信誉库的查杀策略。
* **真实诱骗原话 / 界面文案**：原文未披露短信引流阶段的具体短信正文。

#### 阶段 2：端内弹出「Action Required (1/2)」强制分步引导开启无障碍服务

* **行为序列与强迫交互**：
  1. 受害者安装并打开 `Voicemail` 后，应用顶部显示紫色 `Voicemail` 标题栏，屏幕中央立刻弹出标题为 `Action Required ( 1/2 )` 的模态引导对话框，不提供常规功能入口或拒绝降级按钮（仅右下角提供 `OK` 按钮）。
  2. 弹窗文本直白宣称“要完成安装，必须开启 Voicemail 的无障碍服务”，并分两段给出详细点击路径指引：点击 `OK` 前往系统设置，向下滚动找到 `"Voicemail"` 并点击开启；若列表中未直接出现，则点击 `"Downloaded / Installed services"` 再选择 `"Voicemail"`。
* **真实诱骗原话 / 界面文案**：

> **【本样本模拟器实采首屏阻塞引导弹窗文案】**
> * `"Action Required ( 1/2 )"`（“需要执行操作 (1/2)”）
> * `"To install you must turn on the accessibility service for "Voicemail"."`（“要完成安装，您必须为 "Voicemail" 开启无障碍服务。”）
> * `"Click "OK" to go to the settings and then scroll until you find "Voicemail" and click to turn on the accessibility service."`（“点击“确定”前往设置，然后向下滚动直到找到 "Voicemail" 并点击开启无障碍服务。”）
> * `"If you do not find it click on "Downloaded / Installed services" and then click on "Voicemail"."`（“如果未找到，请点击“已下载/已安装的服务”，然后点击 "Voicemail"。”）

![阶段 2 实景（本样本模拟器实采）：Voicemail 应用弹出 Action Required (1/2) 分步无障碍开启引导弹窗](../../../../assets/samples/android/df5944f91906_emu_step1.png)

#### 阶段 3：系统无障碍列表跨窗催权与后台保活授权

* **行为序列与强迫交互**：
  1. 受害者点击 `OK` 后跳转至系统无障碍服务列表，样本注册的无障碍服务描述仅留 `- Voicemail -`，掩饰真实监控意图。
  2. 在系统无障碍设置页流转过程中，攻击序列在系统设置上方顶部叠加跨窗通知/提示卡片（如 `Update / Attention required`）并触发后台常驻运行授权框（`Let app always run in background?`），持续催促用户放行无障碍与后台保活权限；若用户返回未开启则继续阻断回跳。
* **真实诱骗原话 / 界面文案**：

> **【跨窗催权通知卡与后台保活弹窗参照（同序列实机界面）】**
> * `"Update / Attention required"`（“更新 / 需要注意”）
> * `"Let app always run in background? Allowing Install-app to always run in the background may reduce battery life."`（“允许应用始终在后台运行吗？允许 Install-app 始终在后台运行可能会缩短电池续航。”）

![阶段 3 实景（同序列跨窗催权实机参照）：系统无障碍列表页顶部叠加 Update/Attention required 通知卡及后台常驻授权弹窗](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：短信蠕虫裂变外发与动态载荷扩展收割

* **行为序列与强迫交互**：
  1. 无障碍权限开启后，木马随即依托全套短信与联系人权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`）窃取设备通讯录并向联系人批量外发携带钓鱼链接的短信，形成短信蠕虫传播闭环。
  2. 与此同时，样本具备 `QUERY_ALL_PACKAGES` 与 `REQUEST_DELETE_PACKAGES` 应用管理能力，并内置 `device_admin_reset_pwd`、`keyguard_pin_check`、`dynamic_dex_loader` 与 `webview_js_interface` 等代码原语，用于在后续阶段动态拉取执行远程载荷及防卸载对抗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段动态下发的新增诱导文案。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与签名特征**：单 DEX 架构实样，文件体积 `5,226,532` 字节；证书实测为 `META-INF/APKEASYT.RSA`（具有 APK Easy Tool 工具链默认签名特征）。
* **Manifest 权限与无障碍组件**：
  * 清单实测声明 `22` 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 与 `REQUEST_DELETE_PACKAGES`。
  * DEX 代码命中 `AccessibilityService`、`AccessibilityNodeInfo`、`device_admin_reset_pwd`、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface` 及 `password`/`bank`/`cvv`/`credit_card` 等敏感字符串标识。
* **内嵌资产边界**：包内静态 HTML 资产仅包含 `flutter_inappwebview` 的 `t-rex` 演示页与 Appboy JS 组件，未在该单包静态资产中检出独立的离线银行钓鱼 HTML 覆盖页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本篇为基于本地落盘在野实样及其模拟运行实采界面的独立取证档案）。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（SHA-256：`df5944f9190614f04a8818a50438dfaf3339fa95289cdc0af54f8f239eb253fd`）：[MalwareBazaar 样本记录](https://bazaar.abuse.ch/sample/df5944f9190614f04a8818a50438dfaf3339fa95289cdc0af54f8f239eb253fd/)
  * 本地样本总库归档 ZIP：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FluBot_df5944f91906_df5944f9190614f04a8818a50438dfaf3339fa95289cdc0af54f8f239eb253fd.zip`
  * 本地样本总库解包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FluBot_df5944f9190614f0.apk`
