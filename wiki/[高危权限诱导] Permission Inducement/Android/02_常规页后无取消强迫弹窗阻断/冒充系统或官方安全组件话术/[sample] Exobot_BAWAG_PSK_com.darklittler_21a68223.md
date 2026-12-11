# [sample] Exobot (com.darklittler / 21a68223) 仿奥地利 BAWAG PSK 银行安全组件诱导电池白名单与无障碍拒权循环剖析

* **攻击类型**：高危权限诱导 · 仿冒银行安全组件、前置电池优化白名单诱导、无取消单按钮无障碍强迫授权与拒权循环重弹
* **活跃时间与地区**：2022 年（离线实样 `MB_019`，真机 UTG 实测复现） · 奥地利（针对奥地利大型零售银行 BAWAG P.S.K. 用户） · 样本大小 `1,500,481` 字节；真机 UTG 复现记录 `4` 节点 / `7` 边（完整流转采样 `9` 帧，0 截断），拒权探针结果为反复重弹诱导弹窗（`RELAUNCHED_LURE_DIALOG`）
* **涉事软件与样本**：伪装桌面应用名 `BAWAG PSK Security` ｜ 恶意家族 `Exobot`（`ExobotCompact` 变体） ｜ 包名 `com.darklittler` ｜ 壳层加载入口 `com.darklittler.hEPsIw`（`attachBaseContext` / `SVTouwvB`）与原生库 `libCNlIKsbF.so` ｜ 无障碍服务组件 `com.darklittler.p051j`（配置 `res/xml/ewyopqvfvlcbjlo.xml`，`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围全局通配未限定 `packageNames`） ｜ 应用内诱导页 `p089t` ｜ 共现高危权限与组件：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` ｜ SHA-256 `21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Exobot_21a682236b420a5c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全组件冷启动与前置电池优化白名单诱导

* **行为序列与强迫交互**：
  1. 样本在桌面以 `BAWAG PSK Security` 图标与名称冒充奥地利大型零售银行 BAWAG P.S.K. 官方安全令牌应用，诱使目标银行用户安装并启动。
  2. 冷启动后由原生壳 `libCNlIKsbF.so` 在 `attachBaseContext` 阶段释放隐藏引导逻辑，不展示任何实质银行安全功能，第一步（`Step 1: RequestIgnoreBattery`）即直接拉起 Android 系统电池优化白名单弹窗（`Let app always run in background? / Allowing BAWAG PSK Security to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications.`，提供 `Deny` 与 `Allow` 按钮）。
  3. 借助「银行安全组件需始终后台运行以提供防护」的合理化伪装，诱导用户点击 `Allow` 授予后台常驻豁免，为后续持续驻留与拦截提供保活前提。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装身份名称】**
> * `"BAWAG PSK Security"`（奥地利 BAWAG P.S.K. 银行安全组件仿冒名称）

![阶段 1 实景（本机实拍）：系统电池优化白名单请求弹窗要求允许 BAWAG PSK Security 始终后台运行](../../../../assets/samples/android/21a682236b42_raw_frame.png)

#### 阶段 2：单按钮无取消强迫弹窗与无障碍设置跳转

* **行为序列与强迫交互**：
  1. 完成前置后台保活请求后，进入第二步（`Step 2: p089t`），在桌面壁纸背景上直接弹出仅含单一正向按钮、完全剥离取消或跳过出口的应用内诱导弹窗。
  2. 弹窗以模糊的「需要权限才能继续」话术施压，仅提供一个 `Continue` 按钮。
  3. 用户点击 `Continue` 后，应用随即触发跳转进入系统无障碍设置列表页（`Accessibility`），在 `DOWNLOADED APPS` 栏目下显示 `BAWAG PSK Security (Off)`；跳后 `+0.8s` 与 `+2.0s` 探针确认页面停留于系统无障碍列表且无异源悬浮遮罩。
* **真实诱骗原话 / 界面文案**：

> **【应用内单按钮强迫弹窗（`p089t`）】**
> * `"Permission required"`（需要权限）
> * `"Enable permission for BAWAG PSK Security to continue"`（请为 BAWAG PSK Security 启用权限以继续）
> * 按钮：`"Continue"`（继续）

#### 阶段 3：系统无障碍服务详情页极简强迫描述与通知横幅催权

* **行为序列与强迫交互**：
  1. 用户点击 `DOWNLOADED APPS` 中的 `BAWAG PSK Security` 进入无障碍服务详情页，页面展示 `Use BAWAG PSK Security` 开关与 `BAWAG PSK Security shortcut` 选项。
  2. 详情页底部的服务说明区仅提供一句毫无技术解释、纯粹施压的 4 词强制口令，隐瞒其全局读屏、短信读写及设备管理等真实能力。
  3. 与此同时，系统状态栏同步挂出名为 `BAWAG PSK Security` 的常驻通知横幅，在用户浏览系统设置期间持续强化「启用服务」指令。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务说明（`res/xml/ewyopqvfvlcbjlo.xml`）】**
> * `"Service must be enabled."`（必须启用服务。）
>
> **【状态栏同步催权通知横幅】**
> * `"Enable service"`（启用服务）
> * `"BAWAG PSK Security"`（BAWAG PSK 安全组件）

#### 阶段 4：拒权回退死循环重弹与高危窃密收割能力

* **行为序列与强迫交互**：
  1. 在真机拒权测试中，当用户在系统无障碍授权提示阶段拒绝授权并尝试退出时，应用未作任何功能降级，而是直接在系统 `BAWAG PSK Security` 无障碍详情页之上强行重新弹出同一应用内单按钮诱导弹窗。
  2. 在拒权返回后 `+2.0s` 与 `+10.5s` 的连续观测中，`"Permission required / Enable permission for BAWAG PSK Security to continue / Continue"` 弹窗持续覆盖屏幕并反复拉起（`RELAUNCHED_LURE_DIALOG`），剥夺用户正常退出通道直至其妥协授权。
  3. 一旦用户开启无障碍服务 `com.darklittler.p051j`（具备全局通配窗口内容读取能力 `canRetrieveWindowContent=True`），木马即可结合声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`MediaProjection` 与 `BIND_DEVICE_ADMIN` 权限，实施网银凭据与短信验证码拦截、屏幕监控及防卸载驻留。
* **真实诱骗原话 / 界面文案**：

> **【拒权后循环重弹应用内弹窗（`+2.0s / +10.5s` 实测）】**
> * `"Permission required"`（需要权限）
> * `"Enable permission for BAWAG PSK Security to continue"`（请为 BAWAG PSK Security 启用权限以继续）
> * 按钮：`"Continue"`（继续）

![阶段 4 实景（本机实拍）：完整 9 帧真机交互流转图，记录电池白名单请求、p089t 单按钮强迫弹窗、系统无障碍列表、Enable service 通知横幅及拒权后 +2.0s 与 +10.5s 反复重弹过程](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **壳层隐藏与动态加载**：入口类 `com.darklittler.hEPsIw` 通过 `attachBaseContext` 与 `SVTouwvB` 配合原生动态库 `libCNlIKsbF.so` 隐藏核心引导代码，以逃避纯静态字符分析。
* **无障碍配置与能力声明**：`AndroidManifest.xml` 声明全局通配无障碍服务 `com.darklittler.p051j`，配置文件位于 `res/xml/ewyopqvfvlcbjlo.xml`；能力位为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未限定 `packageNames` 目标包名，可监听全部前台应用窗口事件。
* **高危权限与组件组合**：`AndroidManifest.xml` 共声明 35 项权限，明文包含 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW` 及 `WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] ExobotCompact银行木马伪装系统更新与清理工具诱导激活设备管理器及通知拦截劫持欧洲网银案.md`。
* **真实下载样本**：
  * SHA-256：`21a682236b420a5c2a172add811c5fc9630e7e00b39b99482b79179bf121b7fb`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Exobot_21a682236b420a5c.apk`
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__21a682236b.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__21a682236b`）
