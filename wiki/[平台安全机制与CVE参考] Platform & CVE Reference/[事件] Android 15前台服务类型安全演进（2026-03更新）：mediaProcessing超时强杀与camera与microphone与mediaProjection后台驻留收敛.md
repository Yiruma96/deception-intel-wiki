# [事件] Android 15前台服务类型安全演进（2026-03更新）：mediaProcessing超时强杀与camera与microphone与mediaProjection后台驻留收敛

* **攻击类型**：高危权限诱导与系统后台驻留收敛机制（针对伪装媒体处理长期后台驻留、以及借开机广播 `BOOT_COMPLETED` 自启摄像头、麦克风、屏幕投影 `mediaProjection` 等高敏前台服务的平台约束）
* **活跃时间与地区**：Android 15（API 级别 35）及 Android 14（API 级别 34，`microphone` 限制起效版本）演进，文档于 2026 年 3 月维护更新 · 全球 · 原文为 Android Developers 官方前台服务变更规范，未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：涉事平台为 Android 15（API 级别 35）及面向 API 34/35 的全部应用；涉及核心清单属性、权限与系统回调包括 `android:foregroundServiceType="mediaProcessing"`、`FOREGROUND_SERVICE_MEDIA_PROCESSING`、`FOREGROUND_SERVICE_TYPE_MEDIA_PROCESSING`、`Service.onTimeout(int, int)`、`Service.stopForeground()`、`Service.stopSelf()`，以及 `BOOT_COMPLETED` 广播接收器受限前台服务类型（`camera`、`dataSync`、`mediaPlayback`、`mediaProjection`、`phoneCall`、`microphone`）（原文未涉及具体恶意软件样本哈希或 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：耗时媒体处理前台服务的 6 小时硬限额约束

* **行为序列与强迫交互**：
  1. Android 15 新增 `mediaProcessing` 前台服务类型（在清单 `android:foregroundServiceType` 中声明为 `mediaProcessing`，并声明权限 `FOREGROUND_SERVICE_MEDIA_PROCESSING`，调用 `startForeground()` 时传入常量 `FOREGROUND_SERVICE_TYPE_MEDIA_PROCESSING`，无额外运行时前提条件），用于媒体格式转码等耗时后台操作。
  2. 系统对 `mediaProcessing` 前台服务施加严格时长上限：正常情况下，**每 24 小时仅允许累计运行 6 小时**，且该 6 小时配额由同一应用内的所有 `mediaProcessing` 前台服务共同分摊。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：超时回调触发与未及时收尾的 ANR 强制终止

* **行为序列与强迫交互**：
  1. 正常情况下，媒体处理任务结束或进入失败状态后，服务必须主动调用 `Service.stopForeground()` 与 `Service.stopSelf()` 彻底停止服务。
  2. 一旦达到 6 小时超时阈值，Android 15 系统会触发服务的 `Service.onTimeout(int, int)` 回调方法；服务此时仅剩**数秒（a few seconds）**时间窗口调用 `Service.stopSelf()`。
  3. 若服务未在该数秒窗口内调用 `Service.stopSelf()`，系统将直接触发 ANR 并强杀进程，同时抛出明确错误信息 `"A foreground service of <fgs_type> did not stop within its timeout: <component_name>"`。
  4. 注：在 Android 14 及更低版本上不存在 `Service.onTimeout(int, int)` 回调；若旧版本系统上媒体处理服务达到超时，系统会直接将该应用置入缓存（cached）状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`BOOT_COMPLETED` 开机自启高敏采集与后台驻留前台服务全面封堵

* **行为序列与强迫交互**：
  1. 为遏制应用在设备重启后于用户无感知状态下静默拉起音视频监听、录屏与数据同步等持久化后台能力，平台收紧了 `BOOT_COMPLETED` 广播接收器启动前台服务的权限边界。
  2. 目标平台为 **Android 14（API 级别 34）及更高版本**的应用，已禁止从 `BOOT_COMPLETED` 广播接收器启动 `microphone`（麦克风）前台服务。
  3. 目标平台为 **Android 15（API 级别 35）及更高版本**的应用，进一步禁止从 `BOOT_COMPLETED` 广播接收器启动以下五类前台服务：
     - `camera`（摄像头采集）
     - `dataSync`（数据同步）
     - `mediaPlayback`（媒体播放）
     - `mediaProjection`（媒体投影 / 屏幕录制与共享）
     - `phoneCall`（通话）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 前台服务声明与超时收尾接口（原文披露）**：
  * `android:foregroundServiceType`：`mediaProcessing`
  * Manifest 权限：`FOREGROUND_SERVICE_MEDIA_PROCESSING`
  * `startForeground()` 常量：`FOREGROUND_SERVICE_TYPE_MEDIA_PROCESSING`
  * 超时处理回调：`Service.onTimeout(int, int)`（仅 Android 15+ 可用），须在数秒内调用 `Service.stopSelf()`，否则触发以下 ANR 错误消息：
    ```text
    A foreground service of <fgs_type> did not stop within its timeout: <component_name>
    ```
* **`BOOT_COMPLETED` 广播接收器自启禁令覆盖类型**：
  * `targetSdkVersion >= 34`（Android 14+）：`microphone`
  * `targetSdkVersion >= 35`（Android 15+）：`camera`、`dataSync`、`mediaPlayback`、`mediaProjection`、`phoneCall`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Changes to foreground service types for Android 15 - Android Developers](https://developer.android.com/about/versions/15/changes/foreground-service-types)
