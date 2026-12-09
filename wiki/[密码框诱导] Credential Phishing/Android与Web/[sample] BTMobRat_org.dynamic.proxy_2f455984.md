# [sample] BTMobRat 伪装 Cine TV 携带 DomainBlockerVpnService 实施网银覆盖层窃密（2f455984）

* **攻击类型**：Android 远控银行木马（BTMobRat 家族）—— 流媒体应用伪装 + 全量已装应用探测（`QUERY_ALL_PACKAGES`） + 无障碍/悬浮窗网银覆盖层窃密 + 域名阻断 VPN 服务
* **活跃时间与地区**：2026 年 12 月（MalwareBazaar 首次捕获时间 `2026-12-02 06:35:02`，样本标签包含 `BR`） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：伪装应用 `Cine TV`；原始样本名 `CineTv23_BTMOB_stage2_2f45598480bc.apk`（体积 `7,678,349` 字节）；包名 `org.dynamic.proxy`（`minSdk=26` / `targetSdk=35`）；恶意家族 `BTMobRat`；Manifest 实测声明 30 项权限（高危摘录 27 项，含 `QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）；内置 1 份 HTML/JS WebView 资产；核心组件 `org.dynamic.proxy.MonitorActivitypyhx`、`org.dynamic.proxy.DomainBlockerVpnService`、`org.dynamic.proxy.Msss`、`org.dynamic.proxy.UrlActivityamqu` 等；SHA-256 `2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_2f45598480bc_2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_2f45598480bc465f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流媒体应用伪装与设备应用清单探测

* **行为序列与强迫交互**：
  1. 样本以与同批样本相同的影视应用 `Cine TV` 作为外壳（文件名标注 `CineTv23_BTMOB_stage2`，`targetSdk=35` 适配新版 Android 权限模型），以已签名 APK 形式投递。
  2. 与同批变体 `87bb19f1` 相比，本样本额外声明 `QUERY_ALL_PACKAGES` 与 `CALL_PHONE` 权限，并集成 `org.dynamic.proxy.DomainBlockerVpnService`，用于枚举设备上已安装的银行及金融客户端列表，同时具备借本地 VPN 阻断特定安全或域名流量的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无障碍服务授权引导与窗口切换监听

* **行为序列与强迫交互**：
  1. 虽然常规静态清单扫描未见独立无障碍 XML 配置文件，但本地字节取证确认 Manifest 与 DEX 明文命中 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE`，并静态命中 `accessibility`、`security` 等诱骗关键词。
  2. 诱导开启无障碍服务后，利用 `MonitorActivitypyhx`、`Msss`、`DomainBlockerVpnService` 等组件实时监控目标金融应用启动与前台窗口切换状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态语义命中 `accessibility`、`security` 等关键词，具体引导页文案随动态/内置资产加载）。

![阶段 2 实景（本机实拍 · 同机制安卓无障碍授权序列参照）：展示同类安卓银行木马（Oscorp 实测 UTG）引导进入系统无障碍设置并弹出「Allow ... to have full control of your device?」全控授权确认框的交互流转](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标网银切前台瞬时的 WebView 账号密码覆盖层注入

* **行为序列与强迫交互**：
  1. 本样本未采用 Flutter 或 UniApp 框架，包内嵌入 1 份 HTML/JS WebView 资产，DEX 中静态命中 `password`、`密码`、`pin`、`overlay` 等诱骗语义关键词。
  2. 当无障碍监测到已枚举清单中的目标网银或支付应用切入前台时，配合 `SYSTEM_ALERT_WINDOW` 权限与 `UrlActivityamqu` / WebView 容器压栈渲染全屏仿冒登录页面，截取用户输入的账户名、登录口令或 PIN 码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态命中 `password`、`密码`、`pin`、`overlay` 等语义关键词，具体动态表单内容由内置及下发 HTML 控制）。

![阶段 3 实景（本机实拍 · 同机制 WebView 登录覆盖层参照）：展示同类安卓木马（Chameleon 实测 UTG）通过 WebView 渲染「Hey, Login Now」「Employee ID」「Forgot password?」等账号凭据输入界面的机制参照](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段卡密核验与远控数据回传

* **行为序列与强迫交互**：
  1. 在收集初始登录口令后，同序列银行覆盖层木马常串联二阶段银行卡详情采集页面窃取卡号与安全码，同时依托 `FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE` 与 `CAMERA` 维持后台持久化与远控指令执行。
  2. 静态逆向未直接发现明文 C2 外联 URL 或 TRC-20 地址，通信端点经加密处理或藏于原生动态库及后续下发载荷中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（本机实拍 · 同机制银行卡信息 WebView 覆盖层参照）：展示从安卓木马包内提取的「Enter card details」银行卡号采集 WebView 覆盖层（含卡组织标识、Card number 输入框与 Continue 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与版本适配**：
  * APK 体积 `7,678,349` 字节，已签名（`signed`），无商用加壳特征；内部含 1 个未加壳 DEX（`5,152` 字节 stub）；`minSdk=26` / `targetSdk=35`，相较同批 `87bb19f1` 显著抬高了系统版本适配基线；Flutter `libapp.so=False`，UniApp=`False`，内嵌 HTML/JS 资产 `1` 份。
* **高危权限与混淆组件拓扑**：
  * 声明权限 30 项（Manifest 与 DEX 明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
  * 核心组件除随机后缀混淆外，还保留了明确语义前缀与本地 VPN 阻断服务：
    * **Activities（前 12 个）**：`org.dynamic.proxy.MonitorActivitypyhx`、`org.dynamic.proxy.Inputquhzteedemivjq`、`org.dynamic.proxy.twsirjxb`、`org.dynamic.proxy.ListActivityfyes`、`org.dynamic.proxy.ToolbarActivitybltr`、`org.dynamic.proxy.TestActivityqucn`、`org.dynamic.proxy.quhzteedemivjq`、`org.dynamic.proxy.peqvoddtl`、`org.dynamic.proxy.jxaqbqiexjtyqd`、`org.dynamic.proxy.gtuqdetmzqhhfwpc`、`org.dynamic.proxy.unlalbluoessel`、`org.dynamic.proxy.BuilderActivityghpk`。
    * **Services（前 10 个）**：`org.dynamic.proxy.Msss`、`androidx.room.MultiInstanceInvalidationService`、`org.dynamic.proxy.oiatqauuhyhzyotx`、`org.dynamic.proxy.UrlActivityamqu`、`org.dynamic.proxy.dbdqqmizvxcl`、`org.dynamic.proxy.xdywbncggkolkr`、`androidx.work.impl.background.systemalarm.SystemAlarmService`、`org.dynamic.proxy.DomainBlockerVpnService`、`org.dynamic.proxy.gkawutexxogydraoha`、`org.dynamic.proxy.hdzaqysyvwnngdqvt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743）](https://bazaar.abuse.ch/sample/2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743/)
* **真实下载样本**：
  * SHA-256：`2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_2f45598480bc465f.apk`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_2f45598480bc_2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip`
  * 本地原始归档路径：
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f45598480bc465f\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.apk`
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2f45598480bc465f84f863a524369c81832d59785bbc38ca522314868d595743.zip`（解压密码 `infected`）
