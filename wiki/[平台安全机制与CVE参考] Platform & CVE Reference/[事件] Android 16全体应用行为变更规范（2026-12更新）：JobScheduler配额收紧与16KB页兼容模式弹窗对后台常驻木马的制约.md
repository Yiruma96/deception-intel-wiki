# [事件] Android 16全体应用行为变更规范（2026-12更新）：JobScheduler配额收紧与16KB页兼容模式弹窗对后台常驻木马的制约

* **攻击类型**：高危权限诱导与后台持久化/组件劫持反制 · 针对全量应用（不限 `targetSdkVersion`）的 `JobScheduler` 后台作业配额收紧、16 KB 内存页兼容警示、跨进程有序广播抢占限制与 Intent 重定向（Intent Redirection）默认防护机制
* **活跃时间与地区**：Android 16（API 级别 36）发布周期，全体应用行为变更规范于 2026 年 12 月更新归档 · 全球 · 影响在 Android 16 上运行的所有应用（不论 `targetSdkVersion` 为何）
* **涉事软件与样本**：涉及核心系统调度与安全机制：`WorkManager`、`JobScheduler`、`DownloadManager`、`JobParameters.getStopReason()`、`STOP_REASON_TIMEOUT_ABANDONED`、`JobScheduler#getPendingJobReasonsHistory`、`JobInfo.Builder#setImportantWhileForeground(boolean)`、`android:pageSizeCompat`、`IntentFilter#setPriority()`、`SYSTEM_LOW_PRIORITY` / `SYSTEM_HIGH_PRIORITY`、`announceForAccessibility`、`TYPE_ANNOUNCEMENT`、`Intent#removeLaunchSecurityProtection()`、`CompanionDeviceManager`（`RESULT_DISCOVERY_TIMEOUT` / `RESULT_USER_REJECTED`）；官方规范文档未披露特定在野恶意家族包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：`JobScheduler` 后台轮询配额收缩与废弃作业降频惩罚

* **行为序列与强迫交互**：
  1. 隐蔽型银行木马与间谍软件常依赖 `JobScheduler`、`WorkManager` 或 `DownloadManager` 进行定时后台唤醒与 C2 心跳同步，或利用应用处于前台时启动的长任务延续后台执行，同时调用 `setImportantWhileForeground(true)` 试图抬高作业优先级以规避前台通知暴露。
  2. Android 16 对运行在系统上的**全部应用**收紧常规作业与加急作业的执行运行时配额：
     - 即使应用处于“活跃（`active`）”待机存储分区，也开始强制执行宽松的运行时配额；
     - 在应用对用户可见（前台状态）时开始执行、并在应用退至后台后继续运行的作业，现须严格遵守作业运行时配额；
     - 与前台服务同时执行的作业同样受到作业运行时配额制约。
  3. 系统彻底移除 `JobInfo.Builder#setImportantWhileForeground(boolean)` 的效力（自 Android 16 起调用被忽略，`JobInfo#isImportantWhileForeground()` 恒返回 `false`）。此外，若作业关联的 `JobParameters` 对象已被垃圾回收且未调用 `JobService#jobFinished(JobParameters, boolean)`，超时将记录为新停止原因 `STOP_REASON_TIMEOUT_ABANDONED`；若频繁出现废弃作业，系统会自动触发缓解措施降低该应用的作业调度频率，迫使依赖静默轮询的后台木马转向高调保活手段（如诱导豁免电池优化或申请无障碍常驻）而暴露异常特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：16 KB 内存页兼容模式检测与原生打包木马显性启动提示弹窗

* **行为序列与强迫交互**：
  1. 部分未重新编译适配现代架构的老旧或二次打包原生 SO 木马仅按传统 4 KB 内存页面构建（ELF 对齐校验未通过）。
  2. 当此类应用在配置为 16 KB 内存页面的 Android 16 及更高版本设备上启动时，系统会自动启用兼容模式运行，并**在屏幕中央强制向用户弹出系统级兼容模式警告对话框**（提示该应用未兼容 16 KB、ELF 对齐检查失败，正以页面大小兼容模式运行）。
  3. 该系统弹窗打破了恶意应用试图无声无息后台加载原生载荷的预期（除非应用使用 Android 16 SDK 编译并在 `AndroidManifest.xml` 中显式声明 `android:pageSizeCompat` 属性）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（下图中显示的为 Android 16 系统自身向用户发出的 16 KB 兼容模式警告弹窗）。

![阶段 2 实景（报告原图）：Android 16 检测到未按 16 KB 对齐的应用启动时弹出的系统兼容模式提示对话框](../assets/report_screenshots/p1_perm/developer-android-com-4662e3f25e_0f091dd3.png)

#### 阶段 3：跨进程有序广播抢占阻断与干扰性无障碍通告废弃

* **行为序列与强迫交互**：
  1. 在旧版 Android 生态中，恶意应用或跨进程组件常在清单 `android:priority` 或 `IntentFilter#setPriority()` 中设置极高优先级，试图抢先于其他进程拦截或截断有序广播。
  2. Android 16 规定，有序广播优先级仅在**同一应用进程内部**有效，不再保证跨不同进程的传递顺序；同时广播优先级被自动限制在 `(SYSTEM_LOW_PRIORITY + 1, SYSTEM_HIGH_PRIORITY - 1)` 区间内，仅系统组件可设置 `SYSTEM_LOW_PRIORITY` 与 `SYSTEM_HIGH_PRIORITY`。
  3. 在界面无障碍层，Android 16 正式废弃通过 `announceForAccessibility` 或调度 `TYPE_ANNOUNCEMENT` 无障碍事件发送干扰性通告的接口，引导改用 `Activity.setTitle()`、`setAccessibilityPaneTitle()`、`setAccessibilityLiveRegion()` 或错误提示事件 `AccessibilityEvent#CONTENT_CHANGE_TYPE_ERROR`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Intent 重定向默认防护强化与外设配对/蓝牙防静默探测

* **行为序列与强迫交互**：
  1. 当存在漏洞的宿主应用从外部传入的顶级 `Intent` 的 extra 字段中提取不受信任的子级 `Intent` 并直接启动时，攻击者可实施 **Intent 重定向（Intent Redirection）** 攻击，在宿主应用上下文中拉起私有组件、触发特权操作或获取敏感数据 URI 访问权限。Android 16 对全部应用默认启用针对一般 Intent 重定向攻击的安全加固，仅当开发者显式调用 `Intent#removeLaunchSecurityProtection()` 时才允许关闭该项启动安全保护。
  2. 在设备发现与外设连接防探测方面，Android 16 对配套设备配对流程（CDM）进行了隐私加固：配套应用不再直接通过 `RESULT_DISCOVERY_TIMEOUT` 静默获知发现超时（防止借此推断用户周边设备与位置信息），而是由系统弹出可视对话框通知用户，仅在用户关闭对话框后向应用返回 `RESULT_USER_REJECTED`（搜索时长延至 30 秒，前 20 秒内发现至少 1 台设备即停止扫描）。
  3. 同时，Android 16 蓝牙堆栈改进了绑定丢失处理：若已配对蓝牙设备重连身份验证失败，系统会断开关联、保留本地配对信息并弹出系统对话框提示用户重新配对，防止静默自动解绑与意外重配对。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `JobScheduler` 配额强制校验与待机分桶（Standby Bucket）调试命令**：
```bash
# 停用“顶级状态开始执行的作业遵守运行时配额”的强制执行
adb shell am compat enable OVERRIDE_QUOTA_ENFORCEMENT_TO_TOP_STARTED_JOBS APP_PACKAGE_NAME

# 停用“与前台服务同时执行的作业遵守运行时配额”的强制执行
adb shell am compat enable OVERRIDE_QUOTA_ENFORCEMENT_TO_FGS_JOBS APP_PACKAGE_NAME

# 强制切换并查询应用待机分桶
adb shell am set-standby-bucket APP_PACKAGE_NAME active|working_set|frequent|rare|restricted
adb shell am get-standby-bucket APP_PACKAGE_NAME
```

* **2. Intent 重定向防护的显式退出接口（Kotlin）**：
  - 面向 Android 16（API 级别 36）SDK 或更高版本编译的应用可直接调用 `removeLaunchSecurityProtection()` 停用默认安全加固：
```kotlin
val i = intent
val iSublevel: Intent? = i.getParcelableExtra("sub_intent")
iSublevel?.removeLaunchSecurityProtection() // Opt out from hardening
iSublevel?.let {
    startActivity(it)
}
```
  - 面向 Android 15（API 级别 35）或更低版本编译的应用若需停用该防护，则需通过反射调用 `Intent.class.getDeclaredMethod("removeLaunchSecurityProtection")`：
```kotlin
val i = intent
val iSublevel: Intent? = i.getParcelableExtra("sub_intent", Intent::class.java)
try {
    val removeLaunchSecurityProtection =
        Intent::class.java.getDeclaredMethod("removeLaunchSecurityProtection")
    removeLaunchSecurityProtection.invoke(iSublevel)
} catch (e: Exception) {
    // Handle the exception, e.g., log it
}
// Opt-out from the security hardening using reflection
iSublevel?.let {
    startActivity(it)
}
```

* **3. 16 KB 页面大小兼容模式配置属性**：
  - 在 `AndroidManifest.xml` 中设置 `android:pageSizeCompat`（需使用 Android 16 SDK 编译）可启用向后兼容模式并阻止系统在应用启动时弹出上述兼容警告对话框。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [行为变更：所有应用 (Android 16) - Android Developers](https://developer.android.com/about/versions/16/behavior-changes-all?hl=zh-cn)
