# [事件] Android AppOpsManager细粒度操作权审计基线：统一追踪悬浮窗、使用情况统计（USAGE_STATS）与后台敏感权限动态变更

* **攻击类型**：高危权限诱导 · AppOps 特殊应用访问授权与无无障碍前台探测机制（`OPSTR_GET_USAGE_STATS` / `OPSTR_SYSTEM_ALERT_WINDOW`）
* **活跃时间与地区**：2026-12 归档 · 全球（Android 平台通用权限控制与行为追踪架构）
* **涉事软件与样本**：Android 平台核心类 `android.app.AppOpsManager`；关键操作常量 `OPSTR_GET_USAGE_STATS`（`"android:get_usage_stats"`）与 `OPSTR_SYSTEM_ALERT_WINDOW`（`"android:system_alert_window"`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：绕过受限设置转向特殊应用访问授权

* **行为序列与强迫交互**：
  1. 在银行木马等恶意应用无法顺利获取无障碍服务时，常转向诱导用户进入系统特殊应用访问设置，申请查看使用情况（`OPSTR_GET_USAGE_STATS`）及悬浮窗绘制（`OPSTR_SYSTEM_ALERT_WINDOW`）权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：`AppOpsManager` 权限仲裁状态切换至 `MODE_ALLOWED`

* **行为序列与强迫交互**：
  1. `AppOpsManager` 负责管理按 UID 或包名粒度控制的特殊操作权；一旦用户在设置中放行，目标应用的 `OPSTR_GET_USAGE_STATS` 与 `OPSTR_SYSTEM_ALERT_WINDOW` 状态即切换为 `MODE_ALLOWED`，覆盖常规权限默认检查策略并允许访问 `UsageStatsManager` 与顶层悬浮窗绘制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台识别前台金融应用并触发界面覆盖

* **行为序列与强迫交互**：
  1. 恶意应用借助已获批的 `UsageStatsManager` 访问权持续感知当前前台活跃应用，在检测到手机银行或敏感应用启动时，利用 `OPSTR_SYSTEM_ALERT_WINDOW` 在其他应用上方绘制高仿覆盖层。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：基于 `AppOpsManager` 的敏感操作审计与监控

* **行为序列与强迫交互**：
  1. 平台侧与安全机制可通过 `AppOpsManager` 的访问跟踪体系（基于 `noteOp` / `startOp` / `finishOp` 记录，区别于不记入追踪的 `unsafeCheckOp`）与模式变化监听器（`startWatchingMode`、`startWatchingActive`、`OnOpNotedCallback`），实时感知高危操作模式变更及异步私有数据访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方 `android.app.AppOpsManager` 文档披露的核心操作常量、模式状态与防御审计接口定义：

```java
// 关键特殊应用访问操作常量
public static final String OPSTR_GET_USAGE_STATS = "android:get_usage_stats";
public static final String OPSTR_SYSTEM_ALERT_WINDOW = "android:system_alert_window";

// App-op 访问控制模式
// MODE_DEFAULT: 按默认安全检查策略执行
// MODE_ALLOWED: 允许执行目标操作
// MODE_IGNORED: 拒绝执行且静默失败（返回空或占位数据，不崩溃）
// MODE_ERRORED: 拒绝执行并在 checkOp/noteOp 等调用中抛出 SecurityException
// MODE_FOREGROUND: 仅允许应用处于前台时使用
```

```java
// 实时操作审计与状态监听接口（用于捕获权限动态变更与异步调用）
public void setOnOpNotedCallback(
    Executor asyncExecutor,
    AppOpsManager.OnOpNotedCallback callback,
    int flags
);

public void startWatchingMode(
    String op,
    String packageName,
    int flags,
    AppOpsManager.OnOpChangedListener callback
);

public void startWatchingActive(
    String[] ops,
    Executor executor,
    AppOpsManager.OnOpActiveChangedListener callback
);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AppOpsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/AppOpsManager)
