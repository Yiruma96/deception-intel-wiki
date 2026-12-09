# [事件] Group-IB披露WindRelay与SpyNote双木马组合（2026-08）：定制受害者姓名远控与实时NFC贴卡盗刷链

* **攻击类型**：通话语音社工诱导（TOAD）、定制化远控木马侧载及实时 NFC 中继双轨盗刷欺诈（冒充银行客服持续通话引导安装受害者姓名定制版 RAT + 无录屏静默二次侧载 NFC 中继木马 + 远控申请网贷与贴卡输密 POS/ATM 实时盗刷并行收割）
* **活跃时间与地区**：2025 年 11 月至 2026 年 7 月间陆续发现关联样本上传至 VirusTotal，2026 年 8 月 12 日由 Group-IB 欺诈情报团队公开披露 · 主要针对**捷克（Czechia）、斯洛伐克（Slovakia）与斯洛文尼亚（Slovenia）**用户 · 定量指标：典型实战事件全程仅历时 **13 分钟**通话；研究人员共关联识别 **23 个** `WindRelay` 样本（披露 22 个 SHA-1）、**7 个**关联 `SpyNote RAT` 样本及 **4 个** NFC 中继 C2 IP
* **涉事软件与样本**：
  * **双恶意家族组合**：`SpyNote RAT`（搭载 APK Builder 针对单个受害者真实姓名定制应用标签与包名） + `WindRelay`（新型独立开发的安卓实时 NFC 中继恶意家族，多语言仿冒目标国本地机构并含个性化 UI 元素）
  * **高危权限**：
    * `SpyNote RAT`：`Accessibility Service`（无障碍服务，实现无屏幕共享的静默远控与包安装器静默侧载）
    * `WindRelay`：`NFC`（实时读取银行卡非接触式芯片交互）、`INTERNET` 与 `ACCESS_NETWORK_STATE`（实时流式转发报文）、`READ_CONTACTS`（采集通讯录拓展目标）、非常规 `DUMP` 权限（探测设备深层状态及安全检测工具）以及自定义 `<apk_name>.*` 权限（隔离内部组件对抗安全软件检测）
  * **WindRelay C2 IP**：`88[.]86[.]124[.]114`、`185[.]100[.]87[.]116`、`185[.]100[.]87[.]223`、`213[.]218[.]160[.]48`
  * **样本 SHA-1 哈希**：
    * `WindRelay`（22 个）：`852322e063872a025b711d5adf08531eac36a265`、`11f9fb29f2cc142e81c804f53599ae36282c95b3`、`50cf07b97ef999e9fc5c7efae19d0e5f39db39fa`、`850680506df7892d43b3382f0f89a06ef18837c7`、`1371b2b2da10ed178d26a7aad191634553f865ae`、`91e66d640b2a570bd83b408b51ebbf21e95e7469`、`39060c673aefa0902cb5fc787fa53364cad9ed6f`、`e2e836d16a1b50d4d091f7ae507b82c0a8e05376`、`56b819cb285dbdbc307268b4fadbddaa61319bb8`、`a1574476a616599a202cc731a6d5dbf9b3a635f0`、`48d011117eacf57128c7e473bb5d4d69e3d41ef6`、`ec730da64f9feae4259ebc88113c5cebdf2b1ad7`、`8e665c12b7d8e80c72d86ed4425663ecd74e453c`、`67e2a1e8ab963086bb768b28307cf58dadb0acc7`、`294ecf0550308dff9df0eea86ca127c064b3bfb8`、`65ca7e9363539282c2670dfab100b75c9bfb6253`、`dfd19ee8b550f21b99d63ce87d039d1e8e1e111b`、`217ab41d543278d0ecce797a71ef38a6bc1493fe`、`82a35dd0ec20791bc3161a87fdb6caa68fd3d4a6`、`6feeba25748996d3928f11ef774122e02b4b8850`、`1eac0c636edf181eec0315ffe3b5b1e310b1a352`、`ea2be784b2c08cd6f116e14079d6583ba606c556`
    * `SpyNote RAT`（7 个）：`e05575afe5a01d150daa8b4bb935213cc0e538f6`、`193078cda795dc2f12983e9b66821f7e67c6495d`、`38ca1bc31ccdc1c650720abd76bcc619532c0166`、`22fa5c967b0775c3f3398dcf5dbb46ff80e1708b`、`bce3d9b06a3fc2312fe5be213f3d98b9350c9b22`、`bc2bce53d71533c2eb1ccc30ef252ea2774d0100`、`a72089566a711ed0781d5a36e3c289de0de13e2d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通话社工诱骗侧载“受害者姓名”定制版 SpyNote RAT

* **行为序列与强迫交互**：
  1. 攻击者预先收集受害者姓名与手机号码等个人基础信息，冒充银行工作人员拨打电话并称受害者银行卡存在“异常问题”，随后全程保持 **13 分钟**实时语音通话控制。
  2. 在通话手把手指引下，受害者通过系统包安装器（Package Installer）手动侧载安装第一款应用——一款经 `SpyNote APK Builder` 动态编译、应用标签直接命名为**受害者本人真实姓名**的定制版 `SpyNote RAT`，并授予其无障碍服务权限；由于应用标签精准贴合个人身份而非陌生品牌，显著瓦解了用户的警惕心理。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子冒充银行员工致电受害者，谎称其银行卡存在“异常问题”（a problem with their bank card），引导受害者安装以本人姓名定制命名的专用应用（语音对话逐字台词原文未披露）。

#### 阶段 2：无录屏静默二次侧载 WindRelay NFC 中继木马

* **行为序列与强迫交互**：
  1. `SpyNote RAT` 取得远程控制权后，**全程未触发任何屏幕共享（screen sharing）功能或弹窗提示**，即利用无障碍操控能力直接驱动本机包安装器静默侧载并激活第二款专职 NFC 中继木马 `WindRelay`。
  2. 整个二次安装动作完全由攻击者远程完成，在初次通话进行数分钟后迅速落地，全程无须受害者点击授权或手动下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（由 RAT 远控静默执行二次侧载，无端内交互引导）。

#### 阶段 3：单次通话内双通道并行——远控网银申贷与诱骗贴卡输密

* **行为序列与强迫交互**：
  1. 仍处于同一通未挂断的语音通话中，攻击者利用 `SpyNote` 远程操控受害者手机上已登录的合法官方银行 App，直接以受害者名义发起并办理一笔线上数字贷款（分析研判系作为扩大单笔收益的即时加码步骤）。
  2. 与此同时，攻击者在电话中指挥受害者将实体银行卡贴近手机背面，并要求受害者亲自输入银行卡 PIN 码以配合“核验”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子在通话中指示受害者将银行卡贴近手机背面，并要求受害者自行输入卡片 PIN 码完成核验（具体对话逐字稿原文未披露）。

#### 阶段 4：毫秒级 NFC 实时中继至异地终端完成 POS 消费与 ATM 套现

* **行为序列与强迫交互**：
  1. 银行卡贴近手机背面瞬间，`WindRelay` 将受害者手机模拟为伪造的非接触式 POS 读卡器，与实体银行卡芯片完成交互，捕获包含当次交易一次性认证码在内的实时 NFC 数据流（非静态卡号）。
  2. 木马依托 `INTERNET` 权限将实时交互报文流式转发至远程 C2 及异地同伙手持的接收设备；同伙将该设备紧贴真实商户 POS 终端或 ATM 机，使真实终端与受害者卡片跨地域完成实时握手并配合受害者刚输入的 PIN 批准全部消费或取现。
  3. 通话结束不久，受害者账户随即出现多笔线下实体刷卡交易记录（事后经银行确认均关联 NFC 中继活动），实现单次通话内“线上网贷 + 线下套现”双轨并行收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 1–4 全局链路（报告原图）：Group-IB 还原的 WindRelay NFC 中继与 SpyNote RAT 协同欺诈完整交互流程](../../../../assets/report_screenshots/p1_perm/www-helpnetsecurity-com-364d84030c_01295518.png)

### 真实样本静态逆向与代码对抗特征

* **动态单人化出包与多国伪装能力**：`SpyNote APK Builder` 可按单个受害者动态指定应用名称、标签与包名；而对捷克、斯洛伐克、斯洛文尼亚多批 `WindRelay` 样本的关联分析亦检出目标国本土化文案及包含受害者姓名的个性化 UI 元素，证实团伙建有围绕 PII 侦察的动态打包流水线。
* **WindRelay 工程化权限配置与反检测隔离**：木马同时声明 `NFC`（实时读卡）、`INTERNET`/`ACCESS_NETWORK_STATE`（流式外传）、`READ_CONTACTS`（挖掘新目标）、罕见 `DUMP` 权限（排查设备状态与安全防护环境），以及自定义 `<apk_name>.*` 权限用于隔离内部组件，阻碍安全软件动态审查。
* **无录屏远控盲区与防御要点**：本案揭示即便未触发传统 `MediaProjection`/屏幕共享告警，远控木马仍可借无障碍通路静默完成二次侧载与网银申贷。端侧应将“活跃通话状态下短时连续从非官方商店侧载安装两个应用（尤其后续载荷持有 `NFC` + `INTERNET` + `DUMP` 组合权限）”及“以用户本人真实姓名命名的未知应用标签”列为高危欺诈阻断信号；银行风控在处置 NFC 中继盗刷时亦须同步核查同会话内的高风险贷款及新增收款人交易。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Gone with the WindRelay: A New Malware Combo Behind a Growing Fraud Scheme | Group-IB Blog](https://www.group-ib.com/blog/windrelay-nfc-spynote-rat-combo-fraud)
* [New Android malware relays bank cards to fraudsters while victims still hold them - Help Net Security](https://www.helpnetsecurity.com/2026/08/14/windrelay-android-nfc-relay-malware)
* [New Android malware lets criminals use your bank card in real time - Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/08/new-android-malware-lets-criminals-use-your-bank-card-in-real-time)
* [WindRelay Android Malware Exploits NFC for Payment Fraud - Aviatrix](https://aviatrix.ai/threat-research-center/windrelay-android-malware-nfc-relay-payment-fraud-2026)
