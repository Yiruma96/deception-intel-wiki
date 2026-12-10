# [sample] Android 16（SDK 36）伪装 TurboVPN 零 VpnService 高权无障碍与默认短信劫持木马实样（`com.lnyxhmys.mrndmdj` / `d0dd92b2`）

* **攻击类型**：高危权限诱导 · Android 假 VPN 伪装、无桌面图标隐身、默认短信应用劫持、无障碍代点与实时录屏远控木马（SpyRAT）
* **活跃时间与地区**：2026-12-06（MalwareBazaar 实时捕获 `turbovpn_stage2_vanta_core_d0dd92b217a8.apk`）· 面向 Android 16 终端用户 · 样本大小 `627,818` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`TurboVPN`（冒充知名 VPN 工具，包名 `com.lnyxhmys.mrndmdj`，`targetSdk=36`，`launchers=0` 无桌面启动图标）
  * **签名证书**：自动化生成的十六进制随机自签证书 `CN=c0dd5194c279, OU=Mobile, O=4b4f38d081`
  * **恶意家族**：`FakeVPN-Android16-SpyRAT`
  * **高危组件与权限**：`AndroidManifest.xml` 实测声明 35 项权限（原始摘要曾记作 36 项），完全未声明 `VpnService`（`vpn=0`），却注册 `AccessibilityService`（`BIND_ACCESSIBILITY_SERVICE`）、`NotificationListenerService`，以及 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`；DEX 明文命中 `AccessibilityNodeInfo`、`MediaProjection` 录屏及 9 项监控操控原语
  * **SHA-256**：`d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeVPN-Android16-SpyRAT_d0dd92b217a8_d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeVPN-Android16-SpyRAT_d0dd92b217a827c0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借免费 VPN 诱饵侧载并无图标隐身落地

* **行为序列与强迫交互**：
  1. 攻击者以免费加速/翻墙软件 `TurboVPN` 为伪装名，通过前置投放链诱骗受害者下载安装二阶段核心包 `turbovpn_stage2_vanta_core_d0dd92b217a8.apk`。
  2. 该 APK 编译目标直接适配 Android 16（`targetSdk=36`），并在清单中故意取消桌面启动器入口（`launchers=0`），安装后不在桌面生成可见应用图标，使用默认安卓图标占位以增加排查与卸载难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：运行期抢占默认短信应用权限

* **行为序列与强迫交互**：
  1. 样本在端侧启动后立即触发系统角色劫持弹窗，直接请求将 `TurboVPN` 设为设备默认短信应用（Default SMS app），试图接管全量短信收发与拦截权限（配合清单中声明的 `READ_SMS`、`RECEIVE_SMS`）。
* **真实诱骗原话 / 界面文案**：

> **【真机/模拟器实拍系统角色请求弹窗文案】**
> * `"Set TurboVPN as your default SMS app?"`（将 TurboVPN 设为您的默认短信应用？）
> * 选项列表：`Messages (Current default)` / `TurboVPN`（按钮：`Cancel` / `Set as default`）

![阶段 2 实景（本机实拍）：真实模拟器运行记录显示桌面中央弹出系统对话框「Set TurboVPN as your default SMS app?」，诱导用户从 Messages 切换默认短信应用至 TurboVPN](../../../../assets/samples/android/d0dd92b217a8_emu_step1.png)

#### 阶段 3：诱导开启无障碍服务、通知监听与屏幕录制

* **行为序列与强迫交互**：
  1. 样本通过单步阻断式诱导引导用户跳转系统 `Accessibility`（无障碍）设置页，在拒权时循环施压直至用户开启 `AccessibilityService` 的“完全控制设备”权限。
  2. 同步索取 `NotificationListenerService` 通知监听权限与 `MediaProjection` 实时录屏权限，形成对屏幕内容、通知推送和交互动作的全面接管。
* **真实诱骗原话 / 界面文案**：原文未披露应用内自定义诱导文本，以下参照图展示 Android 系统无障碍列表与高危授权终态确认文案（`"Allow ... to have full control of your device?"`）。

![阶段 3 实景（同机制系统界面参照）：以 BetterLauncher 为参照展示跳转系统「Accessibility」列表、服务详情开关及「Allow ... to have full control of your device?」（含 View and control screen / View and perform actions）高危授权弹窗流程](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：后台手势代点、锁屏 PIN 窃取与网银 WebView 覆盖

* **行为序列与强迫交互**：
  1. 获取无障碍与录屏权限后，木马利用 `a11y_dispatch_gesture`、`a11y_global_action` 与 `a11y_window_content` 在后台读取屏幕控件内容并模拟手势点击。
  2. 通过 `keyguard_pin_check` 探测及窃取锁屏 PIN 码，结合 `webview_js_interface` 实施网银页面 WebView 覆盖劫持，并借助 `mediaprojection_capture` 回传实时屏幕画面、利用通知监听及默认短信权限截获双因素验证码（2FA）与联系人通信录（`READ_CONTACTS`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **名 VPN 实零 VPN 的极端结构矛盾**：
  * 应用名称伪装为 `TurboVPN`，但 `AndroidManifest.xml` 中完全未声明 `VpnService`（`vpn=0`），亦无桌面 Launcher Activity（`launchers=0`）；却同时声明了 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`NotificationListenerService`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS` 与 `RECEIVE_SMS` 等 35 项高敏权限。
* **未加壳单 DEX 与 9 项全栈控制原语**：
  * 样本为未加壳标准 APK，仅含 1 个 `classes.dex`（`1,663,800` 字节），无商用加壳痕迹。
  * DEX 明文命中 9 项监控与控制原语：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`mediaprojection_capture`、`keyguard_pin_check`、`package_installer_session` 与 `webview_js_interface`。
* **自动化一包一签特征**：
  * 签名证书主体为明显脚本随机生成的十六进制字符串：`CN=c0dd5194c279, OU=Mobile, O=4b4f38d081`，与正版商业 VPN 发行证书存在本质差异。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 MalwareBazaar 实时捕获单包实样逆向分析；同类假 VPN 滥用案例见同目录 `[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案.md`）
* **真实下载样本**：
  * SHA-256：`d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeVPN-Android16-SpyRAT_d0dd92b217a8_d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeVPN-Android16-SpyRAT_d0dd92b217a827c0.apk`
