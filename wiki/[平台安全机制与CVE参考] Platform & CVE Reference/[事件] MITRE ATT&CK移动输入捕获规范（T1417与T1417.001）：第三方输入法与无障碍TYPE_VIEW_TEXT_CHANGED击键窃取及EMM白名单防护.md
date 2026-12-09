# [事件] MITRE ATT&CK移动输入捕获规范（T1417）：第三方输入法与无障碍文本变更击键窃取及EMM白名单防护

* **攻击类型**：信息收集（Collection）、凭据访问（Credential Access）· 移动设备输入捕获（Input Capture）
* **活跃时间与地区**：规范创建于 2017-10-25，最新修订至 2026-05-12 · 全球规范（覆盖 Android、iOS 平台） · 两份规范文档合计收录 23 项独特恶意软件或威胁组织实施记录（未披露具体发案数或涉案金额）
* **涉事软件与样本**：涵盖 Android 与 iOS 移动平台；涉及第三方键盘授权机制、Android 无障碍服务 `AccessibilityService`（`onAccessibilityEvent` 与 `AccessibilityEvent.TYPE_VIEW_TEXT_CHANGED` 事件）、Android 12 覆盖窗隐藏权限 `HIDE_OVERLAY_WINDOWS` 及企业策略接口 `DevicePolicyManager.setPermittedAccessibilityServices`；代表性关联家族包括 `Anubis`、`BRATA`、`BusyGasper`、`Chameleon`、`CherryBlos`、`Crocodilus`、`DocSwap`、`Drinik`、`EventBot`、`GodFather`、`Gustuff`、`KoSpy`、`Phenakite`、`SharkBot`、`VajraSpy` 等（原文未披露具体包名、C2 地址或样本哈希，无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方键盘授权诱导或无障碍服务滥用

* **行为序列与强迫交互**：
  1. 攻击者主要通过两类机制建立对用户输入的捕获入口：其一，伪装为合法第三方输入法应用记录用户击键（Android 与 iOS 均要求用户显式授权启用第三方键盘）；其二，在 Android 端诱导启用无障碍服务（若获取 Root 权限亦可使用其他击键记录手段）。
  2. 获权后，恶意应用注册 `AccessibilityService` 类并重写 `onAccessibilityEvent` 方法以接收系统界面事件回调。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：静默击键窃取与仿冒界面凭据诱捕

* **行为序列与强迫交互**：
  1. 在静默捕获路径中，恶意无障碍服务持续监听 `AccessibilityEvent.TYPE_VIEW_TEXT_CHANGED` 事件，从传入事件对象中直接截获用户输入字符（例如 `DocSwap` 在触发事件时记录目标应用图标、包名、事件文本与时间戳；`EventBot` 窃取锁屏 PIN；`Chameleon` 窃取密码、PIN 与图形锁；`GodFather` 捕获含详细点击事件在内的屏幕信息；`BusyGasper` 采集屏幕点击坐标并映射为字符）。
  2. 在界面欺骗路径中，攻击者伪造高可信登录页面或系统对话框诱骗用户主动提交凭据，例如 `CherryBlos` 通过预置伪造界面（fake activities）窃取凭据，`GodFather` 利用欺骗性覆盖层诱使受害者输入设备锁屏凭据，`Phenakite` 在聊天注册流程中嵌入针对 iCloud 与 Facebook 的钓鱼站点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：白名单管控、覆盖层抑制与异常监测

* **行为序列与强迫交互**：
  1. 企业与系统缓解层面：Samsung Knox 环境要求第三方键盘必须显式加入白名单方可供用户启用；Android EMM/MDM 可调用 `DevicePolicyManager.setPermittedAccessibilityServices` 设定允许使用无障碍功能的受控应用列表；Android 12 引入 `HIDE_OVERLAY_WINDOWS` 权限，使应用可隐藏其他应用借助 `SYSTEM_ALERT_WINDOW` 绘制的 `TYPE_APPLICATION_OVERLAY` 覆盖窗口。
  2. 检测与用户防护层面：提醒用户对键盘注册与无障碍权限申请保持高度警惕，同时结合应用权限基线、非白名单无障碍服务高频异常监听文本变更事件及网络外传流，识别偏离预期工作流的输入窃取行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Input Capture, Technique T1417 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1417)
  * [Input Capture: Keylogging, Sub-technique T1417.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1417/001)
