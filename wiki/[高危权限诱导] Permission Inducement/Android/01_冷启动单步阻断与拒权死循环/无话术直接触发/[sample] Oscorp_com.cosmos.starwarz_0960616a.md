# [sample] Oscorp 银行远控木马独立守护进程 8 秒四连权限闸门与透明 React 无限重入逼宫分析（com.cosmos.starwarz / 0960616a）

* **攻击类型**：高危权限诱导 · Android 无障碍服务与设备管理器劫持（银行木马 / 远控窃密）
* **活跃时间与地区**：2026 年在野捕获（MalwareBazaar 收录样本） · 定向面向意大利语用户（应用与服务名伪装为 `"Protezione Cliente"`） · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：Oscorp / UBEL
  * 伪装应用名：`Protezione Cliente`（意大利语「客户保护」）；设备管理器伪装名：`Android System`
  * 包名与服务名：包名 `com.cosmos.starwarz`（`targetSdk=26`）；无障碍服务 `com.cosmos.starwarz.AutoService`；独立守护服务 `com.cosmos.services.Geny2`（运行于 `.Geny22` 进程）；远端覆盖层加载组件 `com.cosmos.chain.Inz`
  * 远端注入接口：`g.Xz + "uploads/injects/<typ>.php?p=<botid>"`
  * 高危权限（Manifest 声明 32 项权限）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`，以及 `MediaProjection` 录屏能力
  * 样本哈希与总库路径：SHA-256 `0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Oscorp_0960616a0aeb7808.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动零 UI 隐身与独立守护进程托管

* **行为序列与强迫交互**：
  1. 样本安装后，入口组件 `MainActivity`、`React` 与 `Inz` 均配置为全透明主题（`Theme.Transparent`）并从最近任务列表隐藏（`excludeFromRecents=true`）。
  2. `MainActivity#onCreate` 冷启动时不展示任何业务界面，立即调用 `MainActivity#disable()` 禁用自身桌面图标实现隐身。
  3. 同步执行 `startService(Geny2)` 启动独立子进程 `.Geny22` 中的守护服务 `com.cosmos.services.Geny2`，在其 `onStartCommand` 内启动 `Timer.scheduleAtFixedRate(..., 0L, 8000L)`，以每 8 秒一次的固定节拍驱动四道系统权限闸门，确保即使主进程被划掉，后台守护仍持续运行。
* **真实诱骗原话 / 界面文案**：本阶段采用零 UI 零文案隐身策略（无应用内引导页、无 HTML 诱骗页，且无障碍服务描述字段设为空字符串 `""`）。

#### 阶段 2：8 秒轮询直跳系统无障碍列表与全权控制诱导

* **行为序列与强迫交互**：
  1. 独立进程定时回调 `b.b.c.c#run` 每 8 秒检测 `Geny2.e(context)`（核查系统 `accessibility_enabled` 与 `AutoService` 启用状态）。
  2. 只要无障碍服务未开启，后台即零文案直接强跳系统 `ACTION_ACCESSIBILITY_SETTINGS`。在真机系统无障碍设置页「DOWNLOADED APPS」栏目下，恶意服务以 Google Play 样式图标配合意大利语名称 `"Protezione Cliente"`（状态 `Off`）呈现；点入服务详情页后可见 `Use Protezione Cliente` 开关及快捷方式选项，描述区域显示 `"No description provided."`。
  3. 尝试开启 `Use Protezione Cliente` 时，系统弹出高危权限确认框，列明 `View and control screen`（读取屏幕全部内容并在其他应用上显示）与 `View and perform actions`（追踪交互并代为操作应用）。真机测试中点击 `Deny` 拒绝授权后，测试序列返回桌面启动器（+2.0s 与 +10.5s 保持静默）；在样本完整后台状态机中，只要未获授权，8 秒定时器仍会持续重新拉起无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务伪装标识与系统授权确认框文案（真机实测画面）】**
> * `"Protezione Cliente"`（客户保护）
> * `"No description provided."`（未提供描述）
> * `"Allow Protezione Cliente to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."`（允许 Protezione Cliente 完全控制您的设备吗？完全控制权限适用于协助无障碍需求的应用，而不适用于大多数应用。）

![阶段 2 实景（本机实拍）：系统无障碍列表页面中以 Google Play 图标伪装展示的「Protezione Cliente (Off)」条目](../../../../assets/samples/android/0960616a0aeb_raw_frame.png)

![阶段 2 实景（本机实拍）：7 帧真机 UTG 完整流转，记录从系统无障碍列表、服务详情页（No description provided.）到弹出 Allow full control of your device 高危授权框及拒绝后返回桌面的全过程](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：使用情况访问、电池白名单与透明 React 批量权限无限重入逼宫

* **行为序列与强迫交互**：
  1. **使用情况访问闸门**：一旦无障碍授权通过（`Geny2.e() == true`）且 `Geny2.d() == false`（检测 `AppOps android:get_usage_stats` 未放行），下一轮 8 秒定时立即强跳 `android.settings.USAGE_ACCESS_SETTINGS`，并利用已获取的 `AutoService` 自动点击放行。
  2. **电池优化白名单闸门**：当 `PowerManager.isIgnoringBatteryOptimizations == false` 时，强跳 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，随后执行 `SystemClock.sleep(3000)` 延时 3 秒衔接下一闸门。
  3. **透明 `React` 批量全权无限重入循环**：紧接着拉起全透明 `React` Activity，`React#onCreate` 调用 `R()` 遍历 `PackageInfo.requestedPermissions` 并一次性发起 `requestPermissions(..., 124)`。`React#onRequestPermissionsResult` 逐项扫描授权结果数组，**只要任意一项危险权限返回 `-1`（`PERMISSION_DENIED`），即立刻以 `flags=335544320` 重新调用 `startActivity(React.class)` 自我重入**，迫使用户将短信、录音、相机、通话等全部权限点击允许才能脱身。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程以系统原生权限弹窗连续施压实现强制授权）。

#### 阶段 4：远端银行覆盖层注入、WebRTC 远控与防撤权锁死

* **行为序列与强迫交互**：
  1. 全部权限就绪后，`com.cosmos.chain.Inz` 根据前台运行的银行应用包名，动态加载远端 `g.Xz + "uploads/injects/<typ>.php?p=<botid>"` 银行密码钓鱼覆盖层页面窃取账户凭据，并结合短信拦截、录音、相机及 `MediaProjection` 录屏与 WebRTC 能力实施实时远程控制。
  2. 样本采用双轨身份分裂伪装：无障碍服务称 `"Protezione Cliente"`，而设备管理器则伪装成 `"Android System"`。当 `AutoService` 检测到用户试图停用 `"Android System"` 设备管理器或撤销 `"Protezione Cliente"` 无障碍权限时，立即触发 `GLOBAL_ACTION_HOME` 将用户强行弹回桌面，锁死撤权与卸载路径。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器伪装名称（源码/配置实证）】**
> * `"Android System"`（Android 系统）

---

### 真实样本静态逆向与代码对抗特征

* **二进制封装与清单权限**：未加壳标准 APK，内含 1 个未加壳 DEX（共 `1,346,156` 字节），无商用加壳特征；`AndroidManifest.xml` 共声明 32 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
* **无障碍全局通配与零描述隐匿**：`com.cosmos.starwarz.AutoService` 声明 `canRetrieveWindowContent=True`，监听范围全局通配（未限定 `packageNames`），无障碍描述刻意设为空串 `""`，刻意规避基于应用内诱导文案的静态文本识别。
* **全透明与桌面隐身配置**：`MainActivity`、`React`、`Inz` 均设置 `Theme.Transparent` 与 `excludeFromRecents=true`，`MainActivity#onCreate` 调用 `#disable()` 隐藏桌面图标。
* **独立子进程状态机与无限重入代码锚点**：
  * 独立进程 `.Geny22` 托管 `com.cosmos.services.Geny2`，`onStartCommand` 启动 `Timer.scheduleAtFixedRate(..., 0L, 8000L)`；状态轮询函数 `b.b.c.c#run` 依次校验 `Geny2.e(context)`、`Geny2.d()` 与 `PowerManager.isIgnoringBatteryOptimizations`，顺序强跳 `ACTION_ACCESSIBILITY_SETTINGS` → `android.settings.USAGE_ACCESS_SETTINGS` → `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
  * `React#onCreate` → `R()` 读取 `PackageInfo.requestedPermissions` 发起 `requestPermissions(..., 124)`；`React#onRequestPermissionsResult` 检出任一 `iArr[i] == -1` 即以 `flags=335544320` 重启 `React.class`。
  * 远端注入通过 `com.cosmos.chain.Inz` 动态拼接加载 `g.Xz + "uploads/injects/<typ>.php?p=<botid>"`；防撤权通过 `AutoService` 执行 `GLOBAL_ACTION_HOME`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样单包逆向分析档案，未关联独立外部网页报告（归属事件可参阅本地维基 `[事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马`）。
* **真实下载样本**：
  * MalwareBazaar 收录样本（`Oscorp / UBEL`），完整 SHA-256：`0960616a0aeb78083983043d46d7fb6283550f5ea6335a5e88a3194fed9afdf4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Oscorp_0960616a0aeb7808.apk`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Oscorp__0960616a0a.apk`）
