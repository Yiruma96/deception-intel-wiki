# [sample] TOASTAMIGO 伪装应用锁压栈全屏半透明 GIF 遮罩与 800ms 拒权循环实测样本（com.agomi.applocker / 5236d23c）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 遮罩劫持
* **活跃时间与地区**：2017 年（MalRadar `MR_007` 在野样本）· 面向英语用户的 Android 设备生态
* **涉事软件与样本**：伪装应用 `Smart AppLocker`（自称应用锁工具 `App Locker` / `Appz Lock Preference`，代码主体实为 `com.luna.powersaver` 电量管理/广告任务及自动安装框架）；包名 `com.agomi.applocker`（内部代码命名空间为 `com.goami.applocker`，存在拼写换位混淆）；恶意家族 `TOASTAMIGO`；高危权限与无障碍能力（静态声明 18 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`，无障碍配置含 `typeAllMask`、`canRetrieveWindowContent`、`canRequestFilterKeyEvents`）；SHA-256 `5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9`（APK 体积 `8,057,434` 字节）；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_5236d23c1c97fbf8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工具外壳伪装与混合命名入驻

* **行为序列与强迫交互**：
  1. 样本以常见实用工具应用锁 `Smart AppLocker`（内部标签 `Appz Lock Preference`）的身份诱骗安装，未采用商业加壳，APK 包名设为 `com.agomi.applocker`，而内部实际代码命名空间为 `com.goami.applocker` 与 `com.luna.powersaver`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动不可取消弹窗阻断与系统版本借口诱导

* **行为序列与强迫交互**：
  1. 应用冷启动进入主列表页（`ApplicationListActivity`）后立即检测自身无障碍服务是否已开启。
  2. 若未开启，随即在深色应用列表上方弹出不可取消的原生蓝色 `Attention` 对话框阻断用户正常操作，以 Android 4.0.3 以上系统兼容要求为借口教用户进入系统设置开启无障碍服务；同时顶部状态栏常驻服务运行中提示营造「应用锁已启用」的既成事实感。
  3. 真机实测点击 `Cancel` 取消将直接导致应用退出，点击 `Confirm` 则跳转系统无障碍设置列表。
* **真实诱骗原话 / 界面文案**：

> **【冷启动 Attention 阻断弹窗文案（真机实测截图核验）】**
> * `"Attention"`（注意，弹窗标题）
> * `"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（本设备版本高于 Android 4.0.3。请进入 设置->无障碍服务->App Locker 并将其打开。）
> * `"Cancel"` / `"Confirm"`（取消 / 确认，底部按钮）

![阶段 2 实景（本机实拍）：Smart AppLocker 深色主列表冷启动弹出不可取消的蓝色 Attention 诱导弹窗，要求前往设置开启 App Locker](../../../../assets/samples/android/5236d23c1c97_raw_frame.png)

#### 阶段 3：系统设置页压栈全屏 GIF 遮罩与 800ms 拒权循环逼迫

* **行为序列与强迫交互**：
  1. 确认跳转进入系统 `Accessibility` 设置页后，应用立即在系统设置页面上方叠加 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 动画遮罩，以动态画面指引用户点击 `Smart AppLocker`（系统无障碍服务未设置独立 `android:label`，仅回退显示应用名，详情描述刻意弱化为「轻松锁定应用」）。
  2. 用户点进 `Smart AppLocker` 服务详情页并拨动开关时，系统弹出高危警告框 `"Allow Smart AppLocker to have full control of your device?"`（列明可读取全部屏幕内容及代为执行交互）。
  3. 真机拒权探针实测在系统警告框点击 `Deny` 并返回应用列表页后，仅隔 `800ms`（真机 `+2.0s` 与 `+10.5s` 探针均确认）原 `Attention` 诱导对话框即再次自动重弹，状态栏持续挂起运行中通知，形成拒绝循环施压。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表详情弱化说明与系统全控警告弹窗文案（真机实测截图核验）】**
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（本服务用于在 Android 4.0.3 及以上版本轻松锁定应用。）
> * `"Allow Smart AppLocker to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."` / `"View and control screen"` / `"View and perform actions"` / `"Allow"` / `"Deny"`（是否允许 Smart AppLocker 完全控制您的设备？……查看和控制屏幕 / 查看和执行操作 / 允许 / 拒绝）

![阶段 3 实景（本机实拍）：Smart AppLocker 8 帧真机动态交互流转图，展示 Attention 弹窗、系统无障碍列表、服务详情、全控警告框拒权以及 +2.0s/+10.5s 自动重弹循环](../../../../assets/samples/android/5236d23c1c97_utg_storyboard.png)

#### 阶段 4：全量无障碍接管与后台广告/自动安装执行

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍授权，样本即可调用 `typeAllMask`、`canRetrieveWindowContent` 与 `canRequestFilterKeyEvents` 权限读取任意前台应用窗口内容并拦截按键。
  2. 结合内部 `com.luna.powersaver` 框架及 `PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`SYSTEM_ALERT_WINDOW` 权限，在后台执行应用使用状态监控、跨应用叠加遮罩、广告任务及静默安装操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与命名空间错配**：
  * APK 体积 `8,057,434` 字节，静态可见性为明文（`clear`），包名为 `com.agomi.applocker`，而内部实际代码命名空间为 `com.goami.applocker` 与 `com.luna.powersaver`，借拼写近似实现品牌与源码命名混淆。
* **无障碍声明与实际能力严重超配**：
  * 无障碍服务未声明独立 `android:label`，在系统无障碍列表直接回退显示应用名 `Smart AppLocker`，`android:description` 仅声明“在 Android 4.0.3 及以上版本轻松锁定应用”。
  * 实际在配置文件中同时申请全事件类型监听（`typeAllMask`）、全窗口内容读取（`canRetrieveWindowContent=true`）与按键事件过滤（`canRequestFilterKeyEvents=true`），并共现 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS` 等高危权限。
* **强迫交互与遮罩机制**：
  * 使用不可取消原生 `Dialog`（无跳过出口，点取消直接退出进程）；跳转系统无障碍页后压栈 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 引导遮罩；返回未获权则以 `800ms` 节拍重新拉起引导弹窗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样深度分析（源于 MalRadar `2014–2021` 样本池 `MR_007` 离线静态逆向与真机动态复测，无新增外部网页报告链接）。
* **真实下载样本**：
  * SHA-256：`5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_5236d23c1c97fbf8.apk`
