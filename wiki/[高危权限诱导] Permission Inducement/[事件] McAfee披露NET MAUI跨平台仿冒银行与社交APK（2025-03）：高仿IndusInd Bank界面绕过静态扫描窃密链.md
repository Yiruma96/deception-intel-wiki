# McAfee披露NET MAUI跨平台仿冒银行与社交APK（2025-03）：高仿IndusInd Bank界面绕过静态扫描窃密链

- **追踪批次**：`Hop-189A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 全球
- **披露/更新时间**：2025-03-24
- **§0 准入自检**：具备完整App/界面诱骗环节（借助.NET MAUI框架高仿IndusInd Bank银行App、约会及社交App交互界面，通过虚假网站与聊天群组分发侧载APK并诱导提交敏感个人与金融信息），具备四阶段交互链与端侧防护落地。

## 1. 机制与诱骗面综述

McAfee于2025年3月披露一类采用微软跨平台开发框架`.NET MAUI`构建的新型Android仿冒木马家族。攻击者将恶意逻辑封装在`.NET`托管程序集（blob/DLL）而非传统Dalvik DEX字节码中，借此规避依赖常规DEX静态特征分析的移动安全扫描器。样本通过钓鱼网站、即时通讯工具及短信链接在Google Play之外侧载分发，高度复刻IndusInd Bank等银行App以及交友、社交应用的视觉与交互流程，诱导用户提交全名、账户凭据与个人隐私数据并直接回传攻击者服务器。

## 2. 端侧四阶段交互链

1. **非官方渠道分发与品牌伪装**：攻击者通过钓鱼网站、短信及聊天群组散发伪装成IndusInd Bank、交友或社交App的`.NET MAUI`恶意APK，避开Google Play上架审核。
2. **跨平台封装规避传统静态检测**：由于核心代码打包在`.NET MAUI`运行时组件内而非标准Java/Kotlin DEX，传统基于DEX API签名的静态检测引擎难以直接识别恶意逻辑。
3. **高保真业务界面诱导录入**：受害者打开App后呈现与官方银行/社交应用几乎一致的登录与信息核验表单，逐步诱导输入姓名、银行账号凭据及敏感个人信息，并索取短信等异常权限。
4. **凭证静默回传与账号接管**：用户点击提交后，全部敏感信息被实时回传至攻击者后台服务器，用于后续金融盗刷或身份盗用。

## 3. 核心要点提炼

- 利用`.NET MAUI`等非主流跨平台移动端开发框架隐藏恶意代码，代表了移动木马对抗传统DEX静态扫描的新趋势。
- 覆盖银行（如IndusInd Bank）、交友与社交媒体多类高频场景，显著扩大社工受众面。
- 结合“异常权限索取（如工具/社交App索要短信权限）”与端侧界面真伪核验是识别此类跨平台伪装体的关键。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：扩展静态扫描引擎对`.NET MAUI`/`assemblies.blob`内嵌托管DLL的解包审计能力，对侧载金融类跨平台框架APK提高风险权重。
- **HSDR（端侧行为检测）**：监控非官方签名`.NET MAUI`应用在表单提交后向非官方域名发送明文/加密凭证载荷及越权访问SMS数据的行为。
- **page-tagger（界面语义识别）**：基于端侧UI视觉与文本语义，直接识别“界面宣称IndusInd Bank等官方银行但包名/证书不匹配”的跨框架高仿页面，不受底层开发框架变化影响。
- **3B Agent（端侧智能决策）**：在用户于非官方签名App内输入敏感金融/身份字段前，结合来源渠道与权限异常度给出实时防诈拦截建议。

## 5. 一手验证来源

- [New Android Malware Sneaks Past Security by Pretending to Be Real Apps - McAfee](https://www.mcafee.com/blogs/mobile-security/new-android-malware-sneaks-past-security-by-pretending-to-be-real-apps/)
