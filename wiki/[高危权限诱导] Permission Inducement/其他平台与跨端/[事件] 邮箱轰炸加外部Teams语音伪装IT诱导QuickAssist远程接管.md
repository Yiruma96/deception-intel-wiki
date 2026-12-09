# [事件] 邮箱轰炸加外部Teams语音伪装IT诱导QuickAssist远程接管

* **攻击类型**：高危远程控制与凭据权限诱导 · 邮箱轰炸（Email Bombing）制造焦虑 + 外部 Microsoft Teams 跨租户聊天/语音钓鱼（Vishing）冒充 IT 服务台 + 诱导开启系统内置 `Quick Assist` 或商业 RMM 远程接管、双向社工重置 MFA 及勒索/窃密入侵
* **活跃时间与地区**：2024 年 4 月至 2026 年 10 月持续演化 · 全球企业与高管终端（Windows 桌面端为主，重点行业涵盖制造业与专业科技服务业 PSTS，各占 2026 年 ReliaQuest 监测事件的 26%）
  * **规模与提速指标**：Microsoft 与 Rapid7 自 2024 年 4 月中旬起追踪 `Storm-1811`（关联 Black Basta 勒索团伙）；Mandiant 于 2025 年 12 月底捕获 `UNC6692` 定制恶意套件行动；Zscaler 自 2026 年 1 月起追踪 `GoGRPC` 初始访问集群；ReliaQuest 指出 Black Basta 衰退后 56% 的 Teams 钓鱼发生于 2026 年前 4 个月（仅 3 月占 32%），高管/管理层目标占比由 1–2 月的 59% 攀升至 3 月的 77%，跨用户聊天发起间隔短至 29 秒，最快 12 分钟进入恶意脚本执行；Arctic Wolf 共分析逾 400 起外部 Teams 聊天滥用事件（受害者交互后 15 分钟内即可触发载荷执行，约 30%–40% 使用默认 `*.onmicrosoft[.]com` 租户，付费域名中 `.top` 约占 50%、`.com` 约占 40%）；CISA 于 2023 年 11 月发布并于 2025 年 7 月 29 日更新 `Scattered Spider` 联合通告。
* **涉事软件与样本**：
  * **滥用通信与远控工具**：Microsoft Teams 外部联邦聊天/通话、Windows 内置 `Quick Assist`（`QuickAssist.exe` / `msra.exe`），以及商业/开源 RMM 与隧道工具（`AnyDesk`、`ScreenConnect`、`NetSupport Manager`、`Supremo Remote Desktop`、`TeamViewer`、`Atera`、`Zoho Assist`、`LogMeIn`、`Level.io`、`Fleetdeck.io`、`Pulseway`、`Splashtop`、`Tactical.RMM`、`Tailscale`、`Ngrok`、`Teleport.sh`、改名 OpenSSH）
  * **关联恶意家族与集群**：`Storm-1811`（`Qakbot`、`Cobalt Strike`、`SystemBC`、`EvilProxy`、`Black Basta`）、`UNC6692`（`SNOWBELT` 浏览器扩展、`SNOWGLAZE` 隧道、`SNOWBASIN` 本地回连后门）、`STAC4749` / `Chaos`、`Cactus`、`3AM`、`GoGRPC` 四变种（`Lep`/`Giver`/`Pet`/`Kind`）及同集群 `BlindDoor`、`S3Siphon`、`RevSocket`、`PyGRPC`、`RSOX`，以及 `Scattered Spider`（`AveMaria`/`WarZone`、`Raccoon Stealer`、`VIDAR Stealer`、`RattyRAT`、`DragonForce`）
  * **典型仿冒租户与恶意基础设施**：
    * 外部 Teams 仿冒租户与账号：`helpdeskteam365[.]onmicrosoft[.]com`、`itcoreportal[.]onmicrosoft[.]com`、`supportedge33[.]onmicrosoft[.]com`、`networkadmin916[.]onmicrosoft[.]com`、`internalit@internalsupportteams[.]onmicrosoft[.]com`、`itdesk@itdesk[.]top`、`helpdesk-support-office-3[.]com` 等
    * 载荷分发与 C2 域名：`upd7[.]com`、`upd7a[.]com`、`antispam3[.]com`、`greekpool[.]com`、`rewilivak13[.]com`、`instance-olqdnn-relay.screenconnect[.]com`、`service-page-25144-30466-outlook.s3.us-west-2.amazonaws[.]com`、`cloudfront-021.s3.us-west-2.amazonaws[.]com`、`wss://sad4w7h913-b4a57f9c36eb.herokuapp[.]com/ws`、`scansec-upd[.]com`、`update19.upldf[.]online`、`xeds.geranteeg[.]online`、`update-software[.]top` 等，及 `Scattered Spider` 定制仿冒域名模板（`targetsname-sso[.]com`、`targetsname-helpdesk[.]com`、`oktalogin-targetcompany[.]com`）
  * **代表性样本 SHA-256 哈希**：
    * `Storm-1811` / Rapid7：`71d50b74f81d27feefbc2bc0f631b0ed7fcdf88b1abbd6d104e66638993786f8`、`RuntimeBroker.exe`（改名 OpenSSH）`6F31CF7A11189C683D8455180B4EE6A60781D2E3F3AADF3ECC86F578D480CFA9`、`a.zip`（含 ScreenConnect）`A47718693DC12F061692212A354AFBA8CA61590D8C25511C50CFECF73534C750`、`a3.zip`（凭据窃取脚本）`76F959205D0A0C40F3200E174DB6BB030A1FDE39B0A190B6188D9C10A0CA07C8`、`s.zip` `C18E7709866F8B1A271A54407973152BE1036AD3B57423101D7C3DA98664D108`
    * `UNC6692`（Mandiant）：`SNOWBELT` (`background.js`) `7f1d71e1e079f3244a69205588d504ed830d4c473747bb1b5c520634cc5a2477`、`SNOWGLAZE` `2fa987b9ed6ec6d09c7451abd994249dfaba1c5a7da1c22b8407c461e62f7e49`、`SNOWBASIN` `c8940de8cb917abe158a826a1d08f1083af517351d01642e6c7f324d0bba1eb8`
    * `GoGRPC` 集群（Zscaler）：`Lep` `9136ffb749c6cec13b826cd4f25ffdcf170375889feba9fee28dd74c32578f52`、`Giver` `66b2b22397cea219266afb8cbbb28fe93997c1444f642a183ac8fc9ca1fabed5`、`Pet` `35ea50f16bd5c080c91dbaa3dd4937408ed9563c1d9aa1cd0c751ae58db0eedc`、`Kind` `f36bfccf944b5d1e5e306958c1a728e38786c042ee4e536cc44c9d43940b1121`、`RevSocket` `5d53246b0e6b681bc624739a7bead39a61fb07c0f4474b8170112e829c053f85`、`PyGRPC` `65af5c3ba2d00967b25b9165d2d3171fa81f209ee0790299805bb907d492a670`、`RSOX` `f85960dee17ba587b712cd8cdf89042bcd6ba711c3d5d548bef7c7f0988413f5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化邮箱轰炸制造紧迫感与外部 Teams 伪装 IT 建联

* **行为序列与强迫交互**：
  1. **批量邮件轰炸（Email Bombing）**：攻击者自动化将目标企业员工（尤其高管与主管）邮箱批量订阅至全球数百个合法新闻通讯服务，在数分钟内向收件箱倾泻大量正常确认邮件，既压垮邮件过滤与安全告警视线，又制造强烈的故障焦虑。
  2. **跨租户 Teams 定向触达**：邮件轰炸刚发生数分钟内，攻击者利用默认开启的 Microsoft Teams 外部联邦通信（External Access），通过一次性注册的 `*.onmicrosoft[.]com` 或低价 `.top` / `.com` 租户发起 1 对 1 聊天或语音通话（`ChatCreated`），刻意避开群聊审计；部分自动化团伙对同组织多名目标连续建联，间隔短至 29 秒，若一人拒绝便立即转向下一名受轰炸员工。
  3. **身份视觉伪装对冲外部标记**：攻击者在显示名中刻意追加 `(Internal)`、盾牌/工具表情符号、常见真实英文名字、本地化译名（如 `Supporte TI`）或直接嵌入目标公司名，削弱 Teams 自带「External」标识的警示效果。
* **真实诱骗原话 / 界面文案**：

> **【外部 Teams 伪装 IT 显示名（Microsoft / Arctic Wolf 实录）】**
> * `"Help Desk"` / `"Help Desk IT"` / `"Help Desk Support"` / `"IT Support"` / `"Microsoft Security"` / `"Help Desk Team"`
> * `"IT Support 🛡| Corporate IT Service 🛠 (Internal)"`（直译：IT 支持 🛡｜企业 IT 服务 🛠（内部））
> * `"Enterprise IT & Security (Internal)"`（直译：企业 IT 与安全（内部））
> * `"Business IT Solutions & Support (Internal)"`（直译：商业 IT 解决方案与支持（内部））
> * `"IT Service Desk – Liam"` / `"IT Support (Scott McGhee)"` / `"IT Service Desk (Matthew)"` / `"IT Support – Christopher Thomas"`
> * `"Supporte TI"`（法/西语本地化「IT 支持」变体）

#### 阶段 2：以「排查垃圾邮件轰炸」为由诱导开启 Quick Assist 或下载伪装补丁

* **行为序列与强迫交互**：
  1. **路径 A（系统内置 Quick Assist / RMM 接管 — Storm-1811 / ReliaQuest / Zscaler / Arctic Wolf）**：假冒 Helpdesk 工程师通过 Teams 语音或电话声称正在协助清理邮箱垃圾邮件故障，指导非技术背景员工直接按下 Windows 11 系统快捷键 `Ctrl + Win + Q` 唤起微软签名且免安装的内置 `Quick Assist`；若目标环境禁用 Quick Assist，则改诱导下载 `AnyDesk`、`Supremo Remote Desktop`、`ScreenConnect`、`TeamViewer` 等合法商业 RMM 工具。
  2. **路径 B（伪造反垃圾邮件补丁落地页 — UNC6692）**：攻击者在 Teams 聊天中推送托管于 AWS S3 的伪装链接，诱骗目标点击安装所谓「本地垃圾邮件过滤补丁」；页面强制检测 URL `?email=` 参数与浏览器类型，若非 Microsoft Edge 则锁定覆盖层强迫点击 `Open in Edge` 跳转至指定浏览器环境。
  3. **路径 C（Teams 聊天指令直跑 — Arctic Wolf 变体）**：部分变体类似 ClickFix 模式，直接由假 IT 人员在 Teams 聊天中指示受害人手动运行命令行拉取并执行托管于 Azure Blob Storage 的 MSI 安装包。
* **真实诱骗原话 / 界面文案**：

> **【Teams 聊天反垃圾邮件补丁诱导链接描述（Mandiant UNC6692 实录）】**
> * `"Microsoft Spam Filter Updates | Install the local patch to protect your account from email spamming"`（直译：微软垃圾邮件过滤器更新｜安装本地补丁以保护您的账户免受垃圾邮件轰炸）
>
> **【浏览器环境强迫切换弹窗（UNC6692）】**
> * `"Open in Edge"`（直译：在 Edge 中打开）
>
> **【原文转述话术】**
> * 假冒企业 IT 服务台人员在电话或 Teams 语音中声称发现目标收件箱遭遇垃圾邮件轰炸，主动提供故障排查与安全加固协助，并引导目标按 `Ctrl + Win + Q` 打开系统内置远程协助工具或安装指定远控软件。

#### 阶段 3：端内强迫交互授权控屏、二次输密钓鱼与伪造修复进度稳控

* **行为序列与强迫交互**：
  1. **Quick Assist 三步连续授权**：在语音实时催促下，受害人于 `Quick Assist` 界面输入攻击者口述的 6 位安全协助码 → 在屏幕共享权限对话框点击 `Allow` → 攻击者发起 `Request Control` 后受害人再次点击允许，彻底交出桌面完整键鼠控制权。
  2. **伪造修复工具稳控与凭据二次套取**：
     * 在 `Storm-1811` 与 Rapid7 案件中，攻击者借远控会话以安装「垃圾邮件过滤更新」为名弹出命令行或登录提示，要求受害人输入账户凭据；ReliaQuest 亦观察到攻击者执行伪装为邮件工具的 `MailAccountWizard.jar` 以强化 IT 排障假象。
     * 在 `UNC6692` 案件中，伪装为 `Mailbox Repair and Sync Utility v2.1.5.` 的配置面板引导受害人点击 `Health Check` 触发 `Authentication Required` 认证框，前端脚本刻意将前两次密码输入判错以诱导「二次复核防错」，同时播放 `Parsing configuration data`、`Checking mailbox integrity` 伪造进度条掩盖后台向 S3 外传凭据，并借 `Profile 1.3`、`Profile B5`、`Component Verification` 按钮分别投递恶意脚本与伪装可执行文件（`RegSrvc.exe`）。
  3. **持久化多渠道接管**：攻击者迅速部署第二套独立 RMM（如 `ScreenConnect`、`NetSupport`、`Level.io`）、改名 OpenSSH 隧道、无头 Edge 恶意扩展（`SNOWBELT`）或 `GoGRPC`/`RSOX` 等定制后门，确保即便 Quick Assist 会话结束仍保有持久化控制。
* **真实诱骗原话 / 界面文案**：

> **【Quick Assist 原生授权与控屏交互文案（Microsoft 实录）】**
> * `"Allow"`（直译：允许——屏幕共享确认）
> * `"Request Control"`（直译：请求控制——完全接管确认）
>
> **【伪造邮箱修复与校验进度界面文案（Mandiant UNC6692 实录）】**
> * 页面标题：`"Mailbox Repair and Sync Utility v2.1.5."`（直译：邮箱修复与同步工具 v2.1.5） / `"Configuration Management Panel"`（直译：配置管理面板）
> * 诱导按钮与弹窗：`"Health Check"`（健康检查）、`"Authentication Required"`（需要身份验证）、`"Profile 1.3"`、`"Profile B5"`、`"Component Verification"`（组件校验）
> * 稳控进度提示：`"Parsing configuration data"`（正在解析配置数据）、`"Checking mailbox integrity"`（正在检查邮箱完整性）、`"Configuration completed successfully"`（配置已成功完成）

#### 阶段 4：双向社工重置 MFA、凭据收割、内网横向渗透与勒索/数据勒索

* **行为序列与强迫交互**：
  1. **AiTM 钓鱼与双向社工劫持 MFA**：`Storm-1811` 向受害人推送 `EvilProxy` 钓鱼页截获密码与已认证会话；`Scattered Spider` 进一步结合公开社工画像、SIM 卡劫持、高频推送轰炸诱导点击 `Accept`（MFA Fatigue），甚至反向冒充员工致电真实外包 IT 服务台套取重置流程并诱导客服重置密码、将员工 MFA 令牌迁移至攻击者设备。
  2. **极速内网侦察与权限提升**：攻击者在获得会话后最快 12–15 分钟内启动 AD 域与安全软件侦察（`Storm-1811` 经 `Qakbot`/DLL 侧载部署 `Cobalt Strike`；`UNC6692` 经 `SNOWGLAZE` 隧道扫描内网并转储 `lsass.exe` 与域控 `NTDS.dit`/`SAM`/`SYSTEM`/`SECURITY` 经 LimeWire 外传；`GoGRPC` 集群用 `S3Siphon` 过滤窃取桌面、文档与 OneDrive 文件至 S3）。
  3. **数据勒索与加密收割**：`Storm-1811` 等团伙借助 `PsExec` 等横向工具全网投递 `Black Basta` 勒索软件；`Scattered Spider` 除窃取 Snowflake 云库、代码仓库与签名证书外，亦向 VMware ESXi 部署 `DragonForce` 勒索软件实施双重勒索，并潜伏在企业 Slack/Teams/邮件中监听安全团队应急响应通话。
* **真实诱骗原话 / 界面文案**：

> **【MFA 疲劳轰炸诱导确认按钮（CISA Scattered Spider 实录）】**
> * `"Accept"`（直译：接受）
>
> **【原文转述话术】**
> * `Scattered Spider` 分多轮致电员工与真实 IT 服务台：先套取密码重置核验流程与员工个人信息，再冒充该员工说服客服直接重置账户密码并将 MFA 绑定转移至攻击者控制的独立设备。

---


![阶段 2 实景（报告原图）：Microsoft 365 审计日志记录攻击者利用外部租户账号 helpdesk@llladminhlpll.onmicrosoft.com（来源 IP 78.46.67.201）连续向目标员工创建 Teams 聊天并发送诱骗消息](../../assets/report_screenshots/p1_perm/www-sophos-com-e19b563813_f7ec6bd4.png)

![阶段 4 实景（报告原图）：STAC5143 经控屏投放的混淆版 RPivot Python 后门代码片段，采用与 FIN7 历史样本一致的 lambda 结合反转 Base64 与 zlib 解压混淆结构](../../assets/report_screenshots/p1_perm/www-sophos-com-e19b563813_1b8ff991.png)

### 真实样本静态逆向与代码对抗特征

* **前端环境门控与双次输密钓鱼机制（`UNC6692`）**：钓鱼页脚本强制校验 `?email=` URL 参数（缺失即跳转 `about:blank` 以规避沙箱），并借 `microsoft-edge:` 协议强制引导至 Edge；提交表单时故意拒收前两次密码输入以降低错录率，同步以假进度条掩护向云存储桶外传凭据。
* **模块化云原生后门与浏览器扩展驻留（`UNC6692` SNOW 生态）**：利用同名 AutoHotKey 可执行文件与脚本自动联动释放伪装为 `MS Heartbeat` / `System Heartbeat` 的非商店 Chromium 扩展 `SNOWBELT`，通过计划任务启动无头 Edge（`--headless=new --load-extension`）维持驻留并基于时间戳种子推导 S3 桶地址与 Web Push 唤醒；配合 Python 隧道 `SNOWGLAZE`（WebSocket+Base64 封装 SOCKS 流量）及本地 HTTP 服务 `SNOWBASIN` 构成完整控端闭环。
* **gRPC/WebSocket 定制后门与多语言代理演进（`GoGRPC` 集群）**：2026 年 1–6 月间 `GoGRPC` 历经 `Lep`、`Giver`、`Pet`、`Kind` 四代迭代，基于 HTTP/2 gRPC（后期启用 TLS 与字段/协议名混淆）执行远程指令与主机指纹上报；同集群配套 `BlindDoor`、`S3Siphon`（伪装 `BackupAgent/1.0` 过滤百兆以内敏感文档外传）、`RevSocket`（Go + WebSocket + `yamux` 多路复用与证书固定）、`PyGRPC`（Pyarmor 保护）及 Rust 编写的 `RSOX` 代理中继。
* **合法工具改名、DLL 侧载与混淆脚本加载（`Storm-1811` / Arctic Wolf）**：将合法 OpenSSH 重命名为 `RuntimeBroker.exe` 结合注册表自启维持反向隧道；利用合法 `7zG.exe` 侧载经篡改的 `7z.DLL` 解密注入 `Cobalt Strike`；Arctic Wolf 披露的 Teams 变体则通过 Azure Blob 分发 MSI，释放十六进制与 AES 多层混淆的 `cleaner.ps1` 加载便携式 `pythonw.exe` 执行内网 AD 收集模块 `ss.py`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Threat actors misusing Quick Assist in social engineering attacks leading to ransomware (2024-05-15)](https://www.microsoft.com/en-us/security/blog/2024/05/15/threat-actors-misusing-quick-assist-in-social-engineering-attacks-leading-to-ransomware)
  * [Rapid7: Ongoing Social Engineering Campaign Linked to Black Basta Ransomware Operators (2024-05-10)](https://www.rapid7.com/blog/post/2024/05/10/ongoing-social-engineering-campaign-linked-to-black-basta-ransomware-operators)
  * [Google Cloud / Mandiant: UNC6692 Social Engineering & Custom Malware (2026-04-23)](https://cloud.google.com/blog/topics/threat-intelligence/unc6692-social-engineering-custom-malware)
  * [ReliaQuest: Are Former Black Basta Affiliates Automating Executive Targeting? (2026-04-14)](https://reliaquest.com/blog/threat-spotlight-are-former-black-basta-affiliates-automating-executive-targeting)
  * [Zscaler ThreatLabz: Helpdesk Hijackers — Teams Vishing, Quick Assist, and GoGRPC Backdoor (2026-07-27)](https://www.zscaler.com/blogs/security-research/helpdesk-hijackers-teams-vishing-quick-assist-and-gogrpc-backdoor)
  * [Arctic Wolf: Threat Actors Abuse Microsoft Teams External Chat for Initial Access (2026-10-26)](https://arcticwolf.com/resources/blog/threat-actors-abuse-microsoft-teams-external-chat-for-initial-access)
  * [CISA Advisory AA23-320A: Scattered Spider (2025-07-29)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
* [Sophos X-Ops: Email Bombing & Microsoft Teams Vishing Ransomware](https://www.sophos.com/en-us/blog/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing)
* [Microsoft Security Blog: Disrupting Threats Targeting Microsoft Teams](https://www.microsoft.com/en-us/security/blog/2025/10/07/disrupting-threats-targeting-microsoft-teams)
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Storm-1811（Black Basta）邮件轰炸与假IT语音诱导开启Quick Assist案.md`）：`0f9156f91c387e7781603ed716dcdc3f5342ece96e155115708b1662b0f9b4d0`、`1ad05a4a849d7ed09e2efb38f5424523651baf3326b5f95e05f6726f564ccc30`、`1cb1864314262e71de1565e198193877ef83e98823a7da81eb3d59894b5a4cfb`、`93058bd5fe5f046e298e1d3655274ae4c08f07a8b6876e61629ae4a0b510a2f7`
* [Storm-1811 exploits RMM tools to drop Black Basta ransomware - Zscaler](https://www.zscaler.com/blogs/product-insights/storm-1811-black-basta)
