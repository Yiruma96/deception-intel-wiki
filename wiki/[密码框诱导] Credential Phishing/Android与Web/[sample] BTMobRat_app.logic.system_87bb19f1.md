# [sample] BTMobRat 伪装流媒体应用 Cine TV（app.logic.system）借助悬浮窗与无障碍实施网银覆盖层窃密（87bb19f1）

* **攻击类型**：Android 远控银行木马（BTMobRat 家族）—— 二阶段流媒体应用伪装 + 无障碍前台监测 + 内置 WebView 银行登录覆盖层窃密
* **活跃时间与地区**：2026 年 12 月（MalwareBazaar 首次捕获时间 `2026-12-02 06:35:28`，样本标签包含 `BR`） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：伪装应用 `Cine TV`；原始样本名 `CineTv24_BTMOB_stage2_87bb19f159db.apk`（体积 `9,176,482` 字节）；包名 `app.logic.system`（`minSdk=14` / `targetSdk=34`）；恶意家族 `BTMobRat`；声明 21 项权限（高危含 `SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）；内置 9 份 HTML/JS WebView 资产；关键混淆组件 `app.logic.system.CollectorActivityehcb`、`app.logic.system.Msss` 等；SHA-256 `87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_87bb19f159db_87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_87bb19f159db393f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流媒体应用伪装与二阶段载荷投放

* **行为序列与强迫交互**：
  1. 样本以影音/流媒体应用 `Cine TV` 作为外壳（文件名标注 `CineTv24_BTMOB_stage2`），采用已签名 APK 形式面向移动设备投递。
  2. 安装后向系统申请 `CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `SYSTEM_ALERT_WINDOW` 等权限，以维持前台服务保活与跨应用悬浮窗叠加能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：无障碍服务授权引导与前台目标应用监测

* **行为序列与强迫交互**：
  1. 尽管在静态常规解析中未见独立无障碍 XML 配置文件，但本地字节取证证实其 Manifest 与 DEX 明文包含 `AccessibilityService` 与 `BIND_ACCESSIBILITY_SERVICE` 组件声明，并在包内静态命中 `accessibility`、`security`、`update` 等语义关键词。
  2. 引导用户进入系统无障碍设置开启完全设备控制权后，木马利用 `Msss`、`CollectorActivityehcb` 等混淆后台服务与活动组件持续监测屏幕窗口切换，捕获目标银行或支付应用切入前台的时机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态语义命中 `accessibility`、`update`、`security` 等关键词，具体引导页文案随动态/内置资产加载）。

![阶段 2 实景（本机实拍 · 同机制安卓无障碍授权序列参照）：展示同类安卓银行木马（Oscorp 实测 UTG）引导进入系统无障碍设置并弹出「Allow ... to have full control of your device?」全控授权确认框的交互流转](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标应用切前台瞬时的 WebView 账号密码覆盖层注入

* **行为序列与强迫交互**：
  1. 本样本未采用 Flutter 或 UniApp 框架，但本地字节审计确认其内嵌 **9 份 HTML/JS WebView 资产**，同时 DEX 中命中 `password`、`密码`、`pin`、`overlay` 等诱骗关键词。
  2. 当无障碍服务侦测到目标网银或金融应用进入前台时，木马借 `SYSTEM_ALERT_WINDOW` 或透明活动栈瞬间拉起全屏 WebView，渲染仿冒银行登录表单覆盖在真实应用界面之上，诱导受害者输入账号、登录口令或 PIN 码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态命中 `password`、`密码`、`pin`、`overlay` 等语义关键词，具体银行表单字段随内嵌及远端 HTML 注入包渲染）。

![阶段 3 实景（本机实拍 · 同机制 WebView 登录覆盖层参照）：展示同类安卓木马（Chameleon 实测 UTG）通过 WebView 渲染「Hey, Login Now」「Employee ID」「Forgot password?」等账号凭据输入界面的机制参照](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：二阶段银行卡密采集与远程控制收割

* **行为序列与强迫交互**：
  1. 主流安卓银行覆盖层木马在套取初始登录凭据后，常继续联动渲染银行卡信息核验页面（采集卡号、有效期与安全码），配合远端 RAT 控制信道与 `CAMERA`、`FOREGROUND_SERVICE` 权限实施实时操作与凭据外传。
  2. 静态提取阶段未直接发现明文外联 URL 或 TRC-20 地址，其 C2 通信端点预计经过加密存储或置于原生 SO 库及动态加载资产中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（本机实拍 · 同机制银行卡信息 WebView 覆盖层参照）：展示从安卓木马包内提取的「Enter card details」银行卡号采集 WebView 覆盖层（含卡组织标识、Card number 输入框与 Continue 按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层核验**：
  * APK 总体积 `9,176,482` 字节，已签名（`signed`），无商用加壳特征；内部含 1 个未加壳 DEX（`5,152` 字节 stub，核心逻辑与资产分布在附属组件/原生层或内嵌资产中）；`minSdk=14` / `targetSdk=34`；Flutter `libapp.so=False`，UniApp=`False`，内嵌 HTML/JS 资产 `9` 份。
* **高危权限与反分析组件命名**：
  * 声明权限 21 项（Manifest 与 DEX 字节明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CAMERA`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
  * 组件采用高随机度字符混淆命名，以逃避基于固定类名的静态特征匹配：
    * **Activities（前 12 个）**：`app.logic.system.luxurymdpnlfy`、`app.logic.system.glimmerpfwwkthegvdr`、`app.logic.system.boulderkfifntq`、`app.logic.system.kernelklrrzzqdnw`、`app.logic.system.treetopvprdvnojytxy`、`app.logic.system.apricotvvfkghvu`、`app.logic.system.qualityegcwvxwcaqqbqms`、`app.logic.system.magnoliacpwpdonzllasll`、`app.logic.system.CollectorActivityehcb`、`app.logic.system.seasidexjsrwhj`、`app.logic.system.tangentjtztwxkm`、`app.logic.system.rainbowdqaakkmntvjidbk`。
    * **Services（前 10 个）**：`app.logic.system.fountainpubcbtyeb`、`app.logic.system.mirageuugwqkvds`、`app.logic.system.festivalfsgfvqx`、`app.logic.system.glimmerdkdogdbpfle`、`app.logic.system.yogurtimyovvsfzbzksxg`、`app.logic.system.fountainnaiyhrzwnu`、`app.logic.system.Msss`、`app.logic.system.signalkayokor`、`androidx.work.impl.background.systemjob.SystemJobService`、`app.logic.system.jigsawvepjsiprko`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576）](https://bazaar.abuse.ch/sample/87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576/)
* **真实下载样本**：
  * SHA-256：`87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BTMobRat_87bb19f159db393f.apk`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BTMobRat_87bb19f159db_87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576.zip`
  * 本地原始归档路径：
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\87bb19f159db393f\87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576.apk`
    * `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\87bb19f159db393fdce1eb425de6968fa4415d82a487e79d1efaa81b91ba5576.zip`（解压密码 `infected`）
