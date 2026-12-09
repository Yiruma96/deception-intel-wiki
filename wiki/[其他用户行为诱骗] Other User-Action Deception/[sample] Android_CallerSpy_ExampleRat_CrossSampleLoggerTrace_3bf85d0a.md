# [sample] Android_CallerSpy_ExampleRat_CrossSampleLoggerTrace_3bf85d0a（CallerSpy 间谍木马实样：空白闪退保活与零引导无障碍窃密）

* **攻击类型**：其他用户行为诱骗 · Android 静默间谍木马（空白启动页闪退保活 + 伪装聊天前台通知 + 无说明无障碍服务静默潜伏 + 跨样本配置复用）
* **活跃时间与地区**：2019 年样本（MalRadar 2014–2021 收录，本机静态逆向分析）· 原文未披露具体受害地区、感染规模与涉案金额
* **涉事软件与样本**：应用显示名 `rat`（包名 `com.example.rat`，`targetSdk=22`）；恶意家族 `CallerSpy`；无障碍服务类 `com.example.rat.service.logger`（静态配置 `res/xml/logger.xml` 硬编码监听 `com.example.andres.eventcapture`，运行期覆写为 `com.camacc`）；前台保活服务 `com.example.rat.service.forground_service`；双测试签名证书 `CN=test, OU=test, O=test, L=test, ST=test, C=test`（`META-INF/5EB78A10.RSA`、`META-INF/FDC4ADE0.RSA`）；高危权限 `READ_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`RECORD_AUDIO`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`CALL_PHONE`、`RECEIVE_BOOT_COMPLETED`、`FOREGROUND_SERVICE`（共 21/22 项权限）；SHA-256 `3bf85d0aff5ddc0c57e43b879631ee692d98d01f5c964336471f1cdfe0d291f8`（本地样本总库路径：[CallerSpy_3bf85d0aff5ddc0c.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/CallerSpy_3bf85d0aff5ddc0c.apk)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：测试证书签发与跨样本无障碍配置装配

* **行为序列与强迫交互**：
  1. 攻击者使用示例占位包名 `com.example.rat` 与全字段为 `test` 的双自签名 RSA 证书构建间谍木马，并在资源中保留未清理的测试按钮布局（`res/layout/custom_dialog.xml` 中仅含一个未被引用的 `" Ok "` 按钮）。
  2. 样本将 3 个 Activity 均配置为 `android:excludeFromRecents="true"` 及 `Theme.Transparent` 空白透明壳，并在 `res/xml/logger.xml` 中直接沿用他人样本的目标包配置 `com.example.andres.eventcapture`，同时故意留空 `android:settingsActivity`、`android:description` 与 `android:summary`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（安装包以占位名 `rat` 呈现，未配置面向用户的说明文本）。

#### 阶段 2：冷启动空白闪退与后台作业调度保活

* **行为序列与强迫交互**：
  1. 受害者点击桌面图标 `rat` 启动 `com.example.rat.MainActivity` 后，应用仅加载仅含一个空 `TextView`（`android:text=""`）的布局 `res/layout/activity_main.xml`，界面呈纯空白且不等待任何用户输入。
  2. `MainActivity.onCreate()` 连续调用 5 次 Evernote `JobManager` 的 `JobRequest.Builder.schedule()`（注册 `alive_listener`、`alive_enviorment_scehdular`、`sync_data_locally`、`alive_latest_files_watcher`、`remote_sync` 任务），随后在 `onCreate()` 末尾直接调用 `finish()` 退出前台界面，制造“应用闪退或无法打开”的假象。
  3. 后台进程 `:MyService` 拉起前台服务 `com.example.rat.service.forground_service`，建立不可滑动清除的常驻通知（`setOngoing(true)`），伪装成聊天工具在后台维持 Socket.IO 长连接并监听 `update_status` 指令；全包不含任何 `WebView`、`AlertDialog`、`Toast` 或 `WindowManager` 悬浮窗。
* **真实诱骗原话 / 界面文案**：

> **【常驻前台服务伪装通知（`forground_service.onCreate` 硬编码）】**
> * `"Chat is running"`（聊天正在运行）

#### 阶段 3：零引导静默潜伏与无说明无障碍列表呈现

* **行为序列与强迫交互**：
  1. 与主动弹窗催权的样本不同，该应用全包对 `ACTION_ACCESSIBILITY_SETTINGS`、`ACTION_APPLICATION_DETAILS_SETTINGS`、`android.settings.*` 及 `AccessibilityManager` 均无任何调用，既不检测授权状态，也不跳转系统设置或触发拒绝重跳循环。
  2. 若受害者或配合攻击的操作者手动进入「系统设置 → 无障碍 → 已下载的服务」，列表中仅显示裸名 `rat`，因 `res/xml/logger.xml` 缺失 `android:description` 与 `android:summary`，界面不展示任何功能用途或读取窗口内容的提示。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务条目（`res/values/strings.xml` `app_name`）】**
> * `"rat"`（无任何用途说明文本）

#### 阶段 4：运行期动态改写监听目标与静默拦截采集

* **行为序列与强迫交互**：
  1. 一旦无障碍服务 `com.example.rat.service.logger` 被启用，系统回调 `onServiceConnected()`，服务不向用户展示任何界面反馈（仅输出日志 `Log.v("Hello", "on Service Connected")`）。
  2. 服务在运行期调用 `setServiceInfo` 动态篡改配置，将 `eventTypes` 覆写为 `-1`（监听全部事件类型）、`notificationTimeout` 设为 `100ms`，并将静态 XML 中声明的 `com.example.andres.eventcapture` 替换为新目标包 `com.camacc`，从而绕过浅层静态范围审计。
  3. `onKeyEvent` 拦截并记录设备音量键操作后返回 `true` 吞掉按键事件，同时依赖 `READ_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`RECORD_AUDIO`、`CAMERA` 与 `PROCESS_OUTGOING_CALLS` 权限配合后台 Socket.IO 与 `JobManager` 周期任务持续采集并外传敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后纯后台静默运行，无界面反馈）。

---

### 真实样本静态逆向与代码对抗特征

* **容器结构与反欺骗边界**：标准未加壳单 DEX APK（`classes.dex` 体积 `3,473,436` 字节），无 `assets/` 目录、无本地 HTML/URL 资源、无商业加固壳。`META-INF` 目录同时包含两枚 RSA 测试证书文件（`5EB78A10.RSA` 与 `FDC4ADE0.RSA`），主体全部为占位字段 `test`。
* **空白壳与任务隐藏**：`MainActivity` 等 3 个 Activity 均设置 `android:excludeFromRecents="true"` 与 `Theme.Transparent`；`res/layout/activity_main.xml` 仅含单个 `android:text=""` 的 `TextView`，`onCreate()` 调度 5 个后台作业后立刻 `finish()`。
* **跨样本配置复用与运行期覆写**：
  * `res/xml/logger.xml` 声明 `canRetrieveWindowContent="true"`，静态 `packageNames` 写死为 `com.example.andres.eventcapture`，且 `android:settingsActivity=""`、无 `android:description` / `android:summary`。
  * `com.example.rat.service.logger#onServiceConnected` 在运行期动态将监听参数覆写为 `eventTypes = -1`、`notificationTimeout = 100` 及 `packageNames = "com.camacc"`。
  * `com.example.rat.service.logger#onKeyEvent` 捕获音量键并 `return true` 拦截透传。
* **后台持久化与伪装保活**：`MainActivity.onCreate` 注册 5 项 Evernote `JobManager` 定时任务（`alive_listener`、`alive_enviorment_scehdular`、`sync_data_locally`、`alive_latest_files_watcher`、`remote_sync`），配合声明 `RECEIVE_BOOT_COMPLETED` 与 `FOREGROUND_SERVICE` 的 `forground_service`（运行于独立进程 `:MyService`）建立 `"Chat is running"` 常驻通知维持存活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro — Mobile Cyberespionage Campaign Distributed Through CallerSpy（关联情报源标识）](https://www.trendmicro.com/en_us/research/19/l/mobile-cyberespionage-campaign-distributed-through-callerspy-mounts-initial-phase-of-a-targeted-attack.html)
* **真实下载样本**：
  * `CallerSpy` APK（SHA-256：`3bf85d0aff5ddc0c57e43b879631ee692d98d01f5c964336471f1cdfe0d291f8`）：
    * 样本总库归档：[CallerSpy_3bf85d0aff5ddc0c.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/CallerSpy_3bf85d0aff5ddc0c.apk)
    * 原始样本文件：[CallerSpy__3bf85d0aff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/CallerSpy__3bf85d0aff.apk)
    * 本地静态审计档案：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/CallerSpy__3bf85d0aff/静态审计报告.md)
