# [sample] Android SwiftSlate（系统效率与通用辅助）合规按需无障碍引导与良性对照实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为首页状态卡透明按需跳转 + 可关闭故障告知型开源 AI 文本助手，无诱导、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发，开发者署名 Musheer Alam）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`SwiftSlate` / `com.musheer360.swiftslate`（F-Droid 开源 AI 文本替换助手；桌面显示名 `SwiftSlate`，系统无障碍列表服务名 `SwiftSlate Assistant`，三方身份语义一致，无空白/同形字或 `activity-alias` 伪装）
  * **无障碍服务类与静态配置**：`com.musheer360.swiftslate.service.AssistantService`（`res/xml/accessibility_service_config.xml`：事件类型仅 `typeViewTextChanged`，`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=True`，监听范围未限定 `packageNames`，`android:description` 引用 `@string/accessibility_service_desc`）
  * **共现高危权限**：无（无 `SYSTEM_ALERT_WINDOW`、无 `QUERY_ALL_PACKAGES`）
  * **SHA-256**：`5303b2ac80c3861b05092494f593a267085636dfd34f37e00c3c7a8d5dce2597`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_5303b2ac80c3861b.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.musheer360.swiftslate__5303b2ac80.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动 Dashboard 状态卡展示（无强制弹窗）

* **行为序列与交互特征**：
  1. 应用冷启动进入单 `Activity` 架构的 `com.musheer360.swiftslate.MainActivity`（Compose 界面，Manifest 仅含 `MainActivity` 与处理文本选区动作的 `ProcessTextActivity`）。
  2. 首页 `Dashboard` 展示服务状态卡片（基于 `c5.j` 调用 `AccessibilityManager.getEnabledAccessibilityServiceList(16)` 的实时查询结果），显示 `Inactive` 状态圆点、`Enable` 按钮及 `API Keys / 0 keys configured / Add an API key to get started.` 引导。
  3. 用户可自由浏览底部导航栏切换命令列表、API 密钥配置或通过 `PROCESS_TEXT` 手动调用，全程不弹出任何强制无障碍授权对话框或倒计时遮罩。
* **真实诱骗原话 / 界面文案**：

> **【Dashboard 状态卡界面原文（res/values/strings.xml）】**
> * `"Dashboard"` / `"Inactive"` / `"Active"` / `"Enable"`（仪表盘 / 未启用 / 已启用 / 启用）
> * `"API Keys — 0 keys configured — Add an API key to get started."`（API 密钥 — 已配置 0 个密钥 — 添加 API 密钥以开始使用。）

![阶段 1 实景（本机实拍）：SwiftSlate MainActivity Dashboard 首页真实画面，展示 Inactive 状态与 Enable 按钮、API 密钥配置提示及统计卡片，无任何强制弹窗或覆盖遮罩](../../../assets/samples/android/5303b2ac80c3_raw_frame.png)

#### 阶段 2：点击 Enable 跳转系统无障碍设置页

* **行为序列与交互特征**：
  1. 仅当用户主动点击 Dashboard 上的 `Enable`（`service_enable`）按钮时，`iv.a()` 协程的 `case 0` 分支清除 `service_died_at` 状态并调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 直接跳入系统无障碍列表页（`default` 分支仅清理状态，不跳转）。
  2. 系统列表中 `DOWNLOADED APPS` 显示 `SwiftSlate Assistant`，进入详情页可见透明的功能描述（键入触发指令时提供系统级 AI 文本替换）。
  3. 全包未使用 `TYPE_ACCESSIBILITY_OVERLAY`、未申请悬浮窗权限、无仿冒系统开关页、无 WebView/HTML 引导页，也未出现 `ACTION_APPLICATION_DETAILS_SETTINGS`（无 Android 13+ 受限设置教学）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项原文（res/values/strings.xml `accessibility_service_label` / `accessibility_service_desc`）】**
> * `"SwiftSlate Assistant"`（SwiftSlate 助手）
> * `"Provides system-wide AI text replacements when trigger commands are typed."`（在输入触发指令时提供系统级 AI 文本替换。）

#### 阶段 3：拒权安全降级与服务中断可关闭告知

* **行为序列与交互特征**：
  1. **系统告警拒权返回**：实机测试中用户在系统弹窗 `"Allow SwiftSlate Assistant to have full control of your device?"` 点击 `Deny` 拒权并返回应用后，`c5.j` 重新查询系统已启用服务列表，Dashboard 平稳回显 `Inactive` 与 `Enable`，+2.0s 与 +10.5s 观测均未触发 `onResume` 自动重跳或定时器拉起，用户仍可继续配置 API Key 与命令。
  2. **服务异常中断可关闭提示**：仅当已运行的后台服务发生未捕获异常崩溃时，`ru1.uncaughtException` 写入 `service_died_at`，`qd.r` 驱动 `MainActivity` 弹出原生告知对话框（标题 `SwiftSlate was interrupted`），附带显式 `Dismiss` 按钮供用户一键关闭，不自动强跳设置页。
  3. **获权后最小化执行**：`AssistantService.onServiceConnected` 仅初始化命令仓库与网络客户端并监听 `typeViewTextChanged` 事件，全包未使用 `performGlobalAction`、`GLOBAL_ACTION_BACK`/`HOME` 干预撤权，`onDestroy` 仅做状态清理。
* **真实诱骗原话 / 界面文案**：

> **【服务异常终止告知弹窗原文（res/values/strings.xml `dashboard_service_killed_*`）】**
> * `"SwiftSlate was interrupted"`（SwiftSlate 被中断）
> * `"The background service stopped unexpectedly. Re-enable it in accessibility settings to keep using commands."`（后台服务意外停止，请到无障碍设置中重新启用以便继续使用命令。）
> * `"Dismiss"`（关闭）

![阶段 3 实景（本机实拍）：SwiftSlate 8 帧 UTG 完整流转，展示点击 Enable 跳转系统 Accessibility 列表、查看 SwiftSlate Assistant 服务详情说明、在系统权限弹窗点击 Deny 拒权后返回 Dashboard 稳定回显 Inactive 的全过程](../../../assets/samples/android/5303b2ac80c3_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：`AndroidManifest.xml`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及 R8 混淆后的控制流（`iv`、`c5`、`qd`、`ru1`）均完整静态可读；未发现加壳、AES 密文载荷、动态加载或远端 HTML 引导页。
* **合规配置核验**：`isAccessibilityTool="true"`、`canRetrieveWindowContent="true"` 与事件类型 `typeViewTextChanged` 与其“输入触发词后执行系统级 AI 文本替换”的真实核心功能相符，不构成虚假工具属性伪装，且无防撤权逻辑。
* **关键代码与资源锚点**：
  * 首页与唯一跳转点：`com.musheer360.swiftslate.MainActivity#onCreate`、`iv#a`（`case 0` 执行 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`）
  * 状态查询与异常恢复提示：`c5#j`（`AccessibilityManager.getEnabledAccessibilityServiceList(16)`）、`ru1#uncaughtException`、`qd#r`
  * 无障碍服务实现与声明：`com.musheer360.swiftslate.service.AssistantService#onServiceConnected`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`accessibility_service_desc`、`accessibility_service_label`、`dashboard_service_killed_title` / `message` / `dismiss`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（com.musheer360.swiftslate_299.apk）](https://f-droid.org/repo/com.musheer360.swiftslate_299.apk)
* **真实下载样本**：
  * 完整 SHA-256：`5303b2ac80c3861b05092494f593a267085636dfd34f37e00c3c7a8d5dce2597`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_5303b2ac80c3861b.apk`
