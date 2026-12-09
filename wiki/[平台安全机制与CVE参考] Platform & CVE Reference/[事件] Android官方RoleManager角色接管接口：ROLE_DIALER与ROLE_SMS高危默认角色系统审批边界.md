# [事件] Android官方RoleManager角色接管接口：ROLE_DIALER与ROLE_SMS高危默认角色系统审批边界

* **攻击类型**：高危权限诱导 · 默认系统角色排他性接管（`RoleManager` 默认拨号器 / 默认短信 / 来电筛选 / 数字助手角色审批边界）
* **活跃时间与地区**：2026-11（档案记录更新日期） · 全球（Android 平台通用机制；官方 API 文档未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 官方系统接口 `android.app.role.RoleManager`（公开方法 `createRequestRoleIntent(String)`、`isRoleAvailable(String)`、`isRoleHeld(String)`；涉及角色常量 `ROLE_DIALER` / `"android.app.role.DIALER"`、`ROLE_SMS` / `"android.app.role.SMS"`、`ROLE_CALL_SCREENING` / `"android.app.role.CALL_SCREENING"`、`ROLE_CALL_REDIRECTION` / `"android.app.role.CALL_REDIRECTION"`、`ROLE_ASSISTANT` / `"android.app.role.ASSISTANT"`、`ROLE_BROWSER`、`ROLE_HOME`、`ROLE_WALLET`、`ROLE_EMERGENCY`、`ROLE_NOTES`、`ROLE_CONTENT_SAFETY`、`ROLE_REGISTERED_APP_STORE`、`ROLE_SEARCH_ENGINE`；关联系统组件 `InCallService`、`CallScreeningService`、`CallRedirectionService`、`VoiceInteractionService`）；无具体恶意样本哈希、包名或域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单资格声明与系统角色可用性探测

* **行为序列与强迫交互**：
  1. 第三方或风险应用在清单文件（Manifest）中声明目标角色对应的系统服务或组件要求（例如 `ROLE_DIALER` 关联 `Intent.ACTION_DIAL` 与 `InCallService`，`ROLE_SMS` 关联 `Intent.CATEGORY_APP_MESSAGING`，`ROLE_CALL_SCREENING` 关联 `CallScreeningService`，`ROLE_CALL_REDIRECTION` 关联 `CallRedirectionService`，`ROLE_ASSISTANT` 关联 `VoiceInteractionService`），满足 AndroidX Role 规范的候选资格。
  2. 应用在运行时先调用 `RoleManager.isRoleAvailable(String roleName)` 查询目标角色在当前系统版本下是否可用（官方明确提示可用角色列表可能随系统应用更新而变化，不应假定其恒定可用），并可调用 `isRoleHeld(String roleName)` 检测自身是否已持有该角色。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构造角色申请 Intent 并拉起系统审批弹窗

* **行为序列与强迫交互**：
  1. 应用调用 `RoleManager.createRequestRoleIntent(String roleName)` 生成指向系统默认角色授权界面的 `Intent`（传入参数如 `ROLE_DIALER`、`ROLE_SMS` 或 `ROLE_CALL_SCREENING`）。
  2. 应用将该 `Intent` 传入 `Activity.startActivityForResult(Intent, int)`，拉起 Android 系统级角色授权对话框，向用户申请成为该排他性角色的持有者（Role Holder）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：用户交互同意与排他性角色切换

* **行为序列与强迫交互**：
  1. 系统中可同时存在多个符合某角色资格的应用，但仅其中部分应用能成为角色持有者，且必须经过用户同意（User Consent）。
  2. 若用户在系统审批窗口中确认授权，系统切换默认角色持有者并向调用方返回 `Activity.RESULT_OK`；若用户拒绝，则返回 `Activity.RESULT_CANCELED`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：角色专属特权授予与核心通信能力接管

* **行为序列与强迫交互**：
  1. 一旦应用成为角色持有者，系统即自动授予其对应角色专属的系统特权：例如持有 `ROLE_DIALER` 可作为默认电话应用接管拨号与通话界面（`InCallService`），持有 `ROLE_SMS` 可作为默认短信应用接管消息收发（`Intent.CATEGORY_APP_MESSAGING`），持有 `ROLE_CALL_REDIRECTION` 可重写去电号码并通过重定向服务发起呼叫，持有 `ROLE_CONTENT_SAFETY` 可查看并为用户限制内容。
  2. 该批特权与角色持有状态强绑定：仅当应用后续失去该角色时，系统才会同步撤销其对应特权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android Developers 官方 `android.app.role.RoleManager` API 规范，端侧静态分析重点识别以下核心方法调用与高敏角色常量：

```java
// 核心角色检查与申请接口（android.app.role.RoleManager）
public boolean isRoleAvailable(String roleName)
public boolean isRoleHeld(String roleName)
public Intent createRequestRoleIntent(String roleName) // 配合 Activity.startActivityForResult 使用

// 高敏通信与系统接管角色常量
public static final String ROLE_DIALER = "android.app.role.DIALER";
public static final String ROLE_SMS = "android.app.role.SMS";
public static final String ROLE_CALL_SCREENING = "android.app.role.CALL_SCREENING";
public static final String ROLE_CALL_REDIRECTION = "android.app.role.CALL_REDIRECTION";
public static final String ROLE_ASSISTANT = "android.app.role.ASSISTANT";
public static final String ROLE_HOME = "android.app.role.HOME";
public static final String ROLE_WALLET = "android.app.role.WALLET";
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RoleManager | API reference - Android Developers](https://developer.android.com/reference/android/app/role/RoleManager)
