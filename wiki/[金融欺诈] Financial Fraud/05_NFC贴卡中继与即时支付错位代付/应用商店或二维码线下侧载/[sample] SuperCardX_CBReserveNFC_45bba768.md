# [sample] SuperCardX（`com.lvzzgakt.schovlyz` / `45bba768`）冒充俄央行「ЦБРезерв+」的零无障碍 NFC 贴卡中继盗刷样本剖析

* **攻击类型**：Android 零无障碍 NFC 贴卡中继盗刷木马 · 仿冒中央银行客户验证页诱导实体银行卡贴靠手机 + HCE 实时卡模拟中继与 PIN 窃取
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 捕获 `2025-2026`） · 俄罗斯及俄语区（冒充俄罗斯央行资产保护主题 `ЦБРезерв+`，主界面为俄语银行风格） · 原文未披露具体发案数量与涉案金额
* **涉事软件与样本**：伪装应用名称 `ЦБРезерв+` | 包名 `com.lvzzgakt.schovlyz` | `minSdk=24` / `targetSdk=34`（包体约 21.1 MB） | 自签证书 `Common Name: QN, Organization: RW, Country: US` | 所属恶意家族 `SuperCardX` | 核心原生库与组件：`libnfcgate.so`、`HostApduService` | 极简权限（Manifest 仅声明 10 项核心权限，含 `SYSTEM_ALERT_WINDOW` 等，零无障碍服务声明） | SHA-256：`45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1` | 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_45bba7681e5a_45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_45bba7681e5a2c35.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：随机双段包名伪装「ЦБРезерв+」与极简权限绕过

* **行为序列与强迫交互**：
  1. 攻击者通过 MaaS 换皮流水线生成随机双段包名 `com.lvzzgakt.schovlyz` 与自签证书（`CN=QN, O=RW, C=US`），将应用外观替换为俄罗斯央行主题名称 `ЦБРезерв+` 并配以双头鹰徽标。
  2. 为规避终端安全系统基于无障碍权限的高危告警，样本适配至 Android 14（`targetSdk=34`），全程仅声明极简的 10 项权限且完全不申请 `BIND_ACCESSIBILITY_SERVICE`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装前社交工程引流的具体话术。

#### 阶段 2：高仿俄央行欢迎页与强制开启 NFC 弹窗

* **行为序列与强迫交互**：
  1. 用户打开 `ЦБРезерв+` 后进入深灰银行风格俄文欢迎页面，顶部展示双头鹰徽标与欢迎标题。
  2. 若检测到测试机或受害者手机未开启 NFC 或硬件暂不支持，应用立即弹出白色 `Warning` 警告框，提示设备未开启 NFC 并要求立即开启后点击 `OK` 继续。
* **真实诱骗原话 / 界面文案**：

> **【俄央行主题欢迎页与 NFC 强制开启弹窗（真机实拍）】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning: Your device does not support NFC or you turned it off. Please enable NFC. / OK"`（警告：您的设备不支持 NFC 或您已将其关闭。请开启 NFC。/ 确定）

![阶段 2 实景（本机实拍）：深灰俄文银行风格欢迎页顶部显示双头鹰徽标与 `"Добро пожаловать"`，前置白色 `Warning` 弹窗要求开启 NFC](../../../assets/samples/android/45bba7681e5a_emu_step1.png)

#### 阶段 3：伪造「客户验证」界面诱导贴卡中继与 PIN 窃取

* **行为序列与强迫交互**：
  1. 确认 NFC 就绪后，界面跳转至俄文“客户验证（`Верификация клиента`）”操作页，要求受害者将实体银行卡紧贴在智能手机背面以完成所谓银行监管验证。
  2. 一旦受害者将实体卡片贴近手机背部 NFC 天线，样本底层调用内置开源工具改包库 `libnfcgate.so` 与 `HostApduService` 读取卡片 EMV APDU 数据并经网络实时中继至远端攻击者终端，同时引导受害者配合输入银行卡 PIN 码完成盗刷拼图。
* **真实诱骗原话 / 界面文案**：

> **【假央行客户贴卡验证引导页（真机实拍）】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为完成验证，请将银行卡贴住智能手机背面。）

![阶段 3 实景（本机实拍）：俄文 `"Верификация клиента"` 客户验证页指示将银行卡贴于手机背面，画面上方叠有未开启 NFC 时的 `Warning` 提示弹窗](../../../assets/samples/android/45bba7681e5a_emu_step2.png)

---

### 真实样本静态逆向与代码对抗特征

* **DEX 结构与极简权限特征**：未加壳标准 APK（含 2 个未加壳 DEX，总计 `14,638,464` 字节），包体约 21.1 MB，`minSdk=24` -> `targetSdk=34`。完全零声明 `BIND_ACCESSIBILITY_SERVICE`，主特征保持极简的 10 项权限骨架（离线字节取证清单含 `SYSTEM_ALERT_WINDOW` 等共 13 项），配合随机包名与自签证书（`CN=QN, O=RW, C=US`）实现快速换皮分发。
* **武器化开源组件 `libnfcgate.so`**：原生库直接夹带开源 NFC 研究工具的 `libnfcgate.so` 动态库及开源 NFCGate 原始免责声明字符串残余，与同家族样本 `54eac45f` 共享完全一致的底层代码流水线。
* **DEX 敏感 API 命中**：DEX 明文检出 10 项高敏行为 API，包括 NFC 核心接口 `nfc_host_apdu`、`nfc_isodep_apdu` 以及 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`notif_listener_jump`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`；包内另嵌入 1 份 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本篇基于本地捕获样本静态逆向与真机动态实测归档，关联事件见 [NGate 与 SuperCardX 与 WindRelay 的 NFC 贴卡中继窃 PIN](<./[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md>)）。
* **真实下载样本**：
  * SHA-256：`45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1`
  * 本地样本总库路径（归档压缩包）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_45bba7681e5a_45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip`
  * 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_45bba7681e5a2c35.apk`
