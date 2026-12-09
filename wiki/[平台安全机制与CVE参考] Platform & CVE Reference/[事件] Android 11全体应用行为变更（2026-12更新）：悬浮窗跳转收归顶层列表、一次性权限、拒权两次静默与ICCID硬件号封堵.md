# [事件] Android 11全体应用行为变更（2026-12更新）：悬浮窗跳转收归顶层列表、一次性权限、拒权两次静默与ICCID硬件号封堵

* **攻击类型**：平台权限防诱骗与交互约束规范（针对悬浮窗权限诱导 `SYSTEM_ALERT_WINDOW`、循环权限弹窗骚扰与永久设备/SIM 指纹追踪的系统级对抗机制）
* **活跃时间与地区**：2026-12-04 更新核验（对应 Android 11 平台级行为变更，适用于运行在 Android 11 及以上系统上的**全体应用**，无论 `targetSdkVersion`） · 全球范围
* **涉事软件与样本**：Android 11 平台运行环境；核心受控权限与 API 包括 `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`getIccId()` / `getSubscriptionId()`、`UsageStatsManager`（`isUserUnlocked()`）、`FLAG_GRANT_READ_URI_PERMISSION` / `FLAG_GRANT_WRITE_URI_PERMISSION`、`Scudo Hardened Allocator`、`Conscrypt SSLEngine`、`dlopen("libicuuc.so")`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高危权限请求触发与系统弹窗拦截对抗

* **行为序列与强迫交互**：
  1. 恶意应用或强诱导软件尝试在 Android 11 设备上请求位置、麦克风、摄像头等敏感运行时权限，或通过死循环重复弹窗逼迫用户点击“允许”。
  2. **平台反制机制生效**：Android 11 为全体应用引入**一次性权限（One-time permissions）**，允许用户仅授予临时访问权；同时引入**重复拒绝即隐含“不再询问（don't ask again）”**机制——用户连续两次拒绝权限请求后，系统后续自动屏蔽该应用的同类权限弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术（本条目为 Android 平台原生防诱骗交互约束规范）。

#### 阶段 2：悬浮窗授权意图跳转收归顶层设置列表

* **行为序列与强迫交互**：
  1. 恶意应用调用 `ACTION_MANAGE_OVERLAY_PERMISSION` Intent，企图直接跳转至自身专属开关页诱导用户一键开启 `SYSTEM_ALERT_WINDOW` 悬浮窗权限（部分特定系统类别应用例外可自动获权）。
  2. **平台反制机制生效**：Android 11 强制将所有 `ACTION_MANAGE_OVERLAY_PERMISSION` 意图统一导向系统设置中的**顶层应用列表页**（而非直达单一目标应用开关），迫使用户在完整应用列表中手动检索并确认，显著提高恶意引导交互摩擦。
  3. **黑产对抗演进**：原有诱导模式失效后，部分木马升级为弹出全屏图文指引诱骗用户向下滑动查找包名勾选，或先行诱获无障碍服务（Accessibility）后自动滚动列表完成授权。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

#### 阶段 3：跨应用数据共享、应用使用记录与 SIM 永久标识封堵

* **行为序列与强迫交互**：
  1. **不可重置 SIM 标识符封堵**：恶意应用调用 `getIccId()` 试图提取永久性 SIM 卡 ICCID 进行设备/用户指纹画像时，Android 11 及以上系统受限返回非空但内容为空的字符串（`""`），合法应用须改用随恢复出厂设置重置的 `getSubscriptionId()` 索引。
  2. **使用记录存储加密**：`UsageStatsManager` 应用使用统计数据迁移至凭据加密存储（Credential Encrypted Storage），在系统启动或切换账户后用户未解锁前（`isUserUnlocked()` 为 `false`），调用方仅能收到 `null` 或空值。
  3. **跨应用 URI 权限收紧**：应用间分享内容 URI 时必须显式设置 `FLAG_GRANT_READ_URI_PERMISSION` 或 `FLAG_GRANT_WRITE_URI_PERMISSION` 标志，且自有 ContentProvider 应避免非必要导出。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

#### 阶段 4：底层内存安全加固与传输隔离

* **行为序列与强迫交互**：
  1. Android 11 默认使用基于 `Conscrypt SSLEngine` 的 `SSLSocket` 实现，并启用 `Scudo Hardened Allocator` 检测与缓解堆内存安全违规（违规时触发 `Scudo ERROR:` 终止）。
  2. 对目标 API 28 及以下应用禁用绝对路径 `dlopen("/system/lib/libicuuc.so", ...)`，统一要求使用库文件名 `dlopen("libicuuc.so", ...)`；并全面启用数据访问审核（Data access auditing）与非 SDK 接口限制。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键平台限制接口与校验特征**：
  * 悬浮窗路由：`Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION)` 在 Android 11+ 不再接受 `package:` URI 直达单应用详情，强制落入系统顶层列表。
  * SIM 标识替代：`TelephonyManager` / `SubscriptionInfo.getIccId()` 返回空字符串 `""`，替代接口为 `getSubscriptionId()`（从 1 起始的索引）。
  * 进程解锁检查：`UsageStatsManager` 需前置校验 `UserManager.isUserUnlocked()` 状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: all apps (Android 11) - Android Developers](https://developer.android.com/about/versions/11/behavior-changes-all)
