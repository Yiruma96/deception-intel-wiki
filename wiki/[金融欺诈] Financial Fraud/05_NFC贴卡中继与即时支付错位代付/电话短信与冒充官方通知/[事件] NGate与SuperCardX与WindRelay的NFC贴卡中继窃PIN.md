# [事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN

* **攻击类型**：密码框诱导（Android 仿冒银行/政务 NFC 安全核验页面窃取卡 PIN + 禁用生物识别迫使回退输入锁屏 PIN + NFC 近场芯片 APDU 实时中继取现）
* **活跃时间与地区**：2023 年 11 月至 2026 年 8 月持续演化（2025 上半年全球 NFC 相关攻击较 2024 下半年激增超 35 倍；2026 年前 4 个月 Android 端 NFC 攻击同比上升 188%，仅卡巴斯基同期即拦截 35,600 次；捷克警方 2024 年 3 月抓获一名 22 岁嫌疑人即从最后 3 名受害者身上缴获 160,000 捷克克朗 / 逾 6,000 欧元；Group-IB 追踪中文 Tap-to-pay 团伙在 2024 年 11 月至 2025 年 8 月仅单一 POS 商户端确认欺诈交易额达 355,000 美元）；波及捷克、斯洛伐克、斯洛文尼亚、波兰、意大利、俄罗斯、巴西及中国大陆
* **涉事软件与样本**：
  * **NGate 家族（2024 捷克 & 2026 巴西篡改版 `HandyPay`）**：基于开源 `NFCGate` 改造；2024 捷克 6 个样本共用包名 `rb.system.com` 与同一开发者证书（SHA-1: `0C799950EC157BB775637FB3A033A502F211E62E`），伪装为 `csob_smart_klic.apk`（SHA-1: `7225ED2CBA9CB6C038D8615A47423E45522A9AD1`、`66DE1E0A2E9A421DD16BD54B371558C93E59874F`）、`george_klic.apk` / `george_klic-0304.apk`（SHA-1: `DA84BC78FF2117DDBFDCBA4E5C4E3666EEA2013E`、`E7AE59CD44204461EDBDDF292D36EEED38C83696`）、`rb_klic.apk`（SHA-1: `103D78A180EB973B9FFC289E9C53425D29A77229`、`11BE9715BE9B41B1C8527C9256F0010E26534FDB`）；分发域 `raiffeisen-cz[.]eu`、`app.mobil-csob-cz[.]eu`；跳转钓鱼域 `client.nfcpay.workers[.]dev` 及 `tbc-app[.]life` 子域；C2 端口 `5566`（`172.187.98[.]211`、`185.181.165[.]124` / `nfc.cryptomaker[.]info`）。2026 年 4 月出现篡改合法应用 `HandyPay` 的巴西葡语变种
  * **SuperCard X 家族（中文背景 MaaS）**：分 `Reader`（受害者端）与 `Tapper`（攻击者端），意大利活动样本包括 `Verifica Carta`（SHA-256: `2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0`）、`SuperCard X`（SHA-256: `3f39044c146a9068d1a125e1fe7ffc3f2e029593b75610ef24611aadc0dec2de`）、`KingCard NFC`（SHA-256: `3fb91010b9b7bfc84cd0c1421df0c8c3017b5ecf26f2e7dadfe611f2a834330c`），C2 域名 `api.kingcardnfc[.]com`、`api.kingnfc[.]com`、`api.payforce-x[.]com`；**本地实测 4 个俄语区换皮实样**：
    * 俄央行护卡 `Защита Карт ЦБРФ`（包名 `com.bxqnajea.fprdbjts`，SHA-256: `f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef`）
    * 俄电子政务门户 `Госуслуги`（包名 `com.vkkbewdw.lxuztpyx`，SHA-256: `e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436`）
    * 俄联邦税务局 `ФНС`（包名 `com.oknzathz.ttkraydk`，SHA-256: `0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4`）
    * 俄央行储备 `ЦБРезерв+`（包名 `com.lvzzgakt.schovlyz`，SHA-256: `45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1`）
  * **WindRelay + SpyNote RAT 组合（2025.11–2026.07）**：独立研发 NFC 中继木马 `WindRelay`（23 个 VT 样本，C2 IP `88[.]86[.]124[.]114`、`185[.]100[.]87[.]116`、`185[.]100[.]87[.]223`、`213[.]218[.]160[.]48`）与 `SpyNote` 远控协同作案
  * **RatOn + NFSkate 组合（2025.07–2025.09）**：原生编写多功能银行/勒索/ATS 木马 `RatOn` 动态投放三阶段载荷 `NFSkate`，钓鱼与 C2 域包括 `tiktok18[.]world`、`marvelcore[.]top`、`evillab[.]world`、`www-core[.]top`；针对捷克 `George Česko` 网银及 MetaMask/Trust/Blockchain.com/Phantom 钱包
  * **中国大陆国内仿冒应用**：假借「账户安全助手」「NFC 验证中心」名义分发

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：退税/异常交易短信与通话社工（TOAD）引流

* **行为序列与强迫交互**：
  1. **捷克 `NGate` 二段式接力骗局（2023.11–2024.03）**：攻击者先向随机手机号群发“所得税超额退税可领”短信，附带仿冒银行的钓鱼链接（最初引导安装浏览器角标明显的 PWA，随后升级为 Chrome 生成的无角标 WebAPK 以绕过“允许未知来源应用”提示）。受害者在钓鱼网页输入网银凭据后，攻击者立刻冒充银行员工致电受害者，告知其账户因刚点击短信已被盗用，要求下载另一条短信中的“安全应用”（即 `NGate`）修改 PIN 并核验银行卡以“保护资金”。
  2. **意大利 `SuperCard X` TOAD 电话诱导（2025.04）**：攻击者通过短信或 WhatsApp 发送伪造的银行安全警报（通知存在可疑出账交易并附带客服争议电话）。受害者回拨后进入通话操控：对方借“验证/重置卡片”诱使受害者在手机银行 App 内查看并报出卡片 PIN 码，同时指导其进入银行卡设置**取消消费与提现限额**，随后发送下载链接诱导安装伪装为安全工具的 `Reader`（如 `Verifica Carta`）。
  3. **中东欧 `WindRelay + SpyNote` 13 分钟实名制通话操控（2026.08）**：诈骗者掌握受害者姓名与手机号后冒充银行人员致电称银行卡存在问题；在 **13 分钟通话**内全程保持实时语音引导（不触发屏幕共享），诱使受害者通过包安装器侧载一个**以受害者本人真实姓名命名的 `SpyNote` RAT**（利用 `SpyNote APK Builder` 定制名称以消除疑心），随即借助 `SpyNote` 无障碍权限在后台静默侧载 `WindRelay`，同时利用远控替受害者申请一笔数字贷款。
  4. **捷克/斯洛伐克 `RatOn` 成人站诱导（2025.07–09）**：通过含 `TikTok18+` 字样的成人主题钓鱼域名诱导下载伪装为第三方软件安装器的 Dropper，诱骗授予“安装未知应用”权限后由内置 WebView 调用 `installApk` 静默安装二阶段 `RatOn`，再通过 `/access` 网页诱骗点击 `askAccessibility` 开启无障碍及设备管理器权限。
  5. **中国大陆“异常交易”社工线（2025 上半年）**：不法分子冒充银行风控或金融平台客服致电/发短信，以“名下银行卡存在异常交易，须立即配合芯片验证”为由诱导下载「账户安全助手」或「NFC 验证中心」。
* **真实诱骗原话 / 界面文案**：

> **【中国大陆“异常交易”社工话术（威胁猎人报告）】**
> * 「你名下银行卡存在异常交易」
> * 「将银行卡贴近手机背面，配合完成芯片验证」
>
> **【原文转述话术（`NGate` / `SuperCard X` / `WindRelay` 电话及短信话术）】**
> * `NGate`（捷克）：短信谎称受害者有一笔所得税多缴退税可申领；随后冒充银行员工致电称受害者账户已被攻陷，为“保护资金”必须通过新链接安装应用修改 PIN 并验证银行卡。
> * `SuperCard X`（意大利）：短信/WhatsApp 冒充银行风控警报称账户发生可疑出账，诱使回拨争议电话后以“重置或验证卡片”要求取消消费限额并安装卡片验证工具。
> * `WindRelay`（中东欧）：冒充银行员工致电声称银行卡出现故障，并刻意推送以受害者本人真实姓名命名的木马应用以建立“官方已核实本人身份”的虚假信任。

#### 阶段 2：极简权限避检侧载与伪造银行/政务认证入口

* **行为序列与强迫交互**：
  1. **零无障碍极简权限伪装（`SuperCard X` 与本地 4 份俄语实样）**：为规避主流杀毒软件与终端安全模型基于权限组合的启发式查杀，`SuperCard X` 受害者端（`Reader`）彻底剥离远程控制、短信拦截、无障碍服务等敏感权限，仅申请 `NFC` 与基础网络权限（如本地实测的俄央行 `Защита Карт ЦБРФ`、`ЦБРезерв+` 仅声明 10 项权限，俄政务 `Госуслуги` 与联邦税务局 `ФНС` 甚至仅声明 8 项权限、零无障碍）；意大利定制版还刻意移除了登录界面上的 `"Register"` 按钮与 Telegram 引流字样，由攻击者口头告知预创建账号建立后台绑定。
  2. **未开启 NFC 时的强迫引导弹窗（本机真机实拍实证）**：当本地实测的 4 个俄语区伪装应用在未开启或不支持 NFC 的设备上启动时，均在仿冒俄国徽双头鹰 / `Госуслуги` / `ФНС` 欢迎页与客户验证页上方直接弹出英文警示对话框，强制提示启用 NFC 方可继续。
* **真实诱骗原话 / 界面文案**：

> **【本地 4 个俄语区 `SuperCard X+` 实样真机界面原话（本机实拍提取）】**
> * 欢迎页标题：`"Добро пожаловать"`（“欢迎”）
> * 仿冒身份与引导标题：`"Верификация клиента"`（“客户验证”）
> * 贴卡指引正文：`"Для верификации, удерживайте карту банка у задней стенки смартфона."`（“为进行验证，请将银行卡贴靠在智能手机背面。”）
> * NFC 未开启强迫弹窗：`"Warning"` / `"Your device does not support NFC or you turned it off. Please enable NFC."`（“警告：您的设备不支持 NFC 或您已将其关闭。请启用 NFC。”）

![阶段 2 实景（本机实拍）：SuperCard X+ 伪装俄罗斯央行护卡「Защита Карт ЦБРФ」（f788b3536222）启动欢迎页与强制开启 NFC 提示弹窗](../../../assets/samples/android/f788b3536222_emu_step1.png)

![阶段 2 实景（本机实拍）：SuperCard X+ 伪装俄罗斯联邦税务局「ФНС」（0e2aee7b6cf5）欢迎页与启用 NFC 警告弹窗](../../../assets/samples/android/0e2aee7b6cf5_emu_step1.png)

#### 阶段 3：端内仿冒界面窃取卡 PIN、禁用生物识别与强迫贴卡

* **行为序列与强迫交互**：
  1. **`NGate` WebView 窃取个人资料与旧 PIN**：启动后立即展示高仿目标银行的 WebView（如 ČSOB、Raiffeisenbank、George），依次要求填写客户 ID、出生日期以及银行卡 PIN 码（借口修改或核验旧 PIN），并要求打开手机 NFC 将支付卡紧贴手机背面。
  2. **`RatOn` 禁用生物识别与锁屏密码过期胁迫**：`RatOn` 利用获得的设备管理器与无障碍权限，下发 `disable_keyguard` 指令**强迫受害者停用指纹/人脸等生物识别解锁并回退输入数字 PIN/图案/密码**，或下发 `expire_password` 强制锁屏密码立刻过期迫使其在键盘记录器监控下重设密码；同时还可弹出行情/勒索模板覆盖层（`block` / `overlay`）或按 `nfs` / `nfs_inject` 指令投放安装三阶段 `NFSkate` 并展示贴卡引导 HTML 覆盖层。
  3. **`SuperCard X` 与 `WindRelay` 语音协同贴卡输 PIN**：在电话中同步指挥受害者将实体借记卡或信用卡紧贴手机背面 NFC 区域，同时在端内（`WindRelay`）或通话（`SuperCard X`）中交付银行卡交易 PIN 码。
* **真实诱骗原话 / 界面文案**：

> **【`SuperCard X+` 俄语各政务/央行马甲贴卡引导界面实景文案（本机实拍提取）】**
> * 界面标题：`"Верификация клиента"`（“客户验证”）
> * 界面指令：`"Для верификации, удерживайте карту банка у задней стенки смартфона."`（“为进行验证，请将银行卡贴靠在智能手机背面。”）

![阶段 3 实景（本机实拍）：SuperCard X+ 俄央行护卡变种（f788b3536222）进入「Верификация клиента」客户验证页要求将银行卡贴靠手机背面](../../../assets/samples/android/f788b3536222_emu_step2.png)

![阶段 3 实景（本机实拍）：SuperCard X+ 俄电子政务「Госуслуги」变种（e95e642a99f9）客户验证贴卡诱导页面](../../../assets/samples/android/e95e642a99f9_emu_step2.png)

![阶段 3 实景（本机实拍）：SuperCard X+ 俄联邦税务局「ФНС」变种（0e2aee7b6cf5）客户验证贴卡诱导页面](../../../assets/samples/android/0e2aee7b6cf5_emu_step2.png)

![阶段 3 实景（本机实拍）：SuperCard X+ 俄央行储备「ЦБРезерв+」变种（45bba7681e5a）客户验证贴卡诱导页面](../../../assets/samples/android/45bba7681e5a_emu_step2.png)

#### 阶段 4：APDU 实时中继至 ATM/POS 无卡取现与自动化并发洗劫

* **行为序列与强迫交互**：
  1. **毫秒级双向芯片握手与无卡套现**：受害者非 Root 手机在贴卡瞬间扮演读卡器角色，与银行卡芯片完成实时 APDU 交互（包含单次交易动态认证码），经 C2 中继服务器毫秒级转发至攻击者持有的 Root Android 手机（`Tapper` / 卡模拟端）。攻击者站在 ATM 或商户 POS 机前贴机即可模拟原卡完成高额消费或配合窃得的 PIN 码直接取出现金（`SuperCard X` 的 `Reader` 还内置多种 ATR 报文库以匹配不同卡片通信参数）。
  2. **双通道并发收割（`WindRelay + SpyNote`）**：通话结束前后，攻击者不仅通过 `WindRelay` 中继完成实体卡近场盗刷，还利用 `SpyNote` 在受害者手机银行端内发放的网络贷款完成双重变现。
  3. **自动化转账与加密钱包清扫（`NGate` 备选与 `RatOn` ATS）**：若 NFC 中继受阻，`NGate` 团伙凭已获取的网银凭据登录后台提高转账限额直接划转；`RatOn` 则在收到 `check_limit`、`limit`、`transfer` 指令后自动打开捷克 `George Česko` 网银检索捷克语按钮（`Nová platba` → `Zadat platbu` → `Nový příjemce` → `Domácí číslo účtu` → `Další` → `Odeslat` → `Ano, pokračovat` → `Zaplatit` → `Hotovo`）并自动填入前期截获的 PIN 完成转账，同时接管 `MetaMask`、`Trust`、`Blockchain.com`、`Phantom` 窃取助记词。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外话术（主要在后台中继、ATM/POS 现场套现或无障碍自动点击中完成）。

---

### 真实样本静态逆向与代码对抗特征

* **`NGate` JS 桥接控制与中继架构（ESET 披露）**：
  * 不同于传统 C2 轮询木马，`NGate` 通过 `WebView` 中的 JavaScript 接口直接驱动原生 Android 功能，实现机型/NFC 状态查询、中继服务器配置（5566 端口）及中继模式启停；所有 6 个捷克样本均硬编码跳转地址 `https://client.nfcpay.workers[.]dev/?key=<ID>`。
* **`SuperCard X` 通信与对抗特征（Cleafy 披露 + 本地 4 份实样核验）**：
  * **mTLS 双向认证**：客户端与 C2（如 `api.kingcardnfc[.]com`）通信强制校验双向 TLS 证书，未携带合法客户端证书直接返回 HTTP `400 Bad Request`（`"No required SSL certificate was sent."`）。
  * **ATR 报文库与极简权限**：`Reader` 内嵌多种卡片 ATR（Answer To Reset）协商报文用于精确卡模拟，同时清单剥离传统银行木马权限。
  * **本地 4 份俄语实样静态共性（`f788b353`、`e95e642a`、`0e2aee7b`、`45bba768`）**：
    * 均面向 `targetSdk=34`，采用随机双段包名（如 `com.bxqnajea.fprdbjts`、`com.vkkbewdw.lxuztpyx`、`com.oknzathz.ttkraydk`、`com.lvzzgakt.schovlyz`）及极简双字母随机自签证书（`CN=TE, O=KT, C=US`、`CN=ZG, O=IU, C=US`、`CN=SU, O=SM, C=US`、`CN=QN, O=RW, C=US`）；
    * 四份样本均为未加壳标准 APK（均含 2 个未加壳 DEX，约 14.6 MB，内嵌 1 份 HTML/JS 资产），静态 DEX 均命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`，且保留了开源 NFCGate 免责声明字符串（`"DISCLAIMER: This application was built for..."`）及 `libnfcgate.so`；其中 `45bba768` 等样本 `Manifest` 仅声明 10 项（或 8–13 项）权限且无无障碍服务声明。
* **`WindRelay` 与 `RatOn` 关键对抗机制**：
  * **`WindRelay` 权限组合与隔离**：除 `NFC`、`INTERNET`、`ACCESS_NETWORK_STATE`、`READ_CONTACTS` 外，申请罕见的 `DUMP` 权限探查设备状态，并定义自定义 `<apk_name>.*` 权限隔离自身组件以对抗安全软件检查。
  * **`RatOn` 多阶段动态装配与高危指令**：Dropper 通过 `WebView` JS 导出 `installApk` 触发 `PackageInstaller` 安装二阶段 APK；二阶段再经 `/access` 页面导出 `askAccessibility` 骗权；支持 `expire_password`（强制密码过期）、`disable_keyguard`（禁用生物识别）、`block` / `overlay`（WebView/文本覆盖层）、`nfs` / `nfs_inject`（投放与拉起 `NFSkate`）、`transfer`（自动转账 ATS）及 `metamask` / `trust` / `blockchain` / `phantom`（钱包助记词窃取）等 39 项 JSON 指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET: NGate Android Malware Relays NFC Traffic (2024-08-22)](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash)
  * [ESET: New NGate Variant in Trojanized NFC App (2026-04-21)](https://www.welivesecurity.com/en/eset-research/new-ngate-variant-hides-in-a-trojanized-nfc-payment-app)
  * [Cleafy: SuperCard X Chinese-Speaker MaaS (2025-04-18)](https://www.cleafy.com/cleafy-labs/supercardx-exposing-chinese-speaker-maas-for-nfc-relay-fraud-operation)
  * [Group-IB: WindRelay NFC + SpyNote RAT Combo (2026-08-12)](https://www.group-ib.com/blog/windrelay-nfc-spynote-rat-combo-fraud)
  * [ThreatFabric: The Rise of RatOn (2025-09-09)](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
  * [威胁猎人：2025上半年互联网黑灰产趋势 (2025-07-22)](https://www.threathunter.cn/research/2025-h1-black-grey-industry)
* **真实下载样本**：
  * `SuperCardX-NFC`（`Защита Карт ЦБРФ` · 来源池: `MalwareBazaar_Live`）| 完整 SHA-256: `f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_f788b3536222_f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_f788b35362229427.apk`
  * `SuperCardX-NFC`（`Госуслуги` · 来源池: `MalwareBazaar_Live`）| 完整 SHA-256: `e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_e95e642a99f9_e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_e95e642a99f9c281.apk`
  * `SuperCardX-NFC`（`ФНС` · 来源池: `MalwareBazaar_Live`）| 完整 SHA-256: `0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_0e2aee7b6cf5_0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_0e2aee7b6cf50249.apk`
  * `SuperCardX`（`ЦБРезерв+` · 来源池: `MalwareBazaar_Live`）| 完整 SHA-256: `45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_45bba7681e5a_45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_45bba7681e5a2c35.apk`
