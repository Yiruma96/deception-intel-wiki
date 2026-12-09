# [sample] SuperCard X 伪装意语银行卡核验应用 Verifica Carta（2c6b914f）及加固变体（9b4d0782）

* **攻击类型**：密码框诱导 / Android NFC 贴卡中继与银行卡 PIN 码窃取 · 假银行客服语音社工、意语 `Verifica Carta` 侧载、`IsoDep` / `HostApduService` 实时 APDU 中继与 `360Jiagu` 加固对抗
* **活跃时间与地区**：2025-03-24（初代读卡端首次捕获）至 2025-08（`SuperCard X+ 12.2.2` 加固变体） · 重点针对意大利地区银行用户（面向黑产买家的说明含简体中文与英文，`© 2024 dxPay Inc.`） · 原档案未披露具体受害人数或单案涉案金额
* **涉事软件与样本**：
  * 初代读卡端样本：应用名 `Verifica Carta`（`Verifica Carta-CR`）；包名 `io.dxpay.remotenfc.supercard11`（`minSdk=26`，`targetSdk=34`，无壳单 DEX `5,789,052` 字节，Manifest 声明 19 项权限）；核心 HCE 服务 `io.dxpay.remotenfc.supercard.nfc.hce.ApduService`；SHA-256 `2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0`
  * 加固变体样本：应用名 `SuperCard X+`（`12.2.2`）；包名 `com.rheyhrbhxjjdjeubdec.udbxhcard`（`minSdk=26`，`targetSdk=34`，检出 `360Jiagu` 加固壳）；核心 HCE 服务 `io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`（保留 `io.dxpay.remotenfc` 基类，新增 `res/xml/hce.xml` 支付 AID 声明）；SHA-256 `9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430`
  * 分发与运维渠道：WhatsApp 发送恶意 APK；Telegram 官方频道联系黑产买家；App 内置 USDT 充值功能
  * DEX 命中特征：`nfc_host_apdu`、`nfc_isodep_apdu`、`a11y_find_by_text`、`device_admin_reset_pwd`、`AccessibilityNodeInfo`、`AccessibilityService`、`REQUEST_INSTALL_PACKAGES`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_2c6b914f9e27_2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_2c6b914f9e274821.apk`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/SuperCard_X_9b4d0782f275_9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SuperCard_X_9b4d0782f27576f1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒银行反诈客服电话社工引导调额与 WhatsApp 侧载

* **行为序列与强迫交互**：
  1. 受害者接到假冒银行反诈/风控客服的电话或短信，对方声称检测到异常刷卡交易，要求受害者先取消消费限额（打开手机银行调高非接支付限额）并对实体银行卡做安全核验。
  2. 随后，攻击者通过 WhatsApp 向受害者发送名为 `Verifica Carta`（意语“验证银行卡”）的 `SuperCard X` 读卡端 APK，诱导其侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒银行风控客服以出现“异常刷卡/需取消消费限额并做卡片核验”为由，诱导受害者在手机银行调高非接限额，并通过 WhatsApp 安装名为 `Verifica Carta`（验证银行卡）的核验应用。

#### 阶段 2：启动伪装登录/更新界面并规避传统无障碍感知

* **行为序列与强迫交互**：
  1. 受害者启动 `Verifica Carta` 后，应用展示深色登录界面，顶部带有 `SICUREZZA NFC` 盾牌与银行卡标识，要求输入邮箱与密码并勾选服务条款后点击 `LogIn`；包内同时预置假更新提示与 NFC 故障兼容说明文档。
  2. 在运行交互上，该样本不依赖申请无障碍权限或叠加复杂的银行 App 登录覆盖层，而是仅申请 `NFC` 等常规权限并呈现极简“卡片核验”交互流程，以降低受害者与传统杀毒软件的警觉。
* **真实诱骗原话 / 界面文案**：

> **【登录界面与包内 `strings.xml` / `assets` 实提文案】**
> * 界面标题与表单：`"Verifica Carta"`（验证银行卡） / `"Email Address"` / `"input email address"` / `"Password"` / `"input password"` / `"LogIn"` / `"Terms and Conditions"`
> * 假更新提示（`apk_update_title` / `apk_update_description`）：`"Verifica Carta%1$s Updating…"`（正在更新…） / `"Downloading new version %1$s"`（正在下载新版本 %1$s）
> * 风控拒登提示（`bad_device`）：`"Your device is not in compliance with our policy. Please change a device."`（您的设备不符合我们的策略，请更换设备。）
> * 内置 NFC 排查说明（`assets/html/desfire-info.en.html`）：`"DESFire cards - Known Bugs — Android has a bug which interferes with DESFire cards, a popular card for payment systems. We have built a workaround..."`（DESFire 卡已知问题——Android 存在影响常用支付卡 DESFire 卡的缺陷，我们已内置变通方案……）

![阶段 2 实景（本样本实测）：Verifica Carta 登录界面带有 SICUREZZA NFC 盾牌与 Visa/Mastercard 标识，要求输入邮箱密码并登录](../../../assets/samples/android/2c6b914f9e27_emu_step1.png)

#### 阶段 3：诱导将实体 EMV 银行卡贴靠手机背面并套取 PIN 码

* **行为序列与强迫交互**：
  1. 受害者进入极简“贴卡核验”步骤后，按界面指引及电话话术将实体 EMV 芯片银行卡紧贴手机背面的 NFC 感应区。
  2. 攻击者同步通过电话话术或假输入提示诱使受害者提供或输入银行卡 PIN 码，样本内置 `Apple Pay` 兼容模式及多类银行卡/ATM 卡类型支持提示（`applepay_on`、`atm_card`）。
* **真实诱骗原话 / 界面文案**：

> **【包内实提模式与卡种提示文案】**
> * `"Apple Pay Mode: Enabled"`（苹果 Pay 兼容模式：开启）
> * `"American Express (China debit and credit cards)"` / `"ATM card"`

#### 阶段 4：经 mTLS 通道毫秒级中继 APDU 至远端 POS 端完成盗刷

* **行为序列与强迫交互**：
  1. 读卡端应用通过 Android `IsoDep` 接口读取受害者实体卡芯片的 EMV APDU 报文，并经 mTLS 加密通道以毫秒级延迟转发至团伙远端持有的 POS 刷卡端手机。
  2. 远端刷卡端注册免锁屏非接支付仿真服务（`HostApduService` 配置 `android:requireDeviceUnlock="false"` 及 EMV 支付 AID `2PAY.SYS.DDF01`、`1PAY.SYS.DDF01`），将中继来的卡片数据直接贴近线下 POS 机或 ATM 机，结合骗取的 PIN 码完成大额非接消费或取现盗刷。
* **真实诱骗原话 / 界面文案**：

> **【面向黑产运营商的内置中英双语 MaaS 说明原文（`about_text`）】**
> * 简体中文（`zh-rCN`）：「本软件是一个银行卡支付中继工具，分为 CARD（读卡端）和 POS（刷卡端）版 (此版为读卡端)。前者用来读取银行卡，后者用来在POS机上刷卡。我们通过Telegram和用户紧密联系，任何非来自我们 Telegram 官方频道的 Apk 下载均视为假冒，可能窃取您的私人信息或加密货币。另外，我们的APP内置USDT充值功能，请不要信任任何第三方充值渠道。注意: 请勿执行高风险交易，您需自行承担资金损失或其它法律风险。© 2024 dxPay Inc.」
> * 英文（`en`）：`"This software is a bank card payment relay tool, divided into Card Reader and POS Tapper versions (this one is Card Reader). The former is used to read the remote bank card, and the latter is used to pay the card on POS... © 2024 dxPay Inc."`

---

### 真实样本静态逆向与代码对抗特征

* **双代实测演化与加固对抗**：
  * 初代读卡端（`2c6b914f9e27`）：包名 `io.dxpay.remotenfc.supercard11`，`minSdk=26` / `targetSdk=34`，含 1 个未加壳 DEX（`5,789,052` 字节），Manifest 声明 19 项权限，内嵌 HTML/JS 资产 1 份。
  * 2025-08 加固变体（`9b4d0782f275`，应用名 `SuperCard X+ 12.2.2`）：包名随机化为 `com.rheyhrbhxjjdjeubdec.udbxhcard`，并套用 `360Jiagu` 商业加固壳，但仍保留 `io.dxpay.remotenfc` 基类命名（`io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`）并在清单与 XML 中明文暴露 HCE 支付 AID 配置。
* **HCE 免锁屏支付 AID 配置（提取自 `9b4d0782` `res/xml/hce.xml`）**：
  ```xml
  <host-apdu-service
      android:requireDeviceUnlock="false"
      android:apduServiceBanner="@7F080115">
    <aid-group android:category="payment">
      <aid-filter android:name="325041592E5359532E4444463031"/> <!-- 2PAY.SYS.DDF01 (EMV Contactless PPSE) -->
      <aid-filter android:name="315041592E5359532E44444630"/>   <!-- 1PAY.SYS.DDF01 -->
    </aid-group>
  </host-apdu-service>
  ```
* **DEX 高敏组件与 API 命中**：`nfc_host_apdu`、`nfc_isodep_apdu`、`a11y_find_by_text`、`device_admin_reset_pwd`、`AccessibilityNodeInfo`、`AccessibilityService`、`REQUEST_INSTALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本来源标注为 MalwareBazaar / Cleafy，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * 初代读卡端 SHA-256：`2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0`
  * 加固变体 SHA-256：`9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_2c6b914f9e27_2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_2c6b914f9e274821.apk`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/SuperCard_X_9b4d0782f275_9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SuperCard_X_9b4d0782f27576f1.apk`
