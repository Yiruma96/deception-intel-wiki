# 趋势科技通告Google Play 14款DawDropper工具与VPN伪装App（2025-07）：投递Coper与Octo银行木马控屏链

- **追踪批次**：`Hop-190A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2025-07-23
- **§0 准入自检**：具备完整App/界面诱骗环节（14款伪装成通话录音、文档/二维码扫描、系统清理与Rooster VPN的Google Play上架App，借第三方云服务绕过商店审查并诱导安装二阶段Coper/Octo银行木马接管设备与控屏），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

趋势科技（Trend Micro）发布安全通告，披露14款潜伏于Google Play官方商店的DawDropper恶意投递器应用，涵盖通话录音（`Call Recorder APK`、`Call recorder pro+`）、VPN服务（`Rooster VPN`）、文档与二维码扫描（`Document Scanner – PDF Creator`、`Unicc QR Scanner`）及清理工具（`Super Cleaner`、`FixCleaner`、`Lucky Cleaner`等）。这些应用在商店审核阶段表现正常，通过第三方云服务绕过Google Play安全检测，随后向受感染设备静默投递Coper、Octo等高危Android银行木马，实现短信/通话/通讯录全面接管、后台脚本窃取金融App账密、篡改锁屏与浏览器设置以及远程录屏控屏盗刷。

## 2. 端侧四阶段交互链

1. **官方商店高频实用工具伪装上架**：攻击者将DawDropper嵌入清理、扫描、通话录音与VPN类实用App上架Google Play，利用官方商店背书获取用户信任。
2. **云端延迟下发绕过Play审核**：安装后利用第三方云托管服务动态拉取二阶段恶意APK（如Coper或Octo），避开上架静态与动态沙箱检测。
3. **假更新诱导侧载与高危权限接管**：工具App以“必需组件更新/安全优化”提示诱导用户允许安装未知应用并授予二阶段木马无障碍、短信与录屏控屏权限。
4. **金融凭证收割与设备远程接管**：二阶段Coper/Octo木马后台运行脚本窃取网银PIN与登录密码、全面接管短信与通话记录，并实施录屏控屏与篡改锁屏进行欺诈转账。

## 3. 核心要点提炼

- “合法工具/VPN外壳 + 第三方云端动态投递”模式持续击穿官方商店上架审查，证明仅靠商店来源背书不足以防御Dropper。
- 单批14款工具App同时服务于Coper与Octo两类成熟银行木马家族，呈现专业化Dropper-as-a-Service生态。
- 工具类应用申请安装未知应用（`REQUEST_INSTALL_PACKAGES`）与跨App权限是识别商店内潜伏投递器的关键风控信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：即便来源为Google Play，对清理、扫描、VPN类工具App在运行期触发`REQUEST_INSTALL_PACKAGES`安装未知二阶段APK的行为一律实施高危阻断。
- **HSDR（端侧行为检测）**：建立“商店安装工具App -> 从第三方云存储下载APK -> 拉起系统安装器 -> 新装应用请求无障碍/录屏/SMS权限”的跨应用关联检测链路。
- **page-tagger（界面语义识别）**：识别工具类App内弹出的虚假“系统更新/插件升级”强制弹窗，区分真实商店更新与诱导本地安装二阶段APK的社工页面。
- **3B Agent（端侧智能决策）**：在用户准备为扫描仪、清理器或免费VPN开启“允许安装未知应用”开关时，主动弹出投递器风险提示并拦截后续安装。

## 5. 一手验证来源

- [DawDropper targeting Android devices notice - Trend Micro Help Center](https://helpcenter.trendmicro.com/en-us/article/tmka-11104)
