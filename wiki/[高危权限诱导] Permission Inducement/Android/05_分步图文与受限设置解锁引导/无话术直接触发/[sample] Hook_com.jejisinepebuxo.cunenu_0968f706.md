# [sample] Hook（com.jejisinepebuxo.cunenu / 0968f706）12 品牌别名、MIUI 权限专页直连与 4 连 BACK 黑屏防撤权样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（12 品牌桌面伪装 + Android 13+ 受限设置直跳 + 小米 MIUI 权限编辑器直调 + 无关闭按钮全屏 WebView 教学 + `type=2032` 黑屏遮罩与 4 连 `BACK` 防撤权）
* **活跃时间与地区**：2024 年在野捕获（本机真机 UTG 复现与字节逆向日期 2026-12-06）· 面向全球品牌伪装并针对国产小米 MIUI 机型专门适配后台弹窗与权限编辑突破逻辑，具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：桌面显示名与服务名 `king` ＋ 12 个主流大厂 `activity-alias` 伪装入口（包名 `com.jejisinepebuxo.cunenu`，安装包 `1,144,840` 字节）；家族 `Hook`；无障碍服务类 `com.vatagaziravo.xafo.dizajitotadoha.bivuru`（配置文件 `res/xml/fametuxikina.xml`）；C2 服务器 `hxxp://103[.]67[.]163[.]33:3434`；共声明 35 项权限，高敏权限与组件命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`CALL_PHONE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`；SHA-256 `0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_0968f706d92da8fa.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：12 品牌别名隐蔽入场与定向直连 Android 13+ / MIUI 权限页

* **行为序列与强迫交互**：
  1. 样本安装后使用 `king` 作为服务名并部署 12 个主流大厂 `activity-alias` 伪装桌面图标；冷启动入口 `lupovatana#onCreate` 仅展示空白的单空格 `TextView`。
  2. 随后定时器 `j1.f#run` 延迟 `1100ms` 自动调用 `android.settings.APPLICATION_DETAILS_SETTINGS` 直达本应用系统详情页，用于引导 Android 13+ 用户点击右上角菜单「允许受限设置」以解除侧载包无障碍锁死。
  3. 针对小米国产 ROM，代码内 `r3.a0#G0` 进一步通过 `PendingIntent.send()` 精准调起 `com.miui.securitycenter/com.miui.permcenter.permissions.PermissionsEditorActivity`，绕过或诱导打开 MIUI 悬浮窗、后台弹出界面等严管权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内空白入口文字（详情页文本由系统渲染）。

#### 阶段 2：全屏无关闭按钮 WebView 教学页与常驻通知模板串联引导

* **行为序列与强迫交互**：
  1. 在引导阶段，`gejokelo#r` 通过 `WindowManager.addView(-1, -1)` 铺设 `type=2006` 全屏且无任何关闭或跳过按钮的 WebView 教学遮罩，动态将模板占位符 `%Enable_Accessibility_Service%` 替换为当前伪装服务名 `"king"` 指示开启路径。
  2. 同时在真机 UTG 实测中，应用顶部持续挂起常驻通知横幅指引用户前往无障碍设置，且因构造器模板拼接缺陷直接暴露出 `"String (king) / String (Enable king)"` 的原始占位符串。
* **真实诱骗原话 / 界面文案**：

> **【全屏 WebView 占位符模板与常驻通知横幅原文（代码逆向与真机 UTG 实采）】**
> * 全屏 WebView 模板占位符：`"%Enable_Accessibility_Service%"`（运行期替换为 `"king"`）
> * 顶部常驻通知横幅：`"String (king) / String (Enable king)"` 或 `"king / Enable king"`（king / 启用 king）

![阶段 2 实景（本机实拍）：系统 Android Accessibility 已下载应用列表页高清原帧，显示带有鱼钩图标的 king (Off) 条目](../../../../assets/samples/android/0968f706d92d_raw_frame.png)

#### 阶段 3：跳转系统无障碍详情页与全权控制确认弹窗交互

* **行为序列与强迫交互**：
  1. 受害者依通知或悬浮教学指引进入系统「无障碍」列表页并点击带有鱼钩图标的 `king` 服务条目，进入服务详情页（显示 `Use king`、`king shortcut` 开关）。
  2. 服务描述区展示引导语，催促用户即使看到已开启状态也需先关再开以确保生效；点击开关后，系统弹出无障碍完全控制警告框 `"Allow king to have full control of your device?"`（含读屏与模拟操作警告及 `Allow` / `Deny` 按钮）。
  3. 真机 UTG 实测中，若在系统警告框点击 `Deny` 拒权，应用在 `+2.0s` 与 `+10.5s` 观测期内停留在桌面并继续保留顶部 `"king / Enable king"` 常驻通知条，未在无障碍未开启前直接触发强制卡死遮罩。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页服务描述文案（真机 UTG 实采）】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭然后再打开。）
>
> **【系统无障碍全权控制警告框（真机 UTG 实采）】**
> * `"Allow king to have full control of your device?"`（允许 king 完全控制您的设备吗？）

![阶段 3 实景（本机实拍）：7 帧真机 UTG 全链路实采图谱，依次记录系统无障碍列表页 king (Off)、+0.8s/+2.0s 常驻通知 king / Enable king、king 服务详情页说明文案、Allow king to have full control of your device? 系统授权弹窗及点击 Deny 返回桌面后的状态](../../../../assets/samples/android/0968f706d92d_utg_storyboard.png)

#### 阶段 4：获权即铺 `type=2032` 黑屏遮罩与 4 连 `BACK` 防撤权闭环

* **行为序列与强迫交互**：
  1. 一旦受害者点击 `Allow` 开启无障碍，`bivuru#onServiceConnected` 第一时间调用 `bivuru#f("#000000", "#ffffff", "Please wait")` 在屏幕最前端覆盖一层 `type=2032` 全屏纯黑不透明遮罩（仅显示白色 `"Please wait"`），掩护木马在后台静默利用 `canRetrieveWindowContent=True`、`canPerformGestures=True` 结合 `MediaProjection`、设备管理器与 C2（`hxxp://103[.]67[.]163[.]33:3434`）下发的指令完成跨应用自动点击提权、银行凭据窃取与 VNC/屏幕劫持。
  2. 此后 `bivuru#onAccessibilityEvent` 持续监听用户前台窗口变化；只要检测到 `accessibilitysettingsactivity`、`installedappdetailstop`、`deviceadminadd` 或 MIUI 安全中心等可用于关闭权限或卸载的页面，即立即触发 `bivuru$b#s`（`blockBack`）在 30 秒滑动时间窗内连续发送 **4 次 `performGlobalAction(BACK)` + 1 次 `GLOBAL_ACTION_HOME`**，强行将受害者踢回桌面阻止撤权与卸载。
* **真实诱骗原话 / 界面文案**：

> **【`type=2032` 全屏黑屏遮罩掩护提示（`bivuru#f` 源码明文）】**
> * `"Please wait"`（请等待 — 显示于 `#000000` 纯黑全屏遮罩上的 `#ffffff` 白色文字）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文容器与高敏权限矩阵**：标准未加壳 APK，仅含 1 个未加密 DEX 文件（`1,523,560` 字节），无商用加壳特征；`AndroidManifest.xml` 明文声明 35 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW` 等。
* **无障碍配置与能力位**：服务类 `com.vatagaziravo.xafo.dizajitotadoha.bivuru` 绑定 `res/xml/fametuxikina.xml`，配置为 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，且采用全局通配窗口监听。
* **关键反制与强迫跳转代码锚点**：
  * `lupovatana#onCreate`：单空格 `TextView` 空白入口。
  * `j1.f#run`：延迟 `1100ms` 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`（解锁 Android 13+ 受限设置）。
  * `r3.a0#G0`：经 `PendingIntent.send()` 精准调起 `com.miui.securitycenter/com.miui.permcenter.permissions.PermissionsEditorActivity`。
  * `gejokelo#r`：`WindowManager.addView(-1, -1)` 创建 `type=2006` 无关闭按钮全屏 WebView。
  * `bivuru#onServiceConnected` / `bivuru#f("#000000", "#ffffff", "Please wait")`：铺设 `type=2032` 黑屏全屏遮罩。
  * `bivuru#onAccessibilityEvent` / `bivuru$b#s`（`blockBack`）：监控设置与设备管理器页面，连发 4 次 `GLOBAL_ACTION_BACK` + 1 次 `GLOBAL_ACTION_HOME`（30 秒滑动窗口循环阻断）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `Hook` APK（本地实测样本池 · SHA-256：`0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3`）：
    * 样本总库归档（APK）：[Hook_0968f706d92da8fa.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_0968f706d92da8fa.apk)
    * 原始样本文件：[Hook__0968f706d9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__0968f706d9.apk)
    * 真机 UTG 与静态审计目录：[Hook__0968f706d9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__0968f706d9)
