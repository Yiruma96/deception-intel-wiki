# [事件] Unit 42披露Android零权限Toast悬浮窗攻击（TYPE_TOAST）绕过悬浮窗授权复现无权限版Cloak and Dagger诱授无障碍与设备管理员案

* **攻击类型**：Android 零权限悬浮窗点击劫持 · 界面覆盖诱骗与特权提升（权限提升 / 防御规避）
* **活跃时间与地区**：2017 年 5 月 30 日上报 Google，2017 年 9 月 5 日随安全公告修复，2017 年 9 月 7 日 Unit 42 公开披露 · 全球 Android 终端 · 影响 Android 8.0 以下全部版本（披露时 Android 8.0 市占率为 0.0%，几乎波及市面上全部在役设备，包括 Android 6.0 占 32.3%、5.1 占 21.8%、4.4 占 16.0%、7.0 占 12.3%、5.0 占 7.4%、7.1 占 1.2%）
* **涉事软件与样本**：Android 窗口管理子系统漏洞 `CVE-2017-0752`（涉及 `PhoneWindowManager.java` 对 `TYPE_TOAST` 窗口的权限校验缺失）；无需 `SYSTEM_ALERT_WINDOW` 权限亦不依赖 Google Play 安装来源，仅在实施无障碍攻击时需声明 `BIND_ACCESSIBILITY_SERVICE`，另可诱骗激活设备管理员（Device Administrator）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零前置权限落地与来源限制绕过

* **行为序列与强迫交互**：
  1. 相较于 IEEE S&P 2017 论文《Cloak and Dagger》需满足“经 Google Play 安装且同时申请悬浮窗与无障碍双权限”的前提，攻击者利用 `CVE-2017-0752` 无需声明 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，也不受官方商店分发限制，通过常规或侧载渠道即可在 Android `< 8.0` 设备上完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无授权绘制 `TYPE_TOAST` 全屏覆盖层

* **行为序列与强迫交互**：
  1. 恶意应用落地后直接调用 `TYPE_TOAST` 类型窗口在任意其他应用或系统设置界面上方绘制自定义覆盖视图，全程不触发系统悬浮窗授权提示。
  2. 在 Android `<= 7.0` 设备上，系统未对 `TYPE_TOAST` 执行权限或操作校验，应用可自由构建双层覆盖布局（遮蔽底层系统界面并感知外部触控进度，同时呈递诱导点击区域）；在 Android `7.1` 引入单次 3.5 秒超时与单 UID 单 Toast 限制后，攻击者仍可通过循环重显或分阶段延时切换降低约束影响，继续维持覆盖诱导。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Unit 42 披露的 TYPE_TOAST 双视图覆盖层结构示意（遮蔽监控视图与诱导点击视图）](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--ed1644e001_fdac99cd.png)

![阶段 2 实景（报告原图）：Android 7.0 及以下 AOSP PhoneWindowManager.java 对 TYPE_TOAST 缺失权限校验的源码位置](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--ed1644e001_7e65e591.png)

![阶段 2 实景（报告原图）：Android 7.1 在 PhoneWindowManager.java 中新增的 Toast 窗口超时限制逻辑](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--ed1644e001_7b7a7cdd.png)

#### 阶段 3：界面伪装点击劫持诱授高危系统权限

* **行为序列与强迫交互**：
  1. 攻击者将伪造提示窗精准叠加在系统“无障碍服务”授权页或“设备管理员”激活页上方，并配置窗口不获取焦点、透传点击事件，使受害者看到的是常规提示框而非真实授权确认页。
  2. 报告援引在野恶意软件案例显示：受害者点击伪造安装完成弹窗上的确认按钮时，触控事件穿透覆盖层直接落在底层真实设备管理员对话框的激活按钮上，从而在不知情下完成授权。
* **真实诱骗原话 / 界面文案**：

> **【在野样本假冒安装完成覆盖弹窗】**
> * `"Installation is complete"`（安装已完成）
> * `"Continue"`（继续 — 覆盖于底层真实设备管理员授权页的 `"Activate"` / 激活按钮上方）

#### 阶段 4：特权接管、凭据窃取与锁屏勒索

* **行为序列与强迫交互**：
  1. 骗取无障碍服务或设备管理员权限后，恶意应用即可复现完整《Cloak and Dagger》攻击能力，包括截获用户输入凭据、静默安装恶意应用、重置锁屏 PIN 码、擦除设备数据以及阻止用户卸载。
  2. 即便不获取额外特权，恶意应用也可直接利用默认配置的全屏不可关闭 `TYPE_TOAST` 窗口霸占屏幕，直接实施端侧锁屏勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **漏洞根因（`CVE-2017-0752`）**：在 Android 7.0 及更早版本的 AOSP `PhoneWindowManager.java` 中，常规系统悬浮窗（如 `TYPE_SYSTEM_OVERLAY`）会校验 `SYSTEM_ALERT_WINDOW` 权限与对应 AppOps 操作，但 `TYPE_TOAST` 分支未设置任何权限检查，系统直接放行窗口创建，使应用对该类窗口拥有完全控制权。
* **跨版本缓解演进**：
  * Android 2.3.7–4.3 强制移除了 Toast 窗口的外部触控监听能力，但仍允许无权限叠加；
  * Android 7.1 引入两层局部缓解——强制 3.5 秒超时淡出及单 UID 同时仅限展示一个 Toast 窗口，降低了交互精准度但未根除无权限覆盖问题；
  * Android 8.0 及 2017 年 9 月安全补丁引入完整的权限与令牌校验机制，从根源封堵该零权限覆盖面。
* **防御与加固要点**：及时应用 2017 年 9 月及之后的 Android 安全更新或升级至 Android 8.0+；端侧安全机制应对非系统应用创建的异常尺寸、高频循环 `TYPE_TOAST` 窗口以及覆盖系统授权页面的行为进行拦截告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Toast Overlay Attack: “Cloak and Dagger” with No Permissions - Unit 42](https://unit42.paloaltonetworks.com/unit42-android-toast-overlay-attack-cloak-and-dagger-with-no-permissions)
* [Unit 42 (2017-09-07) — Android Toast Overlay Attack Leading to Device Admin Activation](https://unit42.paloaltonetworks.com/ja/unit42-threat-brief-patch-today-dont-get-burned-android-toast-overlay-attack)
