# [APT] Storm-2372（Midnight Blizzard）微软OAuth Device Code设备码钓鱼

* **攻击类型**：OAuth 2.0 设备代码流（Device Code Flow）社工钓鱼 / 诱导访问官方身份认证端点并完成 MFA，进而窃取 Access Token、Refresh Token 与 Primary Refresh Token（PRT）
* **活跃时间与地区**：2024 年 8 月起持续活跃至 2025 年 2 月 13 日微软公开披露（2025 年 2 月 14 日观测到切换 Client ID 升级 PRT 持久化；2026 年 7 月 31 日微软更新归因，正式确认 Storm-2372 为 Midnight Blizzard 初始访问子集群） · 波及欧洲、北美、非洲和中东地区的政府机构、NGO、IT 服务与技术、国防、电信、医疗健康、高等教育及能源/油气行业 · 原文未公布具体受感染组织或用户总数
* **涉事软件与样本**：
  * **关联威胁组织**：Storm-2372（2026 年 7 月 31 日微软归因确认其为俄方 **Midnight Blizzard** 的初始访问行动子集群）
  * **仿冒与接触平台**：WhatsApp、Signal、Microsoft Teams（前置沟通与会议诱饵伪装）
  * **滥用的官方身份端点与组件**：微软官方设备码登录页 `microsoft.com/devicelogin`、`login.microsoftonline.com/common/oauth2/deviceauth`；Microsoft Entra ID 设备注册服务（Device Registration Service）；Microsoft Graph API；**Microsoft Authentication Broker**（2025 年 2 月 14 日起刻意改用该官方客户端 ID 发起设备码请求）
  * **攻击基础设施与窃取凭据类型**：与目标地理位置匹配的区域代理服务器（Regionally Appropriate Proxies）；Access Token、Refresh Token、Primary Refresh Token（PRT）
  * **邮箱关键词搜刮清单**：`username`、`password`、`admin`、`teamviewer`、`anydesk`、`credentials`、`secret`、`ministry`、`gov`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方加密通讯冒充名人破冰建信

* **行为序列与强迫交互**：
  1. **高可信身份选型**：Storm-2372 针对政府、外交、国防及能源等行业目标开展背景梳理，挑选与目标领域高度相关的知名人士或权威人物作为冒充对象。
  2. **跨平台 IM 提前套近乎**：未直接向目标企业邮箱投递钓鱼信，而是先在 WhatsApp、Signal 或 Microsoft Teams 等第三方即时通讯软件上联系目标，以假冒名人身份进行自然对话、寒暄交流并建立长期融洽关系，预告即将召开的线上活动或工作会议。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（IM 前置破冰阶段）】**
> * 攻击者在 Signal、WhatsApp 或 Microsoft Teams 上冒充与目标研究或业务领域相关的知名人士主动发信寒暄，在多轮互动中降低戒心并建立信任，以此为由预告并铺垫后续通过邮件发送的线上会议或活动邀请。

#### 阶段 2：实时申请 OAuth 设备码并伪装「会议 ID」投递假 Teams 邀请

* **行为序列与强迫交互**：
  1. **后台申领官方设备码**：攻击者在本地向微软身份服务发起一次合法的 OAuth 2.0 Device Code 授权请求（该机制原本用于智能电视、命令行工具等无浏览器输入受限设备的跨终端登录）；自 2025 年 2 月 14 日起，攻击者将请求参数中的 Client ID 刻意切换为 **Microsoft Authentication Broker** 的特定客户端标识，以便后续获得注册设备所需权限。
  2. **构造假 Teams 会议邀请邮件**：拿到身份服务返回的短期有效字母数字代码后，Storm-2372 向受害者发送一封伪装成 Microsoft Teams 会议或线上活动通知的钓鱼邮件，将该实时申请的 OAuth 设备码直接写为加入会议所需的「会议 ID」，并附带登录引导链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（假 Microsoft Teams 会议邀请邮件）】**
> * 邮件外观高度仿冒 Microsoft Teams 会议或线上活动邀请，诱导目标点击内附的参会认证链接，并在随后打开的登录页中输入邮件内标注为“会议 ID”的字母数字代码以加入线上会议。

#### 阶段 3：诱导用户在微软官方页面输入代码并亲自通过 MFA

* **行为序列与强迫交互**：
  1. **落入绝对合法的微软官方域名**：受害者点击邮件入口后，打开的是微软真实官方设备码认证界面（`microsoft.com/devicelogin` 或 `login.microsoftonline.com/common/oauth2/deviceauth`），无任何高仿域名的浏览器告警或视觉破绽，极易骗过用户与安全网关 URL 检查。
  2. **亲手完成账密与 MFA 强认证**：受害者在官方输入栏中填入邮件里提供的所谓“会议 ID”（实为攻击者申请的 Device Code），随后在官方页面中完成自己的账号、密码输入以及多因素认证（MFA）审批（即使目标启用了传统或推送式 MFA 也会被正常通过），且在页面交互确认时点击继续，授权该设备码请求生效。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（官方页面交互引导）】**
> * 受害者在合法的 `microsoft.com/devicelogin` 设备码认证页上，按照假 Teams 会议邀请邮件的指引，将充当“会议 ID”的设备码输入认证框并完成后续登录与 MFA 验证。

![阶段 3 实景（报告原图）：Storm-2372 滥用 OAuth Device Code 认证流的 6 步完整攻击循环（①攻击者请求设备码 → ②服务返回代码 → ③伪装发送给受害者 → ④受害者在合法页面输入代码、账密与 MFA → ⑤服务生成访问令牌 → ⑥攻击者回收令牌接管会话）](../../assets/report_screenshots/p2_cred/www-microsoft-com-69f951f20f_f41b492d.png)

#### 阶段 4：回收令牌、注册恶意设备获取 PRT 与 Graph API 横向窃密

* **行为序列与强迫交互**：
  1. **无密码接管与区域代理掩护**：受害者在官方页面完成认证后，身份服务直接向发起该设备码请求的攻击者终端下发合法的 **Access Token** 与 **Refresh Token**；攻击者在整个认证周期内无需知晓用户密码即可长期维持有效会话，并配合目标所在地理区域的本地代理服务器发起访问，以降低异常 IP 告警风险。
  2. **注册受控设备并获取 PRT（2025-02-14 升级手法）**：利用以 **Microsoft Authentication Broker** Client ID 换取的 Refresh Token，Storm-2372 进一步向微软设备注册服务（Device Registration Service）申请令牌，将一台攻击者控制的设备直接注册入受害者组织的 **Microsoft Entra ID**，进而结合设备身份与同一 Refresh Token 换取具备持久化与广泛资源访问权限的 **Primary Refresh Token（PRT）**。
  3. **Graph API 关键词搜刮与组织内横向移动**：攻击者通过已注册设备与有效会话调用 Microsoft Graph API 检索受害者邮箱，精准搜索包含 `username`、`password`、`admin`、`teamviewer`、`anydesk`、`credentials`、`secret`、`ministry`、`gov` 等高敏感关键词的邮件并批量外传；同时直接操控受害者真实企业邮箱向同一组织内部的其他同事发送附带设备码认证链接的新钓鱼邮件，在内部网络快速横向扩散。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Storm-2372 conducts device code phishing campaign - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign)
