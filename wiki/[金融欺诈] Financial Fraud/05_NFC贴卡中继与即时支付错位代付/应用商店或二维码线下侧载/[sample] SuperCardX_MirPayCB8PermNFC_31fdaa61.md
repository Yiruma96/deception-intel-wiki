# [sample] SuperCardX 伪装俄本土支付应用 MirPayCB 贴卡中继与 PIN 码窃取样本（31fdaa61）

* **攻击类型**：密码框诱导 / Android NFC 非接支付中继与银行卡 PIN 码窃取 · 冒充本土支付品牌、极简权限规避与 `HostApduService` 实时 APDU 中继
* **活跃时间与地区**：2025–2026 年 · 面向俄罗斯移动支付生态（俄语界面） · 原档案未披露单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `MirPayCB`；包名 `com.svzqkoiy.gygflxqn`（`minSdk=24`，`targetSdk=34`）；伪造自签名证书主体 `Common Name: YD, Organization: AU, Country: US`；恶意家族 `SuperCardX`（`SuperCard X+` 变体）；原生载荷 `libnfcgate.so`；核心组件 `HostApduService`；DEX 敏感 API 命中 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`；Manifest 命中 `READ_SMS`；SHA-256 `31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_31fdaa61cadd_31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_31fdaa61cadd545c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装俄罗斯本土支付品牌与极简权限侧载投放

* **行为序列与强迫交互**：
  1. 攻击者将 `SuperCardX` 读卡端木马伪装为俄罗斯本土非接支付品牌 `MirPayCB`（包名 `com.svzqkoiy.gygflxqn`），并使用随机字段自签名证书（`CN=YD, O=AU, C=US`）签名分发。
  2. 为降低静态权限审计与终端安全软件的拦截概率，该变体适配 `targetSdk=34`，将 Manifest 权限收缩至极简 8 项核心权限（全量声明 10 项，包含 `READ_SMS`），不申请无障碍服务权限，依托支付品牌身份使后续“开启 NFC 并贴卡”指令具备日常合理性。
* **真实诱骗原话 / 界面文案**：原文未披露前置分发渠道话术。

#### 阶段 2：启动欢迎页检测并强制要求开启 NFC

* **行为序列与强迫交互**：
  1. 受害者启动 `MirPayCB` 后，应用渲染带有双头鹰徽标与俄文欢迎语的深蓝绿背景欢迎页。
  2. 应用立即检测设备 NFC 硬件与开关状态；若检测到设备不支持 NFC 或未开启 NFC，即刻在前景弹出阻塞式 `Warning` 警告对话框，要求用户启用 NFC 后再继续操作。
* **真实诱骗原话 / 界面文案**：

> **【应用欢迎页与 NFC 强制启用弹窗界面原文】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning"` / `"Your device does not support NFC or you turned it off. Please enable NFC."`（警告：您的设备不支持 NFC 或您已将其关闭。请启用 NFC。）

![阶段 2 实景（本样本实测）：MirPayCB 启动欢迎页显示双头鹰徽标与俄文欢迎语，前景弹出 Warning 对话框强制要求开启 NFC](../../../assets/samples/android/31fdaa61cadd_emu_step1.png)

#### 阶段 3：以客户验证名义诱导贴靠实体银行卡并输入 PIN 码

* **行为序列与强迫交互**：
  1. 进入绿色主题的客户验证主界面后，页面展示银行卡与手机背面接触示意图，引导受害者将实体银行卡紧贴手机背部 NFC 感应区。
  2. 同时利用“激活闪付/客户验证”等社工理由诱导受害者输入银行卡 PIN 码（样本包内包含 1 份内嵌 HTML/JS 资产及 `webview_js_interface`、`keyguard_pin_check` 等关键接口），若设备 NFC 仍处于关闭状态则持续弹出开启提示。
* **真实诱骗原话 / 界面文案**：

> **【客户验证贴卡引导界面原文】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为进行验证，请将银行卡贴在智能手机背面。）
>
> **【原文转述话术】**
> * 冒充俄罗斯本土支付品牌 `MirPayCB`，以激活闪付或客户验证为由要求用户将银行卡贴至手机背面并输入 PIN 码。

![阶段 3 实景（本样本实测）：绿色俄文“客户验证”界面提示将银行卡贴靠手机背面，前景叠加未开启 NFC 的警告弹窗](../../../assets/samples/android/31fdaa61cadd_emu_step2.png)

#### 阶段 4：利用 `libnfcgate.so` 与 `HostApduService` 实时转发 APDU 盗刷

* **行为序列与强迫交互**：
  1. 受害者将银行卡贴近手机背部后，恶意应用通过 NFC IsoDep 接口读取实体芯片银行卡的 APDU 交互数据。
  2. 借助内置开源中继组件 `libnfcgate.so` 与 `HostApduService`（`nfc_host_apdu`、`nfc_isodep_apdu`），样本将卡片 APDU 报文实时转发至攻击者远端控制的刷卡设备，配合骗取的 PIN 码完成异地非接 POS 刷卡或 ATM 取现盗刷。

* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与资产结构**：标准未加壳 APK，包含 2 个未加壳 DEX 文件（总计 `14,638,872` 字节，无商用加壳特征），包内嵌入 HTML/JS 资产 1 份，并捆绑开源 NFC 中继原生库 `libnfcgate.so`。
* **极简权限与无障碍规避配置**：
  * 包名 / 应用名：`com.svzqkoiy.gygflxqn` / `MirPayCB`（`minSdk=24` -> `targetSdk=34`）。
  * 核心权限收缩为 8 项（Manifest 全量声明 10 项，命中 `READ_SMS`），不注册无障碍服务以绕过传统基于无障碍权限的静态规则阈值。
* **DEX 高敏 API 与自签名证书特征**：
  * DEX 命中接口：`a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`type_accessibility_overlay`、`vpn_service_prepare`、`webview_js_interface`。
  * 签名证书主体：`Common Name: YD, Organization: AU, Country: US`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本归属 MalwareBazaar 在野捕获集合，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * SHA-256：`31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_31fdaa61cadd_31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_31fdaa61cadd545c.apk`
