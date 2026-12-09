# [事件] MITRE ATT&CK Android短信内容提供者窃密规范（T1636.004，2026-05更新）：覆盖AbstractEmu、Cerberus、Chameleon与Crocodilus批量窃取2FA短信链

* **攻击类型**：受保护用户数据窃取（MITRE ATT&CK Mobile `T1636.004`：`Protected User Data: SMS Messages`，所属战术 `Collection`，母技术 `T1636`，MTC 编号 `APP-13`）——在 Android 端滥用标准系统 `SMS Content Provider` 接口与短信权限（`READ_SMS`、`RECEIVE_SMS`），或在已越狱/Root 的 Android 与 iOS 设备上绕过用户知情与审批，批量采集历史短信（收件箱、已发送、草稿箱、发件箱、失败及排队队列）、MMS 彩信、iMessage 及实时双因素认证（2FA）短信验证码与运营商计费报文
* **活跃时间与地区**：MITRE ATT&CK `T1636.004` 条目创建于 2022 年 4 月 1 日，最后修订于 2026 年 5 月 12 日（版本 `1.1`） · 全球跨地区移动终端（参考文献覆盖美国、德国、俄罗斯、日本、韩国、印度、澳大利亚、波兰、中东、巴勒斯坦、南亚及维吾尔语区定向监控与金融诈骗行动） · 共收录 **76 个在野实施案例（Procedure Examples）**，包括 72 个恶意软件家族、3 次威胁行动战役（`C0016`、`C0033`、`C0054`）及 1 个威胁组织（`G0112`）
* **涉事软件与样本**：
  * **高危权限与系统组件**：Android `SMS Content Provider`（`Telephony.Sms` 数据库查询接口 `ContentResolver.query(Telephony.Sms)`）、`READ_SMS`、`RECEIVE_SMS`（`DocSwap` `S9005` 显式核查；`GodFather` `S1231` 申请 `Read_SMS`）；iOS 无第三方标准短信读取 API，但在越狱（jailbroken）或 Root 条件下可免授权直读
  * **银行木马、计费欺诈与移动 RAT/窃密家族（共 72 个 `S` 编号家族）**：
    * **银行与 2FA 拦截类**：`AbstractEmu`（`S1061`）、`Asacub`（`S0540`）、`Cerberus`（`S0480`）、`Chameleon`（`S1083`）、`Crocodilus`（`S9004`）、`Drinik`（`S1054`）、`Escobar`（`S1092`）、`EventBot`（`S0478`）、`Exobot`（`S0522`）、`Fakecalls`（`S1080`）、`FakeSpy`（`S0509`）、`FluBot`（`S1067`）、`Ginp`（`S0423`）、`GodFather`（`S1231`）、`GPlayed`（`S0536`）、`Gustuff`（`S0406`）、`MazarBOT`（`S0303`）、`Red Alert 2.0`（`S0539`）、`Riltok`（`S0403`）、`Rotexy`（`S0411`）、`RuMMS`（`S0313`）、`S.O.V.A.`（`S1062`）、`SharkBot`（`S1055`）、`TrickMo`（`S0427`）、`Xbot`（`S0298`）、`XLoader for Android`（`S0318`）
    * **运营商计费欺诈与电商类**：`Bread`（`S0432`）、`Triada`（`S0424`）、`TangleBot`（`S1069`）
    * **间谍监控、后门与远控类**：`Adups`（`S0309`）、`Android/Chuli.A`（`S0304`）、`Android/SpyAgent`（`S1214`）、`AndroRAT`（`S0292`）、`BOULDSPY`（`S1079`）、`BusyGasper`（`S0655`）、`CarbonSteal`（`S0529`）、`Corona Updates`（`S0425`）、`DCHSpy`（`S1243`）、`Dendroid`（`S0301`）、`Desert Scorpion`（`S0505`）、`DocSwap`（`S9005`）、`DoubleAgent`（`S0550`）、`DroidJack`（`S0320`）、`Exodus` / `Exodus Two`（`S0405`）、`FinFisher`（`S0182`）、`FlexiSpy`（`S0408`）、`FrozenCell`（`S0577`）、`Golden Cup`（`S0535`）、`GoldenEagle`（`S0551`）、`GolfSpy`（`S0421`）、`HenBox`（`S0544`）、`HilalRAT`（`S1128`）、`INSOMNIA`（`S0463`，iOS）、`KoSpy`（`S9048`）、`LightSpy`（`S1185`）、`Mandrake`（`S0485`）、`Pallas`（`S0399`）、`Pegasus for iOS`（`S0289`）、`Phenakite`（`S1126`）、`RatMilad`（`S1241`）、`RCSAndroid`（`S0295`）、`SilkBean`（`S0549`）、`SpyC23`（`S1195`）、`SpyDealer`（`S0324`）、`SpyNote RAT`（`S0305`）、`Stealth Mango`（`S0328`）、`Tangelo`（`S0329`）、`Tiktok Pro`（`S0558`）、`VajraSpy`（`S9006`）、`ViceLeaker`（`S0418`）、`ViperRAT`（`S0506`）、`WolfRAT`（`S0489`）
  * **威胁战役与组织**：`C0033`（`PROMETHIUM` 使用 `StrongPity` 收集短信）、`C0016`（`Operation Dust Storm` 使用 Android 后门持续转发所有短信与通话信息）、`C0054`（`Operation Triangulation` 收集并外泄短信）、`G0112`（`Windshift` 在 `Operation BULL` 与 `Operation ROCK` 恶意应用中植入短信外泄功能）
  * **原文关联诱饵形态（见参考文献披露主题）**：仿冒邮政服务应用（`FakeSpy`）、COVID-19 疫情诱饵与更新应用（`TangleBot`、`Corona Updates`）、仿冒 Netflix 应用（`SpyNote RAT`）、2FA 绕过应用（`TrickBot`/`TrickMo`）、假安全文档查看器（`DocSwap`）、DNS 欺骗分发（`XLoader`）、二维码投递（`Kimsuky` 相关分析）与部分混入 Google Play 商店传播（`Dendroid`、`Desert Scorpion`、`MoqHao`、`SharkBot`、`BRATA`/`Exodus`）
  * **具体包名、哈希与 C2 指标**：本条目为 MITRE ATT&CK 技术规范总表，原文未逐一列出各样本独立包名、C2 域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒应用投递与短信权限/特权环境前置获取

* **行为序列与强迫交互**：
  1. 攻击者通过第三方侧载渠道、恶意广告/短信钓鱼、DNS 欺骗或伪装混入官方应用商店，向目标用户投递外表看似正常的功能应用或诱饵程序（参考文献标题披露的典型伪装场景包括：全球邮政应用 `FakeSpy`、COVID-19 疫情通知与追踪 `Corona Updates`/`TangleBot`、仿冒流媒体 `SpyNote RAT`、安全文档查看器 `DocSwap`、面向印度纳税人攻击的 `Drinik` 以及面向德国银行客户的 2FA 绕过应用 `TrickMo`）。
  2. **Android 标准权限路径**：恶意软件在清单或运行期主动请求或校验敏感短信权限（如 `DocSwap` 核查 `READ_SMS` 与 `RECEIVE_SMS` 权限，`GodFather` 请求 `Read_SMS` 权限），诱导用户批准应用读取或接收短信。
  3. **越狱 / Root 免授权绕过路径**：MITRE 明确指出，iOS 本身不向第三方应用提供任何访问短信的标准 API；但若 Android 设备已被 Root 或 iOS 设备已被越狱（jailbroken），恶意软件（如结合提权的 `AbstractEmu`，以及针对 iOS 的 `Pegasus for iOS`、`INSOMNIA`、`LightSpy`、`Operation Triangulation`）无需用户知情或界面审批即可直接读取底层短信数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：调用系统 SMS Content Provider 遍历全量历史短信与多箱体记录

* **行为序列与强迫交互**：
  1. 获权或提权后，Android 端恶意应用通过操作系统提供的标准 API——即 `SMS Content Provider`（检测特征对应 `ContentResolver.query(Telephony.Sms)`）——对设备本地存储的短信数据库发起查询。
  2. 部分间谍软件不仅读取收件箱，还全面遍历所有状态的短信目录与关联通信记录：
     * `DCHSpy`（`S1243`）与 `RatMilad`（`S1241`）均系统性访问设备中的**收件箱（inbox）、已发送（sent）、草稿箱（draft）、发件箱（outbox）、发送失败（failed）及待发送队列（queued）**全量短信；
     * `Golden Cup`（`S0535`）收集已发与已收短信；`Fakecalls`（`S1080`）读取历史短信记录；`Xbot`（`S0298`）打包窃取全部短信与联系人信息；`KoSpy`（`S9048`）通过动态加载插件按需执行短信采集。
  3. 除纯文本 SMS 外，`Android/SpyAgent`（`S1214`）、`CarbonSteal`（`S0529`）、`DoubleAgent`（`S0550`）、`FlexiSpy`（`S0408`）及 `SpyDealer`（`S0324`）进一步同步收集 MMS 彩信；`RCSAndroid`（`S0295`）覆盖 SMS、MMS 与 Gmail 邮件；iOS 平台上的 `INSOMNIA`（`S0463`）同时读取传统短信与 `iMessage`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：实时截获新收报文并按关键词与正则精准筛选 2FA/扣费短信

* **行为序列与强迫交互**：
  1. 在采集静态存量短信的同时，大量家族注册实时监听或持续轮询新抵达的短信与网络消息：
     * `Asacub`（`S0540`）、`Pallas`（`S0399`）、`RuMMS`（`S0313`）、`TangleBot`（`S1069`）、`EventBot`（`S0478`）、`Exobot`（`S0522`）、`Riltok`（`S0403`）、`SharkBot`（`S1055`）、`TrickMo`（`S0427`）、`S.O.V.A.`（`S1062`）、`HenBox`（`S0544`）、`Dendroid`（`S0301`）及 `Pegasus for iOS`（`S0289`）均具备在短信收发瞬间实时拦截捕获的能力。
  2. **银行 2FA 验证码专项筛选**：`AbstractEmu`（`S1061`）、`Gustuff`（`S0406`）与 `MazarBOT`（`S0303`）专门拦截包含双因素认证（2FA）动态验证码的短信（如网银 App 下发的一次性口令）；`Rotexy`（`S0411`）在端侧利用**发件号码、关键词与正则表达式**对新收短信进行规则匹配，重点过滤针对**银行、支付系统及移动网络运营商**的敏感通知；`FlexiSpy`（`S0408`）与 `Xbot`（`S0298`）同样支持基于关键词的短信监控解析。
  3. **运营商计费与内购欺诈截获**：`Bread`（`S0432`）通过访问短信获取运营商扣费验证信息以完成**运营商账单计费欺诈（carrier billing fraud）**；`Triada`（`S0424`）变种专用于截获基于短信的应用内购买（SMS-based in-app purchases）交易数据；`FluBot`（`S1067`）同时拦截普通短信与电信运营商下发的 USSD 消息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持续外传 C2 服务器完成资金盗刷与长期情报监控

* **行为序列与强迫交互**：
  1. 恶意软件将筛选出的验证码或全量短信打包外传至攻击者控制的命令与控制（C2）基础设施：
     * `DocSwap`（`S9005`）结构化回传发件人/收件人、短信正文及精确时间戳；
     * `Rotexy`（`S0411`）除实时过滤外，还可将设备上的全部短信清单统一上传至 C2；
     * `Operation Dust Storm`（`C0016`）部署的 Android 后门持续将全部短信与通话信息转发回 C2 服务器；`RuMMS`（`S0313`）、`Stealth Mango`（`S0328`）、`Pallas`（`S0399`）、`Adups`（`S0309`）及 `VajraSpy`（`S9006`）均持续上传截获文本。
  2. 此外，包括 `Cerberus`、`Chameleon`、`Crocodilus`、`Drinik`、`Escobar`、`FakeSpy`、`Ginp`、`Mandrake`、`Red Alert 2.0`、`XLoader for Android`、`BOULDSPY`、`BusyGasper`、`Desert Scorpion`、`DroidJack`、`FinFisher`、`FrozenCell`、`GoldenEagle`、`GolfSpy`、`HilalRAT`、`Phenakite`、`SilkBean`、`SpyC23`、`SpyNote RAT`、`Tangelo`、`Tiktok Pro`、`ViceLeaker`、`ViperRAT`、`WolfRAT` 及 `Windshift`（`G0112`）在内的木马或将窃得的 OTP 用于即时绕过银行 2FA 登录转账，或用于对敏感目标开展长期情报监视。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **操作系统 API 与权限面差异（MITRE ATT&CK `T1636.004`）**：
  * **Android 平台**：依托标准 `SMS Content Provider` 接口读取短信数据库，常见权限请求与核查标识包括 `READ_SMS`（如 `GodFather` 请求 `Read_SMS`，`DocSwap` 检查 `READ_SMS`）与 `RECEIVE_SMS`（`DocSwap` 检查）；若设备已被 Root，攻击者可在用户无感状态下直接访问底层数据。
  * **iOS 平台**：不向第三方应用提供标准短信读取 API，但在设备已越狱（jailbroken）或存在提权/监控植入条件（如 `Pegasus for iOS`、`INSOMNIA`、`LightSpy`、`Operation Triangulation`）时可绕过权限边界窃取 SMS 与 iMessage。
* **MITRE 检测策略与分析原语（`DET0686`：Detection of SMS Messages）**：
  * **Android 端检测分析（`AN1795`）**：建议将管理状态、动态 API 调用与企业网络流数据关联监测，而非仅凭管理状态单独推断：
    * **API 调用追踪**：通过应用审查/插桩动态分析观测 `ContentResolver.query(Telephony.Sms)`（包含对收件箱的查询）；
    * **权限审查**：通过 Android Enterprise DPC 或应用审查（Application Vetting）核查 `DevicePolicyManager.getPermissionGrantState()` 及 `PackageManager` 清单/申请权限；
    * **网络流关联**：借助 `DevicePolicyManager.retrieveNetworkLogs()` 采集的 `DnsEvent` / `ConnectEvent` 或企业 VPN 流元数据，识别与设备基线或预期工作流不符的异常短信访问与外传链。
  * **iOS 端检测分析（`AN1796`）**：通过 Apple MDM 采集 `InstalledApplicationList` / `ManagedApplicationList` 及主机状态（`DeviceInformation` / `SecurityInfo` / `ProfileList` 限制与合规查询），并结合 Apple Network Extension（`NEFilterFlow` / 按应用 VPN / 安全 Web 网关流元数据）排查异常行为。
* **官方缓解措施（`M1011`：User Guidance）**：
  * MITRE 指出短信访问属于极少数应用才真正需要的权限（uncommonly needed permission），应指导用户在授予应用访问短信权限时保持高度审慎。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Protected User Data: SMS Messages, Sub-technique T1636.004 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1636/004)
