# [事件] Group-IB CyberDakait 七大Android银行木马集群短信与呼叫转移劫持链

* **攻击类型**：跨渠道社会工程学诱导侧载（电话语音钓鱼 Vishing + 短信/WhatsApp 钓鱼 Smishing）结合假冒 Google Play 更新双阶段释放、分步金融凭据叠加套取、短信/呼叫转移劫持及隐蔽加密货币挖矿
* **活跃时间与地区**：受害者公开披露至少自 2025 年 1 月起在印度活跃，Group-IB 监测到自 2025 年 7 月起持续系统性攻击至 2026 年（2026 年 10 月 28 日披露） · 印度及南亚地区（仿冒 11 家印度银行业机构及 2 项政府计划，常在受害者新获批信用卡后 24 小时内精准发起攻击） · 跨通道累计确认至少 17,960 台受害设备（Telegram 安装上报通道识别 2,364 台独立设备/2,805 次安装事件，暴露的 Firebase 存储通道另识别 15,596 台受控设备）；累计截获 7,611,443 条短信；多起公开报道案件累计直接经济损失超 30,500 美元
* **涉事软件与样本**：威胁集群 `CyberDakait` 下辖 7 个独立开发的 Android 恶意软件家族（`cyb3rx` / `cyberx`、`appkjl`、`godz`、`d-passive`、`d-shine`、`GhostBat` / `GhostGrab`、`tenxen`）及挖矿释放组件 `d-miner`（内含 `XMRig` 门罗币挖矿载荷）；高危权限涉及读取/接收/发送短信（SMS）、拨打电话与 USSD/呼叫转移控制、忽略电池优化、通知监听及无障碍服务（Accessibility Service）；核心钓鱼域名（含 `cancelcardprotection[.]online`、`cancelcpservice[.]in`、`deactivatecpplan[.]in`、`manageprotectionplan[.]in`、`servicecpp[.]in`、`imobile[.]services`、`hamzaansari1612-ux[.]github[.]io`、`rohansingh253641-spec[.]github[.]io`、`suraj527526-cmyk[.]github[.]io` 等 71 个披露域名）；GitHub 恶意分发账号与仓库（含 `muhaamad852-netizen`、`gopalmalo36374-beep`、`rahul3555899-prog`、`asdg18982-netizen`、`ranidevisingh901-debug/gsafsdfsdf`、`arushkumar8012-hub`、`dapu72979-png/bdtch`、`ks3232896-web/endyyee`、`uchianawitachizon-prog`、`cybercodex34-glitch`、`nobitaxnobi00-dotcom`、`ankit2560777-gif`、`sanishaw308-sudo`、`DeactiveCpp4u`、`malikchikku11-web`、`t2118417-max`）；C2 基础设施（`64.89.163[.]3`、`ws://64.89[.]163.3:8082`、`64.89.163[.]4`、`78.159.156[.]74`、`144.31.244[.]184`、`46.151.182[.]28`、`aptabase[.]fud2026.xyz:8443`、`accessor[.]fud2026.com`、`fud2026[.]com`、`pool.fud2026[.]com:9000`、`pool-proxy.fud2026[.]com:9000`、`install-update[.]xyz`、`app2-update2[.]site`、`update-app[.]online`）；33 个披露样本 SHA-256 哈希详列于下文逆向特征节

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充银行客服恐吓与 WhatsApp 钓鱼引流

* **行为序列与强迫交互**：
  1. 攻击者通过协同电话语音钓鱼（Vishing）与短信钓鱼（Smishing）精准锁定刚收到新信用卡通常不足 24 小时的用户，冒充 11 家印度银行或 2 项政府项目的官方客服人员致电受害者。
  2. 来电者虚构受害者名下已自动开通 `"Credit Card Protection Plan"`（CPP，信用卡保护计划），声称若不立即办理取消，账户将被自动扣取约 5 至 150 美元不等的费用。
  3. 当受害者询问如何关闭该服务时，诈骗分子通过 WhatsApp 发送高仿银行品牌的钓鱼网页链接，催促其立即打开链接填写信息以完成取消流程。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼话术核心业务名】**
> * `"Credit Card Protection Plan"`（直译：信用卡保护计划）
>
> **【原文转述话术】**
> * 诈骗分子冒充银行代表致电受害者，声称其账户已自动激活信用卡保护计划（CPP），除非立即“停用（deactivated）”否则将产生约 5 至 150 美元扣费；若受害者询问取消步骤，则通过 WhatsApp 发送钓鱼链接，声称必须打开该链接并提交资料以取消保护计划。

#### 阶段 2：钓鱼页任意按钮触发 GitHub 托管恶意 APK 静默下载

* **行为序列与强迫交互**：
  1. 受害者点开 WhatsApp 传来的仿冒银行（如 ICICI、IDFC、PNB 等主题）或政务服务钓鱼页面。
  2. 无论受害者点击页面上显示的 `"Login Now"`、`"Apply Now"` 还是 `"Activate Protection"` 等任意行动号召按钮，钓鱼 HTML 页面均在无明确下载确认提示的情况下，直接从托管在合法 GitHub 仓库中的链接静默触发恶意 Dropper APK 下载，借 GitHub 高信誉域名规避浏览器与网络网关拦截。
* **真实诱骗原话 / 界面文案**：

> **【仿冒银行钓鱼页诱导按钮文案】**
> * `"Login Now"`（直译：立即登录）
> * `"Apply Now"`（直译：立即申请）
> * `"Activate Protection"`（直译：激活保护）

#### 阶段 3：假冒 Play 商店更新界面双阶段装包与持久化拆盾

* **行为序列与强迫交互**：
  1. 受害者完成初始 Dropper APK 侧载安装并打开应用后，界面立即伪造出类似 Google Play 商店的应用自身更新页面，使受害者误以为正在执行常规版本升级。
  2. 在假更新界面掩护下，Dropper 在后台静默下载并安装完全独立的第二阶段恶意应用（主控木马 RAT 及加密挖矿模块）。
  3. 随后应用向用户弹出请求关闭电池优化（Disable Battery Optimization）的系统引导，以“保证应用正常运转”为借口诱导用户豁免后台进程限制，并进一步索取读取/发送短信、通话控制及无障碍服务等高危权限以实现常驻后台。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 应用展示仿冒的 Google Play Store 应用更新页诱使受害者误以为在进行常规升级；随后弹出关闭电池优化提示，宣称关闭限制是应用正常运行所必需的步骤（实为防止系统后台机制终止恶意进程）。

#### 阶段 4：四步渐进式金融与身份全要素表单收割

* **行为序列与强迫交互**：
  1. 恶意应用或内嵌钓鱼叠加层以“核验并停用信用卡保护计划”为唯一主线，将信息套取拆分为四个看似正规的递增步骤，逐步诱导受害者交出完整资金与身份凭据：
  2. **第 1 步（初始卡片采集）**：要求输入信用卡卡号、有效期（Expiry Date）及背面三位 CVV 安全码。
  3. **第 2 步（KYC 核验幌子）**：以强制性的“了解你的客户（KYC）”核验为名，要求输入网上银行（Net Banking）登录凭据以及信用卡背面印刷的网格数字（Grid Numbers）。
  4. **第 3 步（身份核验）**：跳转至个人信息表单，索要银行预留手机号、PAN 税务识别号及出生日期（部分变种模板还涉及 Aadhaar 身份号及政府补贴项目详情）。
  5. **第 4 步（证件拍照上传）**：最后一步要求受害者拍摄并上传信用卡正面照片，声称用于最终确认取消资格。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 页面将采集流程包装为停用“信用卡保护计划”的标准手续，先提示填写卡号、有效期与 CVV，再以强制“KYC 核验”为由索取网银登录凭据与卡片背面网格码，随后要求提交手机号、PAN 号与出生日期，最后要求上传信用卡正面照片以完成核验。

#### 阶段 5：短信 OTP 与来电全劫持、移动端控制台操控与算力挖矿

* **行为序列与强迫交互**：
  1. 木马在后台实时拦截受害者手机收到的全部短信（涵盖一次性密码 OTP、银行交易通知等，累计窃取逾 761 万条），并按家族归属近实时外传至攻击者控制的 Telegram 机器人、Firebase 实时数据库或远程 HTTP 后端。
  2. 攻击者通过专属的 Android 手机端管理控制 APK（如发现于 GitHub 仓库 `ranidevisingh901-debug/gsafsdfsdf` 的 `cyb3rx` 控制端）实时查看盗取的卡片信息与拦截短信，并向受害设备下发 `call_forward_activate`、`enableCallForwarding`、`set_sms_forwarding` 或自定义 USSD 拨号指令，强行开启呼叫转移以截断银行反欺诈回访核实电话，配合阶段 4 套取的网银与卡片全要素完成盗刷变现。
  3. 与此同时，内置的 `d-miner` / `XMRig` 挖矿载荷通过唤醒锁（Wake Locks）、静默音频循环与前台服务通知通道长期驻留运行，盗用终端算力连接矿池（`pool.fud2026[.]com:9000`）牟利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的新增诱骗话术（窃密、呼叫转移与挖矿均在后台或配合伪装界面静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **七大家族的趋同与独立演化特征**：7 个家族（`cyb3rx`、`appkjl`、`godz`、`d-passive`、`d-shine`、`GhostBat`/`GhostGrab`、`tenxen`）共用相同的加壳工具、银行/政务钓鱼主题以及短信拦截、呼叫转移、叠加钓鱼和 `XMRig` 挖矿核心能力，但在上线注册报文结构、C2 信道（Telegram Bot、Firebase 数据库、HTTP/WebSocket 后端）与指令命名体系（如 `call_forward_activate`、`fcall`、`callForward`、`enableCallForwarding`）上彼此独立。
* **移动端开发生态与手机端 C2 控制工具**：Group-IB 从 2024 年泄露的 Telegram 聊天截图中确认 `GhostBat` 开发者完全在 Android 手机端借助 `AIDE`、`MT Manager`、`Acode`、`Apktool M` 及 `Firebase` 应用完成恶意代码编写、编辑与打包（目录含 `AndroidIDEProjects` 及 `.java` 源码）；同时 `cyb3rx` 配套了硬编码主题路径的 Android 管理控制端 APK，支持按设备 UUID 远程拉取钓鱼表单与短信记录并下发转发/USSD 指令。
* **持久化与加密挖矿对抗**：`d-miner` 模块从攻击者基础设施下载经 `AES/CBC/PKCS5Padding` 加密的 `XMRig` 载荷，在内存中解密后连接指定矿池，并通过系统唤醒锁、静默音频循环播放及持久化前台通知规避 Android 后台查杀。
* **已披露完整样本 SHA-256 哈希清单（33 个）**：
  * `cyberx`（21 个）：`0ad853b29a7b3677488018061b109bba59b1a518c8f33b48de31ec532be69856`、`1e60421e83a317cfbfce980fefa926a847964bcc7b047908db65161148d0f624`、`2fbde057c22b6cb517116d6c797c3474de2f4d3bda09037a9f043a6ad843982f`、`3b64eeacacb94d70d498988fe8c6dcc25b133bcaea37fb69dc6f0cc26bde9921`、`5a0cd09adb09a79071a85edc931e02c8d565d6cb7cb58e5b0bffd866e6a2ffb4`、`5f09a31e28b755aab00fbf3669a7369d1205ac5dea85f0b328cb7cd76472e456`、`7e631e9f7791f4648f776419c020ce6c33071c3e195669dd473f1423f098d39d`、`47ae095fd9e5143798a70805a23eb294fc072170dac19c1fa112beca186d844a`、`65e64e65678f849871257dca43fccf8941ee0ee35fe6b72e86a34fe84e752e68`、`80de49a3bd719d62f3b2f24d584a03e3fff3e6ac46ad8bea3c04c8a09071ed3a`、`431ae9a0569c52de8fb5abffcf12919b8d685a879f4e777602ae490dbc2a6baa`、`902803b40aa30d12e60a37680b113d5fc7c79695b7e1b72904fa7de06cf9b27b`、`b2bfa29467c1979c044259d4ffe31fc32aa6ef33939779bd3b1ce6bedb44dea9`、`b332fa9c08020fbbc5503091b4f4a61ee66a05a0a76abf9a53db9f3d80c4862a`、`c9ead89d1bcb09923e1057bb4617726867154d36932ed1c2f82c2466bf11934c`、`c36d2b4480034a409f33cdef8d7c3501e75f14d2c5bd9a914a65fd7f3c47d74a`、`c6708166e0a6bf3484200fd6dd1569d89e81c36ffd76ff2ab5820b06fd2d5b54`、`cb86017411708eb6e5384fc0288b0ec4692ea45ef38586b7c67f99148e1117c3`、`cf32addd82960501859f205b0fca8c0b51a40857f71e4a2aee8d70b2433319b7`、`cf66a1acebd878d85345377be53ac0b241f517253811ec969c8ff9c751151424`、`dfa02773f97f552deb7ff04f5c598a81be4d236fe33adca2a47551485a3aeb2a`
  * `godz`（4 个）：`9e7cdafcb473d28e134f87d758839265e97b03cf260a186d0e21e1de8aeb7fa8`、`1b9052d85e12573b4f64f6a47f64803007b19990def1bc62a865de00149a825e`、`5c0f8bca492c9ee79d6bbd7a532945514670321a605002987f69e3331110e447`、`53f9fcf3a6fdc59e9a28fd129a32064d78628289eac72d47f53d63cbc434de41`
  * `ghostbat`（2 个）：`43b217184f7765c699fd887fe22c07c7656483dc088e0214587a4890b2b6aee6`、`34b75b78b6c575c8a9e71f712be9d90aa35a3a04b48839f86282678107f7876d`
  * `d-passive.ExampleAdmin`（1 个）：`1bfaaa9aed67552a2c368df3f264ef6878a4e7b43468546db77f095517b15b56`
  * `d-passive.TradeSignals`（1 个）：`04b35b0c199ef8a13d6ac18dfc6df2ea66a8ed5b6e464dc3a7db0839093882bd`
  * `tenxen`（2 个）：`d72335c0cbbcef002274c1a5087702ed4a91d91a79279104aaf111a33984ae5f`、`4a17171155997754ad735b460be67e344c5939d9cff498ce1d95bf554b93fc1b`
  * `d-shine`（1 个）：`3b6c2dcba751d1ea05b83fd609e13423dff575705920a1c835ff0d5f92403ffc`
  * `appkjl`（1 个）：`555e0506979e0b26e4318c0f7dfff0e3dc5c81bb7e3925f2cadd1bdeb843570f`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Group-IB — False Protection, Emptied Accounts: The Seven Android Trojan Families Targeting Indian Banking Apps (CyberDakait)](https://www.group-ib.com/blog/cyberdakait-seven-android-trojans-indian-banking)
* [Seven Android Trojan Families, Nearly 18,000 Compromised Devices & 7.6M+ Intercepted Texts in CyberDakait Cluster - Zimperium](https://zimperium.com/blog/mobile-threat-watch/seven-android-trojan-families-nearly-18000-compromised-devices)
* 本地真实样本总库归档（SHA-256 `47ae095fd9e5143798a70805a23eb294fc072170dac19c1fa112beca186d844a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_47ae095fd9e5143798a70805a23eb294fc072170dac19c1fa112beca186d844a.zip`
* 本地真实样本总库归档（SHA-256 `2fbde057c22b6cb517116d6c797c3474de2f4d3bda09037a9f043a6ad843982f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_2fbde057c22b6cb517116d6c797c3474de2f4d3bda09037a9f043a6ad843982f.zip`
* 本地真实样本总库归档（SHA-256 `80de49a3bd719d62f3b2f24d584a03e3fff3e6ac46ad8bea3c04c8a09071ed3a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_80de49a3bd719d62f3b2f24d584a03e3fff3e6ac46ad8bea3c04c8a09071ed3a.zip`
* 本地真实样本总库归档（SHA-256 `7e631e9f7791f4648f776419c020ce6c33071c3e195669dd473f1423f098d39d`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_7e631e9f7791f4648f776419c020ce6c33071c3e195669dd473f1423f098d39d.zip`
* 本地真实样本总库归档（SHA-256 `5a0cd09adb09a79071a85edc931e02c8d565d6cb7cb58e5b0bffd866e6a2ffb4`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_5a0cd09adb09a79071a85edc931e02c8d565d6cb7cb58e5b0bffd866e6a2ffb4.zip`
* 本地真实样本总库归档（SHA-256 `c6708166e0a6bf3484200fd6dd1569d89e81c36ffd76ff2ab5820b06fd2d5b54`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_c6708166e0a6bf3484200fd6dd1569d89e81c36ffd76ff2ab5820b06fd2d5b54.zip`
* 本地真实样本总库归档（SHA-256 `dfa02773f97f552deb7ff04f5c598a81be4d236fe33adca2a47551485a3aeb2a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_dfa02773f97f552deb7ff04f5c598a81be4d236fe33adca2a47551485a3aeb2a.zip`
