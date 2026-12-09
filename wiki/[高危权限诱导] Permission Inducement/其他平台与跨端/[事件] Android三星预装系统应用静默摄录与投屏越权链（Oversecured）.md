# [事件] Android三星预装系统应用静默摄录与投屏越权链（Oversecured）

* **攻击类型**：OEM 预装系统应用跨组件越权（遗留调试接口暴露、未校验调用方的导出服务/广播、路径穿越、不安全 WebView JS 桥接；导致零权限静默摄录、未授权全屏串流、全机 DNS 劫持、账户令牌窃取与任意代码执行）
* **活跃时间与地区**：2022 年–2025 年（2022 年初测两周发现 17 项漏洞；2022–2025 年完整审计周期累计发现并协调披露 **176 项漏洞**，其中 140 项含完整技术分析、36 项以 CVE 编号披露，100% 由三星修补，获逾 **\$200,000** 漏洞赏金；2025 年 12 月公开总结报告） · 全球覆盖约 **20%–25%** 智能手机市场份额（修补前单点影响超 1 亿至 5 亿台三星终端；同类模式在 2024 年小米设备审计中亦发现 20 余项漏洞）。
* **涉事软件与样本**：
  * **FactoryCamera**（`com.sec.factory.camera`）：未受保护的导出测试广播接收器 `com.sec.android.app.camera.AtBroadcastReceiver`（关联文件 `Utils.java`、`CreateSessionTestlet.java`）。
  * **SmartThings**（`com.samsung.android.oneconnect`）：内嵌 WebView 暴露 JS 桥接方法 `McsBridge.getAuthInfo()`。
  * **Samsung Android Framework**（`WifiServiceImpl`）：无权限校验导出接口 `semAddPublicDnsAddr()`。
  * **DualOutFocusViewer**（`com.samsung.android.app.dofviewer`）：解析特制 JPEG 触发无签名校验加载原生库（`System.load()`）。
  * **DeX for PC**（`com.sec.android.app.dexonpc`）：无权限保护的导出屏幕镜像发现服务（`startScan()` 与 `connect()`）。
  * **ThemeManager**（`com.samsung.android.themecenter`）：系统级权限路径穿越漏洞。
  * **公开追踪编号**：含 `SVE-2023-1112`、`SVE-2023-0760`、`SVE-2023-0928` 等。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：预装特权攻击面暴露与低权限宿主潜伏

* **行为序列与强迫交互**：
  1. 攻击者无需花费高昂成本购置系统零日漏洞，直接瞄准出厂预装的三星系统应用——此类应用运行在特权上下文（部分为 `UID 1000` 系统级权限），用户无法卸载（除非 Root）、恢复出厂设置后依然驻留，且天然受安全软件信任。
  2. 同机任意普通应用（无需声明高危权限）潜伏在设备上，枚举或定位预装组件中遗留的调试接口与未校验调用方的导出入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：AOSP 核心与 Play 商店常规防护层 vs 厂商定制预装特权攻击面对比示意图](../../assets/report_screenshots/p1_perm/oversecured-com-7fc2fc6076_d4fe8acf.png)

#### 阶段 2：零权限跨进程触发或单次点击深链诱导

* **行为序列与强迫交互**：
  1. **静默广播/服务直连**：恶意应用向 `FactoryCamera` 导出的 `AtBroadcastReceiver` 发送测试广播（`com.sec.samsungtest.ACTION_CAMERATEST`）触发调试指令；或直接调用 `DeX for PC` 无权限保护的投屏发现服务执行 `startScan()` 扫描同 Wi-Fi 下攻击者主机并调用 `connect()`；或无权限调用 `WifiServiceImpl` 的 `semAddPublicDnsAddr()`。
  2. **社会工程单次点击/文件投递**：通过短信或邮件向受害者发送特制深链（Deep Link），诱导单次点击触发 `SmartThings` 内嵌 WebView 加载攻击者控制页面；或向设备投递特制 JPEG 图片诱导用 `DualOutFocusViewer` 打开。
* **真实诱骗原话 / 界面文案**：原文未披露具体钓鱼短信或邮件正文文案。

![阶段 2 实景（报告原图）：FactoryCamera 导出广播接收器 AtBroadcastReceiver 与底层系统文件写入代码分析](../../assets/report_screenshots/p1_perm/oversecured-com-7fc2fc6076_c7754f33.png)

#### 阶段 3：绕过系统运行时弹窗与硬件隐私指示灯

* **行为序列与强迫交互**：
  1. 全程跳过 Android 原生的摄像头/麦克风运行时授权弹窗、`MediaProjection` 投屏确认框以及 VPN/网络配置告警，由具备系统特权的预装组件代为执行敏感操作。
  2. `FactoryCamera` 作为系统级调试应用启动音视频录制时，不会触发系统隐私指示灯，受害者界面无任何可见提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默摄录、全屏串流、流量劫持与系统接管

* **行为序列与强迫交互**：
  1. **静默音视频窃取**：`FactoryCamera` 中的 `CreateSessionTestlet` 调用 `MediaRecorder` 将录制的音视频文件写入外部公共存储目录，恶意应用可直接读取窃取。
  2. **未授权全屏串流**：`DeX for PC` 连接攻击者笔记本后，设备整个屏幕画面静默向外串流。
  3. **全机流量与账户劫持**：`semAddPublicDnsAddr()` 注入恶意 DNS 服务器，在无任何用户通知下劫持全机所有应用的 DNS 查询；`SmartThings` 加载的恶意页面通过 JS 接口 `McsBridge.getAuthInfo()` 直接读取用户三星账户令牌，实现远程账户接管。
  4. **零权限代码执行与系统覆写**：`DualOutFocusViewer` 从 SD 卡复制攻击者放置的原生库并无签名校验调用 `System.load()` 执行任意代码；`ThemeManager` 借助路径穿越以系统级权限覆写受保护系统目录中的任意文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：CreateSessionTestlet 将静默录制的媒体文件写入外部公共目录的关键代码截图](../../assets/report_screenshots/p1_perm/oversecured-com-7fc2fc6076_a656ea0b.png)

---

### 真实样本静态逆向与代码对抗特征

* **四大系统性架构缺陷模式**：
  1. **遗留调试接口上线**：`FactoryCamera` 等生产镜像预装调试应用未移除或未加权限限制（`AtBroadcastReceiver` 声明 `android:exported="true"` 且暴露 `ACTION_CAMERATEST`）。
  2. **不安全的跨进程通信（IPC）**：未校验调用方的导出服务/广播接收器及框架接口导致权限提升与访问控制绕过（如 Intent 重定向、可变 `PendingIntent` 劫持、隐式广播泄露及 `semAddPublicDnsAddr()` 暴露）。
  3. **系统级应用路径穿越与不安全动态加载**：`ThemeManager` 缺少路径规范化校验导致系统特权任意文件写入；`DualOutFocusViewer` 未校验证书签名即从外部存储加载原生库。
  4. **不安全的 WebView 配置**：`SmartThings` 将特权 JavaScript 接口（`McsBridge.getAuthInfo()`）暴露给由外部深链触发加载的不可信网页上下文。
* **防护修复边界**：上述全部 176 项漏洞均已通过三星 2022–2025 年常规安全补丁修复；端侧应严格校验厂商预装组件导出状态与调用方签名，并对非系统应用静默触发投屏、DNS 修改或外部公共目录音视频录制实施联动阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured — 176 Vulnerabilities in Samsung Preinstalled Apps](https://oversecured.com/blog/176-vulnerabilities-in-samsung-preinstalled-apps)
