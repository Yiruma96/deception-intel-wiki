# [sample] UnknownFamily_com.relay.reader_896ceae8（NGate/NFC 中继盗刷读取端 Relay Reader 伪装护盾界面索取银行卡 PIN 码并透传 EMV 贴卡数据 APK 实样）

* **攻击类型**：其他用户行为诱骗 · NFC 中继盗刷读取端（仿冒银行卡安全护盾引导输入银行卡 PIN 码 + 诱导贴卡实时透传 EMV APDU 交易流）
* **活跃时间与地区**：2026-12-02 06:29:03 首次捕获（MalwareBazaar，原始提交文件名 `reader-nl.apk`，标签含 `Banker, HCE, NFC-relay, NFCGate, NGate, NL, signed`） · 面向荷兰（`NL`）等地区移动银行用户；原档案未披露具体发案数、感染量与涉案金额
* **涉事软件与样本**：
  * **应用名称与包名**：`Relay Reader` / `com.relay.reader`（`versionName="4.0-trial"`，`versionCode=14`，`minSdk=26` / `targetSdk=34`，体积 `33,809` 字节，`usesCleartextTraffic="true"`）
  * **恶意家族**：`UnknownFamily`（归属 `NGate` / `NFCGate` NFC 中继盗刷套件读取端，与同日捕获的发射端 `com.relay.emitter` 成对配合）
  * **签名证书**：Android 调试签名证书 `META-INF/ANDROIDD.RSA`（`CN=Android Debug`，有效期 `2016-10-23` 至 `2044-03-10`，与 `com.relay.emitter` 完全同源）
  * **C2 与外联接口**：硬编码管理面板接口 `http://95.179.181.57:8080/api/pin` 与 `http://95.179.181.57:8080/api/scan`（明文 HTTP POST JSON）；另有同节点 `95.179.181.57` 的 TLS 中继隧道与证书固定校验
  * **声明权限（共 4 项）**：`android.permission.NFC`、`android.permission.INTERNET`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.WAKE_LOCK`；无无障碍服务及悬浮窗权限声明
  * **SHA-256**：`896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_896ceae83638_896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_896ceae836386104.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全护盾欢迎页与配对令牌接入

* **行为序列与强迫交互**：
  1. 受害者受社工诱导侧载安装名为 `Relay Reader` 的轻量 APK（图标使用安全盾牌矢量图 `ic_badge_shield.xml` 与 NFC 标识 `ic_nfc_dark.xml`），启动进入 `com.relay.reader.MainActivity` 欢迎界面（`screenWelcome`）。
  2. 页面以“保护您的支付卡安全”为由引导用户点击「Get started」按钮，同时允许输入或预设配对令牌（`Pairing token` / `tokenField`，缺省无令牌时内部会触发 `no pairing token` 提示并阻断或跳过扫描上报）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒银行卡安全护盾欢迎界面文案（`res/layout/activity_main.xml` 实测）】**
> * `"Your gateway to safety"`（英语：“您的安全之门”）
> * `"This will help you secure your payment card."`（英语：“这将帮助您保护支付卡安全。”）
> * `"Get started"`（英语，按钮：“开始”）
> * `"Pairing token"` / `"Language: English"`（英语：“配对令牌” / “语言：英语”）

#### 阶段 2：强迫交互页面直接索取实体银行卡 PIN 码

* **行为序列与强迫交互**：
  1. 点击开始后界面切换至 PIN 码采集页（`screenPin`），通过 `pinEntry` 输入框诱导受害者键入其银行卡 PIN 码以“授权本次安全验证会话”。
  2. 点击「Confirm」触发 `submitPin()`，将采集到的 PIN 码结合配对令牌打包为 JSON，经明文 HTTP POST 提交至面板接口 `http://95.179.181.57:8080/api/pin` 并提示 `PIN saved`。
* **真实诱骗原话 / 界面文案**：

> **【银行卡 PIN 码索取界面文案（`res/layout/activity_main.xml` 与 `classes.dex` 实测）】**
> * `"Enter card PIN"`（英语：“输入银行卡 PIN 码”）
> * `"Enter your card PIN to authorize this session."`（英语：“请输入您的银行卡 PIN 码以授权本次会话。”）
> * `"Enter PIN"` / `"Confirm"`（英语，输入框占位与确认按钮：“输入 PIN 码” / “确认”）

#### 阶段 3：NFC 扫描引导诱导将实体银行卡贴靠手机背面

* **行为序列与强迫交互**：
  1. 提交 PIN 码后，程序进入扫描引导页（`screenScan`）并调用 `NfcAdapter.enableReaderMode` 注册 `ReaderCallback`（状态提示 `reader mode armed` / `waiting for card…`）。
  2. 界面明确指示受害者将实体银行卡芯片平贴于手机背部 NFC 天线标记位置，利用 `StepBar`（包含 `Handshake`、`Keys`、`Sync`、`Verify`、`Finalize` 步骤指示）与环形动画 `RingView` 营造正规银行卡芯片核验假象。
* **真实诱骗原话 / 界面文案**：

> **【NFC 贴卡扫描引导界面文案（`res/layout/activity_main.xml` 实测）】**
> * `"Hold your card against the phone"`（英语：“将您的银行卡贴在手机上”）
> * `"The NFC antenna is behind the phone — hold the card exactly there."`（英语：“NFC 天线位于手机背面——请将卡片准确贴在该位置。”）
> * `"Place the chip of your card flat against the marked spot in the graphic below on your device. This process takes a few seconds."`（英语：“请将银行卡芯片平贴在设备上如下图标记的位置。该过程需要几秒钟。”）

#### 阶段 4：维持贴卡状态建立实时安全隧道并完成异地 EMV 中继盗刷

* **行为序列与强迫交互**：
  1. 当实体银行卡被 `IsoDep` 协议识别后，`onTagDiscovered` 先向 `http://95.179.181.57:8080/api/scan` 上报卡片基础信息（含持卡人、卡号掩码、有效期、卡组织及 PPSE/EMV 历史字节），同时界面切换至持续贴卡页（`screenHold`）。
  2. 读取端经 TLS 固定指纹隧道与中继服务器 `95.179.181.57` 及对端攻击者手机上的 `com.relay.emitter` 配对（状态切换 `establishing secure link…` -> `linked`），通过 `IsoDep.transceive` 实时交互并转发 APDU 指令；若受害者中途移开银行卡，则立刻弹出提示要求重新贴卡以维持实时交易会话。
* **真实诱骗原话 / 界面文案**：

> **【持续贴卡与伪造安全隧道维持界面文案（`res/layout/activity_main.xml` 与 `classes.dex` 实测）】**
> * `"Keep holding the card"`（英语：“请继续保持贴卡”）
> * `"Please keep the card pressed against the phone."`（英语：“请继续将卡片紧贴手机。”）
> * `"Secure tunnel is being established"` / `"Secure tunnel is being established… OK"`（英语：“正在建立安全隧道……” / “正在建立安全隧道……已完成”）
> * `"Connection stable"` / `"Connection stable — do not move the card."`（英语：“连接稳定” / “连接稳定——请勿移动卡片。”）
> * `"Card removed"` / `"Hold the card against the phone again."`（英语，移卡断连提示：“卡片已移开” / “请再次将卡片贴在手机上。”）

---

### 真实样本静态逆向与代码对抗特征

* **纯原生 UI 四阶段状态机与零传统高危权限**：
  * 样本仅申请 `NFC`、`INTERNET`、`ACCESS_NETWORK_STATE`、`WAKE_LOCK` 4 项常规权限，未注册无障碍服务、悬浮窗或设备管理器，全包仅 14 个 ZIP 条目（`classes.dex` 大小 `30,916` 字节），全部诱导交互均由 `MainActivity` 内的 `screenWelcome`、`screenPin`、`screenScan`、`screenHold` 四个原生视图容器及自绘控件 `RingView`、`StepBar` 完成，规避针对敏感权限与 WebView 钓鱼页的常规静态筛查。
* **EMV 解析与双信道 C2/中继架构**：
  * `classes.dex` 内嵌 EMV 标签解析逻辑（读取 `5A` PAN、`5F20` 持卡人姓名、`5F24` 失效日期、`5F28` 国家代码、`9F42` 币种，支持 `VISA`、`MASTERCARD`、`AMEX`、`DISCOVER`、`JCB`、`UNIONPAY`、`INTERAC`、`MIR`、`RUPAY`），采集结果与用户输入的 PIN 码经 `HttpURLConnection` 以明文 JSON POST 至 `http://95.179.181.57:8080/api/scan` 与 `/api/pin`（`usesCleartextTraffic="true"`）；实时中继隧道则与 `com.relay.emitter` 共享两枚硬编码 SHA-256 证书指纹钉扎（`57880B79D3F95FD9B062C745E631AA0659D3937C4A80709648FDE1AFA7318F2D` 与 `7aaa19d608458b88dba1ef46e521afb0381e8d74bf05979c35e6b3ad6c6d6ed0`）。
* **调试诊断活动与模拟发卡测试残留**：
  * 清单文件中保留了未导出的调试界面 `com.relay.reader.DiagnosticsActivity`（布局 `activity_diagnostics.xml` 含 `simulated card` 开关与 `live log` 滚动输出），`classes.dex` 内嵌 `6F1B8407A0000000031010A510500B5649534120435245444954870101`（模拟 `VISA CREDIT`）与 `DOE/JOHN` 测试持卡人 TLV 构造模板，表明样本为可复用的模块化试运行版本（`4.0-trial`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档：896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997](https://bazaar.abuse.ch/sample/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997/)
  * 样本内嵌面板端点（恶意外联服务器，仅供情报溯源）：[http://95.179.181.57:8080](http://95.179.181.57:8080)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997`）：[https://bazaar.abuse.ch/sample/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997/](https://bazaar.abuse.ch/sample/896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997/)
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_896ceae83638_896ceae8363861040adad49e17d3f20e5d4eadf1186cb052970afdabfbf6c997.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_896ceae836386104.apk`
