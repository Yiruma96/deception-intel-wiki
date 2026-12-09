# [事件] Android 18（API 38，2026-12-03发布）禁止Intent隐式URI授权（EXTRA_STREAM与EXTRA_OUTPUT）：封堵跨应用分享与拍照意图文件泄露

* **攻击类型**：高危权限诱导与跨应用 Intent URI 隐式授权边界（系统停止为 `ACTION_SEND` / `ACTION_SEND_MULTIPLE` 的 `EXTRA_STREAM` 与 `ACTION_IMAGE_CAPTURE` 的 `EXTRA_OUTPUT` 自动附加隐式 URI 读写权限）
* **活跃时间与地区**：2026-12-03 发布 Android 18 Beta 1（Build `DP21.261120.006`，安全补丁级别 `2026-11-05`，Google Play services `26.41.31`） · 全球 · 适用于所有面向 Android 18（API level 38）及以上版本（`targetSdkVersion >= 38`）的应用（注：Beta 1 阶段暂未开启强制拦截；`StrictMode.detectImplicitUriPermissionGrant` 自 Android 17 起已提供检测支持）
* **涉事软件与样本**：涉事平台与系统机制为 Android 18（API level 38）、`Intent.ACTION_SEND`、`Intent.ACTION_SEND_MULTIPLE`（`EXTRA_STREAM` content URI）、`Intent.ACTION_IMAGE_CAPTURE` 及相关拍摄意图（`EXTRA_OUTPUT`）、`Intent.FLAG_GRANT_READ_URI_PERMISSION`、`Intent.FLAG_GRANT_WRITE_URI_PERMISSION`、`StrictMode.detectImplicitUriPermissionGrant`、动态权限树废弃 API（`PackageManager.addPermission`、`addPermissionAsync`、`removePermission`）；无关联恶意样本、包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨应用分享或拍照 Intent 发起与历史隐式授权风险面

* **行为序列与强迫交互**：
  1. 在 Android 18 之前的系统行为中，当发送方应用构造 `ACTION_SEND` 或 `ACTION_SEND_MULTIPLE` 分享意图（通过 `EXTRA_STREAM` 携带 `content://` URI），或发起 `ACTION_IMAGE_CAPTURE` 等拍摄意图（通过 `EXTRA_OUTPUT` 指定输出文件 URI）时，即使发送方未显式设置授权标志，Android 系统也会自动向目标接收应用授予对应的隐式 URI 访问权限（分享意图授予读权限，拍摄意图授予读/写权限）。
  2. 若同机存在恶意或未受信任应用注册了对应的分享/拍摄 `Intent` 接收器并被用户或系统调度选中，在早期隐式授权机制下即可自动获得 `EXTRA_STREAM` 或 `EXTRA_OUTPUT` 指向的 Content URI 读写访问权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 18 切断隐式 URI 自动授权机制（API level 38+）

* **行为序列与强迫交互**：
  1. 2026-12-03 发布的《Android 18 Release Notes（Beta 1）》在 `Privacy and security -> Restrict implicit URI grants` 章节明确：当发送方应用以 Android 18（API level 38）或更高版本为目标 SDK 时，系统不再为 `ACTION_SEND`、`ACTION_SEND_MULTIPLE`（`EXTRA_STREAM` 中的 content URI）以及 `ACTION_IMAGE_CAPTURE` 和相关拍摄意图（`EXTRA_OUTPUT`）自动添加隐式 URI 授权。
  2. Android 18 Beta 1 暂未强制实施该限制，为开发者预留了审计与迁移窗口期。
  3. 同一安全板块及核心运行时变更中，Android 18 同步推进两项配套加固：将动态权限树 API（`PackageManager.addPermission`、`addPermissionAsync`、`removePermission`）标记为废弃并计划在后续版本变更为无操作（no-op），要求所有权限在 `AndroidManifest.xml` 中静态声明；同时在 Skia 图形栈中启用 Rust PNG 编解码器替代原有 C++ `libpng` 库，防范渲染不可信 PNG 或内嵌 PNG 的 ICO 图像时发生内存破坏漏洞。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：发送方显式最小化授权与接收方缺失降级

* **行为序列与强迫交互**：
  1. 发送方应用必须显式赋予最小必要权限：对 `ACTION_SEND` / `ACTION_SEND_MULTIPLE` 分享意图显式添加 `Intent.FLAG_GRANT_READ_URI_PERMISSION`；对 `ACTION_IMAGE_CAPTURE` 及相关拍摄意图同时显式添加 `Intent.FLAG_GRANT_READ_URI_PERMISSION` 与 `Intent.FLAG_GRANT_WRITE_URI_PERMISSION`。
  2. 接收方应用在处理上述传入 `Intent` 时，必须检查授权标志是否完整，并在发送方未显式授权时妥善处理缺失权限的情形（handle missing grants）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：StrictMode 与 Logcat 审计检测

* **行为序列与强迫交互**：
  1. 开发者可在测试中启用自 Android 17 起提供的 `StrictMode` 检查项 `detectImplicitUriPermissionGrant` 以捕获未显式声明 URI 授权的 Intent 调用。
  2. 亦可通过检索 Logcat 中的告警日志字符串 `"Please set the grant explicitly in the app"` 定位受影响的跨应用分享或拍摄 Intent 链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Release notes (Android 18) - Android Developers](https://developer.android.com/about/versions/18/release-notes)
