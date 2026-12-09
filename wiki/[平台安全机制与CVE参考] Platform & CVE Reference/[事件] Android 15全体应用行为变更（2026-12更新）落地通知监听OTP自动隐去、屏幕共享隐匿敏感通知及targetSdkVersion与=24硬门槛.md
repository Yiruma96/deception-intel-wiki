# [事件] Android 15全体应用行为变更（2026-12更新）落地通知监听OTP自动隐去、屏幕共享隐匿敏感通知及targetSdkVersion与=24硬门槛

* **攻击类型**：高危权限诱导与平台反诱骗安全基线演进（针对恶意应用声明低 `targetSdkVersion` 规避运行时权限、`NotificationListenerService` 窃取动态密码 OTP、以及 `MediaProjection` 屏幕共享期间窥屏窃密的系统级防护变更）
* **活跃时间与地区**：2024 年 Android 15（含 Android 15 QPR1）发布至今，文档于 2026 年 12 月维护归档 · 全球 · 原文为官方平台行为变更技术文档，未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：涉事平台为 Android 15（含 Android 15 QPR1）及运行于其上的全体应用（无论 `targetSdkVersion` 为何值）；涉及核心系统组件与权限机制包括最低目标 SDK 门槛（`targetSdkVersion >= 24`、`INSTALL_FAILED_DEPRECATED_SDK_VERSION`、`adb install --bypass-low-target-sdk-block`）、`NotificationListenerService` 动态密码（OTP）隐去、配套设备管理器（Companion Device Manager）豁免通道、屏幕共享防护（`setPublicVersion()`、`setContentSensitivity`、“停用屏幕共享防护”开发者选项）、媒体投影状态栏条状标签（Screen share / Cast / Record）、`FLAG_STOPPED` 强制停止状态与微件停用（`ApplicationStartInfo.wasForceStopped()`、`ACTION_BOOT_COMPLETED`）、私密空间权限（`ROLE_HOME`、`ACCESS_HIDDEN_PROFILES`、`CATEGORY_APP_MARKET`）以及后台网络访问限制（原文未涉及具体恶意软件样本哈希或 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低目标 API 版本装包规避与旧版权限模型利用

* **行为序列与强迫交互**：
  1. 在历史攻击模式中，恶意软件常刻意以较低的 Android API 级别为目标平台（例如声明 `targetSdkVersion` 为 22），以绕过高版本系统引入的安全性与隐私保护机制（如 2015 年 Android 6.0 Marshmallow / API 级别 23 引入的运行时权限模型）。
  2. 在 Android 14 的既有基础上，Android 15 进一步将可安装应用的最低 `targetSdkVersion` 从 23 提高至 **24**。
  3. 任何尝试新安装 `targetSdkVersion < 24` APK 的行为均会被系统直接拦截并报错失败（Logcat 记录 `INSTALL_FAILED_DEPRECATED_SDK_VERSION`）；仅在升级至 Android 15 前已安装的旧应用会继续保留，开发者调试测试旧版应用需通过 ADB 显式传入 `--bypass-low-target-sdk-block` 参数绕过阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：通知监听服务（NotificationListenerService）拦截 OTP 明文的阻断与豁免边界

* **行为序列与强迫交互**：
  1. 诱导用户授予通知读取权（`NotificationListenerService`）是窃取短信/应用动态密码（OTP）的常见路径。
  2. Android 15 对全体应用实施**动态密码（OTP）隐去（OTP Redaction）**：当系统在通知中检测到 OTP 时，会阻止实现 `NotificationListenerService` 的不受信任应用读取该通知中的未隐去明文内容。
  3. 文档同时明确了豁免边界：**配套设备管理器（Companion Device Manager）关联等受信任应用不受这些限制**，仍可接触受保护的通知内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：屏幕共享与投屏期间敏感内容隐匿及 QPR1 醒目状态栏警示

* **行为序列与强迫交互**：
  1. 屏幕投影漏洞或诱导屏幕共享可在用户未察觉屏幕正在被共享的情况下，泄露用户的财务信息、登录凭据与动态密码等私密数据。
  2. Android 15 在屏幕共享会话期间自动执行多层防护：
     - 默认隐藏通知内容（若应用实现了 `setPublicVersion()` 则显示公开替代通知，否则直接隐去通知内容而不提供额外背景信息）；
     - 向远程观看者自动隐藏密码输入等敏感字段，开发者亦可使用 `setContentSensitivity` 手动标记敏感界面区域；
     - 若在屏幕共享期间检测到动态密码（OTP），系统会隐藏该时段内发布通知的应用的 Activity（应用内容在启动时对远程查看器隐藏）。
  3. 为测试或演示用途，开发者可在“开发者选项”中手动开启“停用屏幕共享防护”以豁免防护；系统默认自带的屏幕录制工具因录制内容保留在设备本地而不受此限。
  4. 自 **Android 15 QPR1** 起，系统在状态栏左上角展示醒目的大型红色计时条状标签（分别对应 `Screen share`、`Cast`、`Record`），提醒用户当前正在进行屏幕投影；用户可直接点按该条状标签一键停止共享、投屏或录制，且当设备进入锁屏状态时屏幕投影会自动停止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Android 15 QPR1 屏幕共享、投屏与录制状态栏红色计时条状标签提示](../assets/report_screenshots/p1_perm/developer-android-com-965425b71b_0d5f678d.png)

#### 阶段 4：后台持久化遏制（强制停止状态、私密空间锁定与生命周期外断网）

* **行为序列与强迫交互**：
  1. **软件包 `FLAG_STOPPED` 停止状态强化**：用户在 AOSP 构建中长按应用图标选择“强制停止”后，Android 15 会取消该应用的所有待处理 intent（PendingIntent）并灰显停用其所有桌面微件（widget）；除非用户后续直接启动应用或通过 Sharesheet、动态壁纸等间接交互将其移出停止状态（此时系统才会下发 `ACTION_BOOT_COMPLETED` 广播），否则应用无法自行恢复运行（新增 `ApplicationStartInfo.wasForceStopped()` 检测接口）。
  2. **私密空间（Private Space）隔离**：用户锁定私密空间后，其中所有应用立即停止运行且无法执行任何前台或后台活动（含通知展示），且在锁定状态下对搜索等机制完全不可见；默认启动器（持有 `ROLE_HOME`）须声明 `ACCESS_HIDDEN_PROFILES` 普通权限方可管理私密空间容器，应用商店须在 `<intent-filter>` 中声明 `CATEGORY_APP_MARKET` 方可响应私密空间“安装应用”隐式 intent。
  3. **后台网络访问限制**：应用在有效进程生命周期之外发起网络请求将直接抛出 `UnknownHostException` 或其他套接字相关 `IOException`，阻断非活跃状态下的静默后台外联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **低目标 SDK 版本安装拦截报错与 ADB 绕过命令（原文披露）**：
  * 尝试在 Android 15 上安装 `targetSdkVersion < 24` 的应用时，系统安装失败并在 Logcat 输出如下错误信息：
    ```text
    INSTALL_FAILED_DEPRECATED_SDK_VERSION: App package must target at least SDK version 24, but found 7
    ```
  * 仅限调试测试场景可通过 ADB 显式绕过低版本拦截：
    ```bash
    adb install --bypass-low-target-sdk-block FILENAME.apk
    ```
* **关键安全 API 与清单配置边界（原文披露）**：
  * 通知监听与 OTP 隐去：`NotificationListenerService`（不受信任应用读取含 OTP 通知时明文被自动隐去；配套设备管理器关联应用豁免）。
  * 屏幕共享敏感隐藏：`Notification.Builder.setPublicVersion()`（不安全情境下替换通知展示）；`View.setContentSensitivity`（手动标记敏感区域对远程观看者隐藏）。
  * 私密空间可见性与安装接口：启动器需持有 `ROLE_HOME` 并在 Manifest 声明 `ACCESS_HIDDEN_PROFILES`，调用 `getLauncherUserInfo()`、`requestQuietModeEnabled()`、`isQuietModeEnabled()` 并监听 `ACTION_PROFILE_AVAILABLE` / `ACTION_PROFILE_UNAVAILABLE`（附 `EXTRA_USER`）；应用商店需在 `<intent-filter>` 中配置 `<category>` 为 `CATEGORY_APP_MARKET`。
  * 停止状态查询：`ApplicationStartInfo.wasForceStopped()`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [行为变更：所有应用（Android 15） - Android Developers](https://developer.android.com/about/versions/15/behavior-changes-all?hl=zh-cn)
