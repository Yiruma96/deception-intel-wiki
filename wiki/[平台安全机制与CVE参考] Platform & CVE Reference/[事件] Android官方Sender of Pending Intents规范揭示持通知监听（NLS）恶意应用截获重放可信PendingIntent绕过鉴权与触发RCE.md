# [事件] Android官方Sender of Pending Intents规范揭示持通知监听（NLS）恶意应用截获重放可信PendingIntent绕过鉴权与触发RCE

* **攻击类型**：高危权限诱导 · 通知监听能力滥用与 `PendingIntent` 截获重放鉴权绕过（OWASP `MASVS-CODE: Code Quality`）
* **活跃时间与地区**：2024-09（档案记录日期） · 全球（Android 平台通用安全风险规范；官方未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：涉事 Android 系统机制与 API：`NotificationListenerService`、`PendingIntent`、危险鉴权调用 `PendingIntent.getCreator*()` 与 `PendingIntent.getTarget*()`；替代校验接口 `Binder.getCallingUid()`、`PackageManager.getPackagesForUid()`、API 34+ `BroadcastReceiver.getSentFromUid()`、`BroadcastReceiver.getSentFromPackage()` 与 `BroadcastOptions.isShareIdentityEnabled()`；文档警示侧载应用包名可与 Google Play 商店包名重叠；无具体恶意样本哈希、包名或域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：获取通知监听等 PendingIntent 接触能力

* **行为序列与强迫交互**：
  1. 恶意应用通过诱导授权启用 `NotificationListenerService`（通知监听服务）等系统机制，或利用脆弱应用自身合法业务流程中的暴露路径，获得访问其他应用所创建对象的前提条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：截获可信应用创建的 PendingIntent 对象

* **行为序列与强迫交互**：
  1. 恶意应用从监听到的系统通知或其他渠道中，截获由高信任度目标应用（Creator）创建并发出的 `PendingIntent` 实例。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：重放 PendingIntent 触发接收端“创建者即发送者”逻辑缺陷

* **行为序列与强迫交互**：
  1. 恶意应用作为实际发送方（Sender）主动向目标接收组件重放或投递截获到的 `PendingIntent`。
  2. 接收组件违规依赖 `PendingIntent.getCreator*()` 或 `PendingIntent.getTarget*()` 判定调用方是否可信（官方指出此类接口的合法用途仅限诸如展示目标启动应用图标等非鉴权场景，返回的是原始创建者 Creator，而非实际发送者 Sender），导致接收端误将恶意发送方视为可信创建者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：绕过认证授权与潜在远程代码执行

* **行为序列与强迫交互**：
  1. 若接收端基于创建者身份共享认证或授权逻辑，恶意发送方即可借可信创建者名义完成认证绕过（Authentication Bypass）。
  2. 视脆弱应用的代码实现而定，若未校验不可信输入，还可能进一步触发远程代码执行（RCE）；此外，由于侧载应用包名可与 Google Play 商店已有包名重叠，仅核对包名而未核对签名证书亦无法有效拦截冒充调用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android Developers 官方《Sender of Pending Intents》规范，端侧静态分析与鉴权加固应聚焦以下高危模式与安全替代接口：

* **高危错误鉴权特征**：在认证或权限判断分支中调用 `PendingIntent.getCreator*()` 或 `PendingIntent.getTarget*()` 作为信任依据。
* **安全替代与签名核验规范**：
  * 使用 `Service` 或 `ContentProvider` 承载需鉴权的 IPC 通信，并在分发传入 IPC 的上下文中调用 `Binder.getCallingUid()` 获取真实调用方 UID，再通过 `PackageManager.getPackagesForUid()` 查询关联包名。
  * 在 API 34+ 场景下，发送方可通过 `BroadcastOptions.isShareIdentityEnabled()` 共享身份，接收方调用 `BroadcastReceiver.getSentFromUid()` 或 `BroadcastReceiver.getSentFromPackage()` 核验实际发送方。
  * 任何包名校验均须叠加调用方签名证书校验，防范同名侧载包伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sender of Pending Intents | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sender-of-pending-intents)
