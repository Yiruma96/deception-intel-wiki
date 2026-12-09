# [sample] UnknownFamily_com.relay.emitter_a1d82d6d（NGate/NFC 中继盗刷套件发射端 Relay Emitter APK 实样）

* **攻击类型**：其他用户行为诱骗 · NFC 中继盗刷（HCE 主机卡模拟发射端）
* **活跃时间与地区**：2026-12-02 06:28:55 首次捕获（MalwareBazaar，原始提交文件名 `emitter-nl.apk`，标签含 `HCE, HostApduService, NFC-relay, NGate, NL, signed`） · 关联荷兰（`NL`）地区针对非接触式支付卡的中继盗刷活动；原档案未披露具体发案数、感染量与涉案金额
* **涉事软件与样本**：
  * **应用名称与包名**：`Relay Emitter` / `com.relay.emitter`（`versionName="3.2-trial"`，`versionCode=14`，`minSdk=26` / `targetSdk=34`，体积 `29,406` 字节）
  * **恶意家族**：`UnknownFamily`（与 `NGate` / `NFCGate` NFC 中继盗刷框架同源，与读取端 `com.relay.reader` 配套使用）
  * **签名证书**：Android 调试签名证书 `META-INF/ANDROIDD.RSA`（`CN=Android Debug`，有效期 `2016-10-23` 至 `2044-03-10`）
  * **中继服务器与网络配置**：硬编码云端中继 VPS 端点 `95.179.181.57:9447`（TLS 证书公钥指纹固定校验，支持局域网本地端口 `TCP 8747` / `UDP 8748` 发现与连接）
  * **声明权限（共 9 项）**：`android.permission.NFC`、`android.permission.BIND_NFC_SERVICE`、`android.permission.INTERNET`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.FOREGROUND_SERVICE_DATA_SYNC`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.POST_NOTIFICATIONS`、`android.permission.WAKE_LOCK`；无无障碍服务声明
  * **SHA-256**：`a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_a1d82d6d2c95_a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_a1d82d6d2c95286a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：攻击者端侧环境准备与中继模式配置

* **行为序列与强迫交互**：
  1. 本样本并非安装于受害者手机的诱骗端，而是由**线下取现或消费端同伙**手持运行的中继发射端（Emitter）工具，配合受害者手机端安装的读取端（如 `com.relay.reader`）构成跨设备 NFC 中继闭环。
  2. 攻击者打开 `com.relay.emitter.MainActivity` 后，可通过界面开关选择两种工作模式：`MODE_CLOUD`（通过中继服务端 `95.179.181.57:9447` 经 TLS 隧道转发）或 `MODE_LAN`（在本地局域网监听 `TCP 8747` 并通过 `UDP 8748` 响应发现广播），同时可点击「Battery exemption」跳转 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 申请电池优化豁免，保障前台服务 `RelayForegroundService` 在熄屏或切后台时不被系统回收。
* **真实诱骗原话 / 界面文案**：原文及实样未包含面向受害者的诱骗话术或界面文案（本端为攻击操作员持有的 HCE 模拟发射端控制台，非面向受害者渲染的社工界面）。

#### 阶段 2：配对远端读取端并建立加密 APDU 中继信道

* **行为序列与强迫交互**：
  1. 攻击者点击「Start server」启动 `RelayForegroundService` 后，发射端发送 `RELAY/1 emitter` 协议握手并校验服务端 TLS 证书 SHA-256 指纹（内置两枚固定证书指纹字符串），等待远端受害者手机上的读取端接入配对。
  2. 一旦读取端与发射端配对成功（状态切换至 `PAIRED`、`cloud paired — hold this phone to the terminal` 或 `reader linked — hold this phone to the terminal`），发射端保持 `WAKE_LOCK` 与 `WifiLock` 常驻，准备实时响应 POS 机或 ATM 终端发起的近场指令。
* **真实诱骗原话 / 界面文案**：原文及实样未包含面向受害者的诱骗话术或界面文案。

#### 阶段 3：靠贴 POS 机 / ATM 实施 HostApduService 模拟刷卡

* **行为序列与强迫交互**：
  1. 攻击者按照发射端界面提示将手机贴近目标 POS 终端或 ATM 非接感应区（`Tap & pay must be None`），由注册在系统 HCE 框架下的 `com.relay.emitter.ApduRelayService` 接管支付终端发来的选择指令与 APDU 请求。
  2. `ApduRelayService.processCommandApdu` 将终端发起的十六进制 APDU 指令封装为中继帧，经 `95.179.181.57:9447`（或局域网 TCP 通道）实时转发至正在贴卡的受害者手机读取端，再将读取端从受害者实体银行卡透传回来的 EMV 响应数据原封不动返回给 POS/ATM 终端，在受害者毫无察觉的情况下完成异地实时盗刷或取现。
* **真实诱骗原话 / 界面文案**：原文及实样未包含面向受害者的诱骗话术或界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **精简极轻量化与无凭证覆盖层设计**：
  * 全包仅含 10 个 ZIP 条目，单个 `classes.dex` 体积仅 `27,044` 字节，无原生 `.so` 库、无内置 WebView HTML 资产、无 `SYSTEM_ALERT_WINDOW` 悬浮窗或 `BIND_ACCESSIBILITY_SERVICE` 无障碍配置；界面文本全部为攻击操作员使用的控制与状态日志（如 `Start server`、`Stop server`、`Battery exemption`、`Tap & pay must be None. Service runs in foreground so the process survives backgrounding.`、`cloud relay via VPS (95.179.181.57:9447)`、`00A404000E325041592E5359532E4444463031` 测试 APDU 等）。
* **HCE 全银行卡 AID 劫持清单（`res/xml/apduservice.xml`）**：
  * `ApduRelayService` 在 `apduservice.xml` 中注册了覆盖 Visa、Mastercard、American Express、UnionPay、Discover、JCB、Interac、Mir、RuPay 等国际主流卡组织及 PPSE 的 15 组 `aid-filter`（`category="other"`），核心声明如下：
    * `325041592E5359532E4444463031`（PPSE `2PAY.SYS.DDF01`）
    * `A000000003`、`A000000004`、`A000000005`、`A000000018`、`A000000025`、`A000000029`、`A000000042`、`A000000065`、`A000000152`、`A000000277`、`A000000324`、`A000000333`、`A000000524`、`A000000658`
* **硬编码中继基础设施与双证书指纹钉扎**：
  * `com.relay.emitter.CloudConfig` 及协议模块在 `classes.dex` 中硬编码 VPS 中继端点 `95.179.181.57:9447` 与两枚 SHA-256 证书指纹（`57880B79D3F95FD9B062C745E631AA0659D3937C4A80709648FDE1AFA7318F2D` 与 `7aaa19d608458b88dba1ef46e521afb0381e8d74bf05979c35e6b3ad6c6d6ed0`），若服务端证书指纹不匹配则直接以 `certificate pin mismatch` 中止 TLS 握手，防止中间人截获或分析中继流量；另从与同批次读取端 `com.relay.reader` 共享同一调试签名证书（`ANDROIDD.RSA`）及完全一致的中继主机 IP `95.179.181.57` 可确证二者为成对协同工具。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档：a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956](https://bazaar.abuse.ch/sample/a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956/)
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956`）：[https://bazaar.abuse.ch/sample/a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956/](https://bazaar.abuse.ch/sample/a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956/)
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/UnknownFamily_a1d82d6d2c95_a1d82d6d2c95286a7f02e2f948ab86d641b623abdf056830ede4d406304a2956.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/UnknownFamily_a1d82d6d2c95286a.apk`
