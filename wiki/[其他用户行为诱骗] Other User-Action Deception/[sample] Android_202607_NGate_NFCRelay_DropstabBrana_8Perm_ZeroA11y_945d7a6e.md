# [sample] Android_202607_NGate_NFCRelay_DropstabBrana_8Perm_ZeroA11y_945d7a6e（NGate NFC 贴卡中继木马 Dropstab brana：仅 8 权限零无障碍诱导贴卡窃取 PIN 与 EMV 芯片数据）

* **攻击类型**：Android NFC 贴卡中继型银行盗刷木马（NFC IsoDep APDU Relay）· 账户锁定恐吓、假银行卡片与 PIN 码采集及实体银行卡贴背中继盗刷
* **活跃时间与地区**：2026-07-16 首次捕获 · 面向中欧（斯洛伐克、波兰、捷克等）银行客户；源码与资源内亦残留俄语开发与多语模板痕迹；原始报告未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`Dropstab brana`（包名 `org.sol.tools.lite`，`targetSdk=34`，`minSdk=21`，体积 `7,014,172` 字节，单 `classes.dex` 未加壳，无本地 HTML 资产，携带原生库 `libconfig_decryptor.so`、`libc++_shared.so`、`libpl_droidsonroids_gif.so`）
  * **签名证书**：`META-INF/DEBUGKEY.RSA`，通用调试自签名证书（Subject：`Common Name: Debug, Organizational Unit: Debug, Organization: Debug, Locality: Debug, State/Province: Debug, Country: US`，有效期 2026–2053；SHA-256：`E657BA7AC2174595532A62B11ED482B64842B6FD10F4B4C2FC98467FFC39AFD7`）
  * **恶意家族**：`NGate-NFCRelay`（情报标签：`apk, NFC, NGate, signed`）
  * **特征 URL（已去活）**：`hxxp://www[.]slf4j[.]org/codes[.]html`（日志框架参考地址）；采用 WebSocket 实时中继架构（ARSC 含 `ip_address_example: "192.168.1.100:8080"`、`websocket_error_prefix`）
  * **高危权限与能力**：Manifest 仅声明 `8` 项权限——`android.permission.NFC`、`android.permission.INTERNET`、`android.permission.ACCESS_NETWORK_STATE`、`android.permission.READ_CONTACTS`、`org.sol.tools.lite.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` 及 3 项自定义权限（`DEWCDR`、`GQNQD`、`NBIAK`）；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`SYSTEM_ALERT_WINDOW=0`；保留 1 个桌面入口（`org.sol.tools.lite.MainActivity`）
  * **SHA-256**：`945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate-NFCRelay_945d7a6eb3ef_945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate-NFCRelay_945d7a6eb3ef9631.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：风控社工引流与极简 8 权限“安全验证门户”侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以银行风控通知、安全验证或“访问解除”为由，通过短信或社交软件诱导斯洛伐克、波兰等中欧地区受害者下载安装仿冒验证应用 `Dropstab brana`（`org.sol.tools.lite`）。
  2. 为彻底规避针对 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 和短信拦截权限的传统银行木马检测规则，该样本全包仅申请 `8` 项权限，只保留 `NFC`、`INTERNET`、`ACCESS_NETWORK_STATE` 与 `READ_CONTACTS` 等基础能力。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与伪装银行入口】**
> * `"Dropstab brana"`（斯洛伐克语/捷克语“brána”意为“门户/网关”）
> * 界面银行名称与图标描述：`"NFC"` / `"Logo banky"`（“银行标志”）

#### 阶段 2：“账户访问已锁定”恐吓与银行卡/PIN 凭据输入

* **行为序列与强迫交互**：
  1. 受害者打开应用后，首页展示“访问已锁定（`Prístup zablokovaný` / `Dostęp zablokowany`）”恐吓状态与“点击下方按钮继续”引导提示，要求执行“解除锁定/验证”。
  2. 随后引导受害者在原生表单界面中填写银行卡号（`Číslo karty` / `Numer karty`）、持卡人姓名（`CARD HOLDER`）、卡片有效期（`Dátum expirácie`）以及银行卡 PIN 码（`Zadajte PIN kód`），并点击“发送 PIN（`Odoslať PIN`）”或“修改 PIN 码（`Zmeniť PIN kód`）”确认操作。
* **真实诱骗原话 / 界面文案**：

> **【斯洛伐克语恐吓与卡片采集界面文案（提取自 `resources.arsc` `[default/sk]`）】**
> * 锁定告警标题：`"Prístup zablokovaný"`（“访问已锁定”）
> * 引导副标题与按钮：`"Pre pokračovanie stlačte tlačidlo nižšie"`（“请点击下方按钮继续”） · `"Pokračovať"`（“继续”） · `"Blokovať"`（“锁定/冻结”）
> * 卡片字段标签：`"Číslo karty"`（“卡号”） · `"CARD HOLDER"`（“持卡人”） · `"Dátum expirácie"`（“有效期”）
> * PIN 输入提示：`"Zadajte PIN kód"`（“请输入 PIN 码”） · `"Pre potvrdenie operácie"`（“用于确认操作”） · `"Odoslať PIN"`（“发送 PIN”） · `"Zmeniť PIN kód"`（“修改 PIN 码”）
>
> **【波兰语卡片与锁定文案】**
> * `"Dostęp zablokowany"`（“访问已锁定”） · `"Numer karty"`（“卡号”）

#### 阶段 3：诱导开启 NFC 并将实体银行卡贴近手机背面

* **行为序列与强迫交互**：
  1. 应用检查设备 NFC 开关状态；若未开启，则弹出“请在设置中开启 NFC”与“请确保您的设备已开启 NFC”引导提示。
  2. NFC 就绪后，界面提示受害者将实体非接触式银行卡贴近手机背部 NFC 感应区（`Priložte kartu k zadnému panelu telefónu`），并在读取过程中持续显示“请勿将卡片移离手机（`Neodstraňujte kartu od telefónu`）”与“请稍候，正在处理”。
* **真实诱骗原话 / 界面文案**：

> **【NFC 开启与实体卡贴背诱导文案（提取自 `resources.arsc` `[default/sk]`）】**
> * 开启 NFC 提示：`"Zapnite NFC v nastaveniach.."`（“请在设置中开启 NFC..”） · `"Uistite sa, že je NFC zapnuté na vašom zariadení"`（“请确保您的设备已开启 NFC”）
> * 贴卡指引：`"Priložte kartu k zadnému panelu telefónu"`（“请将卡片贴近手机背部面板”） · `"Priložte kartu k zadnej časti telefónu"`（“请将卡片贴近手机背面”）
> * 读卡滞留话术：`"Neodstraňujte kartu od telefónu"`（“请勿将卡片移离手机”） · `"Prosím počkajte, prebieha spracovanie"`（“请稍候，正在处理”） · `"Vaša karta je pripravená na použitie"`（“您的卡片已准备就绪”）

#### 阶段 4：`IsoDep APDU` 实时芯片流量中继与异地盗刷变现

* **行为序列与强迫交互**：
  1. 当受害者将实体银行卡贴近手机背面时，应用通过 `android.nfc.tech.IsoDep` 接口与 EMV 银行卡芯片建立连接，调用 `transceive()` 实时透传 APDU 交互指令。
  2. 采集到的芯片响应经由 `libconfig_decryptor.so` 解密的服务器配置与 WebSocket 通道实时中继至攻击者控制的远端终端手机（同一应用中亦内置客户端配对与“将设备贴近终端（`Priložte zariadenie k terminálu`）”模式），由异地团伙成员结合第 2 阶段窃取的 PIN 码直接在 ATM 机完成无卡取现或 POS 终端刷卡盗刷。
* **真实诱骗原话 / 界面文案**：

> **【中继端/受控端连接与终端贴近文案（提取自 `resources.arsc` `[default/sk]`）】**
> * `"Priložte zariadenie k terminálu"`（“将设备贴近终端”） · `"Pripojené k serveru"`（“已连接至服务器”） · `"Spárované (pripojené)"`（“已配对（已连接）”）

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍极简权限体系**：
  * `AndroidManifest.xml` 仅申请 `8` 项权限，包含 `android.permission.NFC`、`INTERNET`、`ACCESS_NETWORK_STATE`、`READ_CONTACTS` 及自定义权限，无 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 或短信读取权限，能够绕过传统围绕无障碍服务和短信拦截构建的静态规则与行为基线。
* **原生解密库与 `IsoDep APDU` 核心代码锚点**：
  * 原生动态库：内置 `arm64-v8a` 与 `armeabi-v7a` 双架构 `libconfig_decryptor.so`（配合 `libc++_shared.so`、`libpl_droidsonroids_gif.so` 动画诱导组件）用于解密运行期配置。
  * DEX NFC 中继特征：直接引用 `Landroid/nfc/tech/IsoDep;`、`Landroid/nfc/Tag;` 及 `transceive()` 方法，并包含俄语调试日志字面量：`"IsoDep connected"`、`"IsoDep is not supported."`、`"IsoDep не подключен"`、`"Ошибка при transceive APDU-команды"`（“transceive APDU 指令出错”）、`"Error closing IsoDep in onDestroy: "`。
  * 后台混淆服务组件：`org.sol.tools.lite.junk.IwulhwfService`、`org.sol.tools.lite.junk.GwfbftService`。
  * 调试自签名证书：`META-INF/DEBUGKEY.RSA`（`CN=Debug, OU=Debug, O=Debug, L=Debug, ST=Debug, C=US`，有效期 2026–2053）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地二进制样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`apk, NFC, NGate, signed`；原始文件名 `org.sol.tools.lite.apk`）
  * **SHA-256**：`945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate-NFCRelay_945d7a6eb3ef_945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate-NFCRelay_945d7a6eb3ef9631.apk`
  * **本地历史归档样本路径**：[945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/945d7a6eb3ef9631/945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk)
