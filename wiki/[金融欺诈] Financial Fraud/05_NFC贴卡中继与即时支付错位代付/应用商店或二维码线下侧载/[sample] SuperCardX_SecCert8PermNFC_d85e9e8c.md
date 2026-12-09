# [sample] SuperCardX 伪装俄语安全证书零无障碍极简权限 NFC 盗刷样本（d85e9e8c）

* **攻击类型**：密码框诱导 / Android NFC 非接支付中继与银行卡 PIN 码窃取 · 冒充“安全证书”、零无障碍零通知监听与 `HostApduService` 实体卡中继
* **活跃时间与地区**：2025–2026 年 · 面向俄语区移动金融用户 · 原档案未披露单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `Сертификат Безопасности`（俄语“安全证书”）；包名 `com.zxtlfasu.wirdvgyk`（`minSdk=24`，`targetSdk=34`）；伪造自签名证书主体 `Common Name: VL, Organization: TF, Country: US`；恶意家族 `SuperCardX`（`SuperCard X+` 变体）；原生载荷 `libnfcgate.so`（含 NFCGate 学术免责声明原文）；Manifest 唯一特殊组件 `HostApduService`；DEX 敏感 API 命中 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`；Manifest 命中 `READ_SMS`；SHA-256 `d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_d85e9e8cd1a5_d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_d85e9e8cd1a516b5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充俄语“安全证书”并剥离高危监控权限投放

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为俄语“安全证书”工具 `Сертификат Безопасности`（包名 `com.zxtlfasu.wirdvgyk`），使用随机自签证书（`CN=VL, O=TF, C=US`）签名并适配 `targetSdk=34`。
  2. 为彻底规避传统银行木马检测规则，该样本在 Manifest 中剥离了无障碍服务与通知监听服务声明，仅保留 `HostApduService` 这一特殊组件及极简核心权限（8 项核心权限，Manifest 全量声明 10 项且命中 `READ_SMS`）。
* **真实诱骗原话 / 界面文案**：原文未披露前置分发渠道话术。

#### 阶段 2：启动欢迎页检测设备并弹窗催促开启 NFC

* **行为序列与强迫交互**：
  1. 受害者启动名为 `Сертификат Безопасности` 的应用后，界面展示带有双头鹰徽标与俄文欢迎标题的深蓝绿背景欢迎页。
  2. 恶意程序立即探测设备 NFC 可用性，若发现 NFC 未打开或受模拟环境限制，立即弹出阻塞式 `Warning` 对话框，提示用户必须先启用 NFC。
* **真实诱骗原话 / 界面文案**：

> **【应用欢迎页与 NFC 开启弹窗界面原文】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning"` / `"Your device does not support NFC or you turned it off. Please enable NFC."`（警告：您的设备不支持 NFC 或您已将其关闭。请启用 NFC。）

![阶段 2 实景（本样本实测）：安全证书伪装应用启动欢迎页显示双头鹰徽标与俄文欢迎语，前景弹出 Warning 窗口催促启用 NFC](../../../assets/samples/android/d85e9e8cd1a5_emu_step1.png)

#### 阶段 3：以安全验证名义诱导贴靠实体银行卡并套取 PIN 码

* **行为序列与强迫交互**：
  1. 进入绿色主题的“客户验证”界面后，页面以卡片与手机背面的示意图配合俄文指引，要求受害者将银行卡贴靠在手机背面以完成“验证”。
  2. 同时结合钓鱼输入界面或外联引导，诱导受害者输入银行卡 PIN 码（样本内置 1 份 HTML/JS 资产及 `keyguard_pin_check`、`webview_js_interface` 等敏感能力）。
* **真实诱骗原话 / 界面文案**：

> **【安全证书客户验证界面原文】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为进行验证，请将银行卡贴在智能手机背面。）

![阶段 3 实景（本样本实测）：绿色俄文“客户验证”页面引导将银行卡贴于手机背面，前景叠加启用 NFC 的 Warning 对话框](../../../assets/samples/android/d85e9e8cd1a5_emu_step2.png)

#### 阶段 4：凭借 `HostApduService` 与 `libnfcgate.so` 实时中继盗刷

* **行为序列与强迫交互**：
  1. 实体芯片卡贴靠手机背面 NFC 区域后，恶意软件通过 `nfc_isodep_apdu` 接口读取卡片响应报文。
  2. 利用 `HostApduService` 与开源改造模块 `libnfcgate.so` 将实体卡 APDU 通信实时中继至远端攻击者手中的终端设备，结合同步套取的 PIN 码完成实体银行卡异地非接消费或取现盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与开源武器化痕迹**：标准未加壳 APK，包含 2 个未加壳 DEX（总计 `14,638,872` 字节，无商用加壳特征），内嵌 HTML/JS 资产 1 份；二进制资源中直接保留 `libnfcgate.so` 及开源项目 NFCGate 学术免责声明原文。
* **零无障碍 / 零通知监听极简 Manifest 结构**：
  * 包名 / 应用名：`com.zxtlfasu.wirdvgyk` / `Сертификат Безопасности`（`minSdk=24` -> `targetSdk=34`）。
  * 核心权限收缩至 8 项（Manifest 全量声明 10 项，命中 `READ_SMS`），Manifest 唯一特殊组件为 `HostApduService`，未声明 `AccessibilityService` 或 `NotificationListenerService`。
* **DEX 敏感 API 与签名信息**：
  * DEX 命中 10 项关键 API：`a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`。
  * 签名证书主体：`Common Name: VL, Organization: TF, Country: US`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本归属 MalwareBazaar 在野捕获集合，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * SHA-256：`d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_d85e9e8cd1a5_d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_d85e9e8cd1a516b5.apk`
