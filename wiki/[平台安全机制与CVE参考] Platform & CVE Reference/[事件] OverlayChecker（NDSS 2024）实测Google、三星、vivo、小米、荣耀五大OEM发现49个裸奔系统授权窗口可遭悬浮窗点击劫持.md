# [事件] OverlayChecker（NDSS 2024）实测 Google、三星、vivo、小米、荣耀五大 OEM 发现 49 个未受保护系统授权窗口可遭悬浮窗点击劫持

* **攻击类型**：高危权限诱导 · Android 系统高敏授权窗口缺失防覆盖保护（`SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`）引发的悬浮窗点击劫持（Overlay Attack / Tapjacking）
* **活跃时间与地区**：2024 年 2 月（NDSS Symposium 2024 发布） · 全球商用 Android 生态（覆盖 Google AOSP Android 10–13 及 Samsung OneUI、Vivo OriginOS、Xiaomi MIUI、Honor MagicUI 四套 Android 12 定制系统；共检出 **49 个**未受保护高敏系统窗口，含官方 AOSP 10 个与第三方 OEM 39 个，促成 **5 个 CVE**——其中官方 AOSP 获评 **3 个高危 CVE**、第三方系统获评 **2 个中危 CVE**，Vivo 亦将上报案例评为高危）
* **涉事软件与样本**：
  * 实测受影响系统与未保护窗口数：Google AOSP（Android 10 存 27 个、Android 11 存 16 个、Android 12 存 10 个、Android 13 存 7 个，最新官方体系共计 10 个未保护窗口）；基于 Android 12 的第三方 OEM 系统共 39 个未保护窗口，其中 Samsung OneUI 26 个、Vivo OriginOS 22 个、Xiaomi MIUI 22 个、Honor MagicUI 14 个（AOSP Android 12 的 10 个漏洞窗口在四家 OEM 系统中均未修补）。
  * 报告列举的历史同类缺失防覆盖保护系统组件与 CVE：`com.android.settings`（`RequestToggleWifiActivity` / CVE-2022-20212、`PaymentDefaultDialog` / CVE-2021-0992、`WifiScanModeActivity` / CVE-2021-0523、`BluetoothPermissionActivity` / CVE-2021-0333、`BluetoothPairingDialog` / CVE-2020-0394）、`com.android.systemui`（`UsbPermissionActivity` / CVE-2021-1016）、`com.android.certinstaller`（`CertInstaller` / CVE-2020-0015）、`com.android.packageinstaller`（`UninstallerActivity` / CVE-2021-0314）、`com.android.phone`（`EmergencyCallbackModeExitDialog` / CVE-2021-0538）、`android`（`ChooseTypeAndAccountActivity` / CVE-2021-0391）。
  * 滥用机制与系统标志：普通应用悬浮窗绘制能力（Overlay / `SYSTEM_ALERT_WINDOW`）；系统侧缺失的防非系统悬浮窗标志 `SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`（HNSOW）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以常规体验形态获取悬浮窗绘制权限

* **行为序列与强迫交互**：
  1. Android 悬浮窗（Floating Window / Overlay）本身广泛用于聊天浮球或视频画中画等正常场景，攻击者将恶意程序包装为普通应用并获取跨应用窗口叠加绘制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：单步静默拉起未启用防覆盖保护的系统高敏窗口

* **行为序列与强迫交互**：
  1. 恶意应用定位目标设备系统中未启用 `SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`（HNSOW）且支持“单步直接拉起”的高敏系统 Activity 或 Dialog（例如蓝牙授权窗 `BluetoothPermissionActivity`、默认支付切换窗 `PaymentDefaultDialog`、证书安装窗 `CertInstaller` 或 USB 权限窗 `UsbPermissionActivity`）。
  2. 恶意应用通过发送显式/隐式 `Intent` 或经由系统框架组件链路，直接将该敏感授权窗口唤至前台。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：铺设恶意悬浮遮罩实施上下文剥离与诱点劫持

* **行为序列与强迫交互**：
  1. 由于底层系统授权窗未启用 HNSOW，Android 窗口管理器不会自动隐藏非系统应用悬浮窗；恶意应用立即在系统真实授权窗口上方覆盖自定义悬浮层。
  2. 悬浮层遮盖系统原生的权限说明与风险上下文，仅在底层确认按钮上方暴露表面无害的诱导点击区域，使受害者完全无法察觉自己正在与系统设置或权限窗口交互。
* **真实诱骗原话 / 界面文案**：

> **【被遮罩诱导点击的系统授权按钮原文】**
> * `"Allow"`（允许）
>
> **【原文转述话术】**
> * 恶意悬浮窗直接绘制在系统权限请求窗（如 `BluetoothPermissionActivity`）之上，利用受害者缺乏上下文信息的盲区，诱骗其点击底层 `"Allow"` 确认按钮以静默批准敏感授权。

#### 阶段 4：单次误触穿透授权或叠加输入法窃取凭据

* **行为序列与强迫交互**：
  1. 绝大多数未受保护的系统安全窗口仅需不超过一次点击即可触发敏感动作；受害者轻点悬浮层表层控件后，触控事件穿透触发底层真实按钮，完成蓝牙/USB 设备授权、默认支付变更、证书安装或应用卸载等高敏操作。
  2. 同类覆盖攻击的另一变体将悬浮窗渲染于输入法上方，监听用户触控位置以窃取用户名与密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **平台防覆盖机制与开发指南缺口**：Android 10–13 提供 `SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS`（HNSOW），系统应用可通过 `addSystemFlags`、`addPrivateFlags` 或 `setPrivateFlags` 开启以在自身窗口显示时强制隐藏非系统悬浮窗。研究发现 Google 官方文档指南表述模糊（仅提及权限授予窗、应用安装确认窗及持久化隐私传感器图标窗），对历史 10 个典型漏洞仅覆盖 3 项（CVE-2021-1016、CVE-2021-0333、CVE-2021-0314），且第三方 OEM 普遍未能及时合入 AOSP 补丁，同时在定制开发中持续引入新的未保护窗口。
* **需强制保护的系统窗口三项判定准则**：作者通过对 AOSP 已启用 HNSOW 窗口的逆向归因，提炼出同时满足以下三项即须强制启用防覆盖保护的准则：
  1. **单步可直达（One-Step Launch）**：窗口可经 Manifest 导出属性（`enable`、`export`）由 `Intent` 直接启动，或可被其他组件单步唤起；
  2. **执行敏感操作（Sensitive Operation）**：窗口事件回调中调用敏感系统 API 或访问敏感 ContentProvider 并依赖用户同意；
  3. **极简交互触发（Simplistic Interaction）**：经控制与数据依赖分析，启动窗口后仅需 ≤ 1 次用户交互即可完成敏感操作。
* **OverlayChecker 自动化静态检测架构与实证精度**：系统包含基于 Manifest 与回调依赖分析的“窗口发现模块”及“PoC 辅助验证模块”；在 AOSP Android 10–13 既有受保护窗口基准测试中识别率达 90.9%–100.0%（Android 10: 27/27、Android 11: 42/44、Android 12: 56/60、Android 13: 60/66），仅漏报 6 个因直接操作存储敏感数据的本地文件而非调用敏感 API/ContentProvider 的窗口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack (Slides) - NDSS 2024](https://www.ndss-symposium.org/wp-content/uploads/2024-35-slides.pdf)
