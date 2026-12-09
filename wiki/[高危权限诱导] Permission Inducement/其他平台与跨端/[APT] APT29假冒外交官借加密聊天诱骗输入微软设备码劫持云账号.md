# [APT] APT29假冒外交官借加密聊天诱骗输入微软设备码劫持云账号

* **攻击类型**：高危权限诱导 / OAuth 设备码授权钓鱼（Microsoft Device Code Authentication Phishing）
* **活跃时间与地区**：2025 年 1 月中旬至 2025 年 2 月 13 日（Volexity 披露日） · 涉及美国、欧洲及乌克兰相关政府、国防、议会与智库机构（攻击者冒充美国国务院、乌克兰国防部、欧洲议会及知名研究机构人员） · 原文披露同一时期追踪到俄罗斯背景团伙（`CozyLarch` / `UTA0304` / `UTA0307`）发起的多起高定向活动，其中 `CozyLarch` 使用 7 个 Gmail 账号与近十个美国移动无线代理 IP 投递钓鱼邮件，`UTA0304` 与 `UTA0307` 均导致客户 M365 账号失陷并发生 OneDrive/M365 文件批量下载窃密
* **涉事软件与样本**：
  * **攻击团伙**：`CozyLarch`（Volexity 中等置信度评估与 `DarkHalo` / `APT29` / `Midnight Blizzard` / `CozyDuke` 重叠）、`UTA0304`、`UTA0307`（均被评估为俄罗斯背景威胁行为体）
  * **仿冒/利用平台与流程**：Microsoft 365（M365）、Microsoft Teams、Microsoft Entra ID（Device Code OAuth 认证流）、Element 加密聊天应用（Matrix 协议）、Signal、Gmail
  * **合法被滥用认证页面**：`https://login.microsoftonline.com/common/oauth2/deviceauth`、`https://www.microsoft.com/devicelogin`、`https://aka.ms/devicelogin`
  * **滥用应用身份（`appId` / `client_id`）**：Microsoft Office（早期及部分活动）、Microsoft Teams（`appDisplayName`: `"Microsoft Teams"`, `appId`: `"1fec8e78-bce4-4aaf-ab1b-5451cc387264"`）
  * **攻击基础设施与域名**：
    * `UTA0304` 自建 Element 服务器及关联域名：`sen-comms[.]com`（`107.189.27.41`，高置信度）、`comms-net[.]com`（`107.189.26.199`，高置信度）、`afpi-sec[.]com`（`144.172.113.77`，中置信度）、`chromeelevationservice[.]com`（`167.88.162.72`，中置信度）
    * `UTA0307` 中间页与状态轮询域名：`connect-71q.pages[.]dev`、`rosejob[.]com`
  * **伪造发件人与实际发件邮箱（`CozyLarch`）**：伪造显示名称及 `Reply-To` 为 `invites@microsoft[.]com`；实际发件 Gmail 账号包括 `brensonkarl@gmail[.]com`、`kaylassammers@gmail[.]com`、`kendisggibson@gmail[.]com`、`leslytthomson@gmail[.]com`、`mikedanvil@gmail[.]com`、`sheilmagnett@gmail[.]com`、`susannmarton@gmail[.]com`，经美国 AT&T 与 Verizon Wireless 移动网络代理 IP 发送
  * **后渗透接入基础设施**：VPS、Tor 出口节点（`UTA0304`，伴随 `python-requests/2.25.1` 脚本化下载）、Mullvad VPN（原文拼作 `Mullad VPN`）出口节点（`UTA0307`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒外交与研究机构人员建立外联与实时信任

* **行为序列与强迫交互**：
  1. **案例 A（`UTA0304`，2025 年 1 月下旬）**：攻击者首先在加密即时通讯应用 **Signal** 上冒充**乌克兰国防部高级官员**主动联系受害者，随后要求受害者将对话从 Signal 迁移至另一款支持自建服务器的加密聊天应用 **Element**，并加入攻击者自建控制的 Element 服务器（`sen-comms[.]com`），以便进行实时交互并铺垫 15 分钟有效期的设备码投递窗口。
  2. **案例 B（`UTA0307`，2025 年 1 月下旬至 2 月 13 日）**：攻击者冒充**欧洲议会外交事务委员会成员**（Member of the European Parliament, Committee on Foreign Affairs），向多家机构目标发送高度定制的初始鱼叉邮件。初始邮件**完全不含任何恶意链接或附件**，仅提议召开 Microsoft Teams 视频会议，探讨美国总统特朗普新任期对美欧关系的影响、东欧与高加索局势或中国外交政策及中欧关系，待目标回复并建立多轮往来互动后才推进后续环节。
  3. **案例 C（`CozyLarch / APT29`，2025 年 2 月上旬）**：未进行事前聊天或邮件预热，直接向目标投递仿冒**美国国务院（US Department of State）**发出的微软外部协作或 Teams 群聊邀请邮件，利用混合 Unicode 字符编码在发件人友好名称中伪装成 `invites@microsoft[.]com`。
* **真实诱骗原话 / 界面文案**：

> **【`UTA0307` 初始试探邮件主题原话】**
> * `"Trump and EU"`（特朗普与欧盟）
> * `"Discussion on Eastern Europe and the Caucasus"`（关于东欧与高加索地区的讨论）
> * `"Discussion about Donald Trump’s new term"`（关于唐纳德·特朗普新任期的讨论）
> * `"Discussion about Trump & US relations with Europe"`（关于特朗普及美欧关系的讨论）
> * `"Collaboration on China and East Asia Research"`（中国与东亚研究合作）
>
> **【`CozyLarch` 伪造发件人显示名称原话】**
> * `"Microsoft Invitations on behalf of US Department of State <invites@microsoft.com>"`（微软代表美国国务院发送的邀请 `<invites@microsoft.com>`；实际报头插入了零宽字符及全角符号 `\udb40\udc30`、`\u200b`、`\u180e`、`\u3000`、`\u061c` 与 `＜＠＞` 进行混淆，真实发件地址位于字段末尾的 Gmail 账号）
>
> **【原文转述话术】**
> * 冒充乌克兰国防部官员在 Signal 上联系受害者，要求对方改用 Element 加入指定聊天服务器，并在 Element 实时聊天中告知受害者需要点击随后发送邮件中的链接才能进入安全聊天室。
> * 冒充欧洲议会外交事务委员会成员发送个性化邮件，请求举行 Microsoft Teams 会议讨论特朗普对美欧关系的影响或中欧关系、中国外交政策等议题。

#### 阶段 2：投递微软官方域名或动态生成设备码的会议/聊天室邀请

* **行为序列与强迫交互**：
  1. **案例 A（`UTA0304`）**：在 Element 实时对话中确认受害者处于在线等待状态后，攻击者立即向其发送一封伪装成乌克兰国防部官员发出的 **Element 聊天室邀请邮件**。邮件正文呈现 `"Welcome to Element"`、`"Join the chatroom"` 与聊天室 ID，但邮件中的所有超链接均直接指向微软官方设备码登录页 `https://login.microsoftonline.com/common/oauth2/deviceauth`。
  2. **案例 B（`CozyLarch / APT29`）**：向目标发送两类主题的伪造微软邀请邮件：
     * **外部租户协作邀请**：伪装为邀请目标以外部用户身份访问美国国务院 M365 租户内的应用与数据，内附一次性设备码及 `"Accept invitation"` 按钮，链接指向微软主站跳转地址 `https://www.microsoft.com/devicelogin`（自动跳转至 `deviceauth`）。
     * **Teams 群聊邀请**：伪装为加入名为 `"Measuring Influence Operations"` 的 Microsoft Teams 聊天（界面显示已有 37 名其他成员），内附设备码及 `"Sign in to Microsoft Teams"` 按钮，同样指向 `https://www.microsoft.com/devicelogin`。
  3. **案例 C（`UTA0307`）**：在受害者回复并同意参加 Teams 会议后，攻击者发送主题为 `"Join Teams meeting"` 的伪造会议邀请邮件，其中的 `"Join the meeting now"` 链接指向攻击者托管在 Cloudflare Pages 的钓鱼中转页 `connect-71q.pages[.]dev`。目标每次访问该页面时，页面都会向微软后端**动态生成一个全新的有效设备码**（彻底规避了设备码仅 15 分钟有效的过期限制），并将其伪装为进入 Teams 会议前的“微软官方安全检查页”，要求用户复制页面显示的设备码并在下一步输入以完成安全验证。
* **真实诱骗原话 / 界面文案**：

> **【`UTA0304` Element 钓鱼邀请邮件界面文案】**
> * `"Welcome to Element"`（欢迎使用 Element）
> * `"Join the chatroom"`（加入聊天室）
> * `"Chatroom : MatrixServer"`（聊天室：MatrixServer）
> * `"For organizers: Chatroom options"`（组织者选项：聊天室设置）
>
> **【`CozyLarch` 钓鱼邮件主题与按钮文案】**
> * `"Measuring Influence Operations"`（“影响力行动评估”——伪造 Teams 群聊名称，显示已有 37 名其他成员在群内）
> * `"Accept invitation"`（接受邀请）
> * `"Sign in to Microsoft Teams"`（登录 Microsoft Teams）
>
> **【`UTA0307` Teams 会议钓鱼邮件与中转页文案】**
> * `"Join Teams meeting"`（加入 Teams 会议——邮件主题）
> * `"Join the meeting now"`（立即加入会议——邮件正文超链接）
> * `"Next"`（下一步——钓鱼中转页按钮）
>
> **【原文转述话术】**
> * `UTA0307` 控制的 `connect-71q.pages[.]dev` 落地页伪装为加入 Microsoft Teams 会议前的微软官方插页式页面，声称受害者必须复制页面给出的代码并在下一页输入以通过安全检查。

![阶段 2 实景（报告原图）：UTA0304 伪造的 Element 安全聊天室邀请邮件界面，所有链接实际指向微软官方 Device Code 登录页](../../assets/report_screenshots/p1_perm/www-volexity-com-6719fbca69_c412c57e.png)

#### 阶段 3：诱导在微软官方设备码页面输入验证码并批准 MFA 授权

* **行为序列与强迫交互**：
  1. 受害者点击邮件链接（或在 `UTA0307` 的中转页点击 `"Next"`）后，浏览器在当前页或新标签页打开**微软真实官方域名**下的设备码认证对话框（`https://login.microsoftonline.com/common/oauth2/deviceauth`）。由于链接属于真实微软域名，邮件安全网关与终端用户均难以凭 URL 识别异常。
  2. 受害者在该官方界面中输入攻击者提供的设备码（在 `UTA0304` 案中还包含在 15 分钟窗口内于实时聊天引导下快速完成登录并批准了一次正常的多因素认证 MFA 提示）。
  3. 针对 `UTA0307` 案，就在受害者于新标签页完成授权的同时，原钓鱼中转页在后台持续轮询 `rosejob[.]com` 监听授权结果；一旦检测到认证成功，页面立即将受害者重定向至一个**真实的 Microsoft Teams 会议链接**以消除疑心（攻击者本人从未加入该会议）。
* **真实诱骗原话 / 界面文案**：

> **【微软官方 Device Code 认证页真实界面文案（被攻击者借壳利用）】**
> * `"Enter code to allow access"`（输入代码以允许访问）
> * `"Once you enter the code displayed on your app or device, it will have access to your account."`（一旦您输入应用或设备上显示的代码，该应用或设备即可访问您的账户。）
> * `"Do not enter codes from sources you don't trust."`（请勿输入来自不信任来源的代码。）
> * `"Code"` / `"Next"`（代码输入框 / 下一步按钮）

![阶段 3 实景（报告原图）：微软官方设备码授权界面（login.microsoftonline.com/common/oauth2/deviceauth），受害者在此输入攻击者提供的设备码并完成 MFA 确认](../../assets/report_screenshots/p1_perm/www-volexity-com-6719fbca69_5001a8e1.png)

#### 阶段 4：获取持久 OAuth 令牌、绑定制控 MFA 并批量窃取云端文档

* **行为序列与强迫交互**：
  1. 受害者在官方页面完成授权后，攻击者后端即获得与合法应用（Microsoft Office 或 Microsoft Teams）绑定的长期 OAuth 访问令牌与刷新令牌，无需知晓受害者密码且直接绕过当次 MFA 拦截。
  2. 在 `UTA0304` 案中，攻击者通过 VPS 与 Tor 出口节点 IP 登录受害者 M365 账号，并使用基于 Python 的自动化脚本（`User-Agent: python-requests/2.25.1`）在短时间内从受害者 OneDrive 批量高速下载大量文件。
  3. 在 `UTA0307` 案中，攻击者除利用偷渡令牌外，还在受陷账号下**新增绑定了由其自己控制的 MFA 认证器应用**以满足后续登录策略要求，随后全部通过 **Mullvad VPN** 出口节点接入并实施文件窃取（M365 审计日志记录到大量 `FileDownloaded` 操作）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **发件人报头混合 Unicode 字符混淆（`CozyLarch`）**：在电子邮件 `From:` 字段显示名中嵌入零宽空格、不可见格式控制符（如 UTF-16 代理对 `\udb40\udc30` 标签字符、`\u200b`、`\u180e`、`\u3000`、`\u061c`）以及全角标点 `＜`、`＠`、`＞`，使收件客户端视觉呈现接近官方发件人，规避人工与简单字符串规则匹配：
  ```text
  \"Mic\udb40\udc30\udb40\udc30\udb40\udc30\u200br\udb40\udc30\udb40\udc30o\udb40\udc30\udb40\udc30soft Invitations on behal f of US Dep\udb40\udc30\udb40\udc30\udb40\udc30artme\udb40\udc30\udb40\udc30\udb40\udc30nt of St\udb40\udc30\udb40\udc30\udb40\udc30 ate \uff1cinvites\uff20mic\udb40\udc30\udb40\udc30\udb40\udc30\u200br\udb40\udc30\udb40\udc30o\udb40\udc30\udb40\udc30soft.co m\uff1e...\" <[actual_gmail_address]>
  ```
* **动态设备码生成与后台状态轮询对抗（`UTA0307`）**：针对标准 OAuth Device Code 仅 15 分钟有效期的缺陷，钓鱼页 `connect-71q.pages[.]dev` 在用户访问时按需实时申请新设备码，并由前端后台持续轮询 `rosejob[.]com`；一旦检测授权完成即自动重定向至真实 Microsoft Teams 会议地址。
* **Microsoft Entra ID 登录日志与审计取证特征**：虽然攻击者在日志中伪装为合法应用登录，但初始认证及令牌刷新阶段在 Entra ID 登录日志 JSON 中仍会留下协议特征字段与特定应用 ID：
  ```json
  {
    "authenticationProtocol": "deviceCode",
    "originalTransferMethod": "deviceCodeFlow",
    "appDisplayName": "Microsoft Teams",
    "appId": "1fec8e78-bce4-4aaf-ab1b-5451cc387264"
  }
  ```
  * 自动化窃密请求特征（`UTA0304`）：`User-Agent: python-requests/2.25.1`（经 VPS / Tor IP 访问 OneDrive）；M365 审计日志记录 `FileDownloaded` 事件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Volexity: Multiple Russian Threat Actors Targeting Microsoft Device Code Authentication](https://www.volexity.com/blog/2025/02/13/multiple-russian-threat-actors-targeting-microsoft-device-code-authentication)
