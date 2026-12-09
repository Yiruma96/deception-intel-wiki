# [APT] Storm-2372借Teams邀请诱骗微软设备码页面授权接管账号

* **攻击类型**：APT 身份令牌钓鱼攻击（OAuth 设备码认证流劫持 / 合法授权页面社会工程诱骗）
* **活跃时间与地区**：自 2024 年 8 月起持续活跃（微软于 2025 年 2 月 13 日公开披露，2 月 14 日监测到其转向滥用 Microsoft Authentication Broker 客户端 ID，2026 年 7 月 31 日更新归因将其定性为 Midnight Blizzard 初始访问子集群） · 欧洲、北美、非洲及中东多地 · 重点针对政府机构、非政府组织（NGO）、IT 服务与科技、国防、电信、医疗、高等教育及能源/油气行业（原文未披露具体受害人数量或经济损失）
* **涉事软件与样本**：
  * **威胁行为体**：Storm-2372（微软研判其活动符合俄罗斯国家利益，2026 年 7 月更新归因认定其为 Midnight Blizzard 初始访问行动子集群）
  * **仿冒与诱导载体**：WhatsApp、Signal、Microsoft Teams（假冒知名人士建立信任后通过邮件发送高仿 Teams 会议邀请或加密聊天邀请）
  * **滥用官方页面与技术接口**：合法微软设备码认证页（`microsoft.com/devicelogin`、`login.microsoftonline.com/common/oauth2/deviceauth`）、Microsoft Authentication Broker 客户端 ID、Microsoft Entra ID 设备注册服务（Device Registration Service）、Microsoft Graph API
  * **匿名化基础设施**：使用与目标所在地域相匹配的代理节点（regionally appropriate proxies）隐藏异常登录源 IP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方即时通讯假冒熟人/知名人士建立信任

* **行为序列与强迫交互**：
  1. Storm-2372 首先在 WhatsApp、Signal 或 Microsoft Teams 等第三方即时通讯平台上主动接触目标。
  2. 攻击者冒充与目标行业或圈层相关的知名人士（prominent person），通过前期对话逐步建立信任与互动关系（rapport）。
* **真实诱骗原话 / 界面文案**：
  * **【原文转述话术】**：微软披露该组织在 Signal 等通讯软件中伪装成与受害者相关的知名人士进行寒暄并建立信任，随后预告将发送线上活动或会议邀请（报告原文附有 Signal 聊天截图，未在正文中转录具体英文原句）。

#### 阶段 2：投递高仿 Teams 会议邀请与预生成设备码

* **行为序列与强迫交互**：
  1. 攻击者向微软身份服务发起合法的 OAuth 2.0 设备代码流（Device Code Authentication Flow）请求，获取一组由服务生成的设备代码。
  2. 随后攻击者通过电子邮件向目标发送高度仿冒 Microsoft Teams 线上会议或安全聊天体验的钓鱼邀请，将自身持有的设备代码直接伪装成该场虚假 Teams 会议的“会议 ID / 接入验证码”。
* **真实诱骗原话 / 界面文案**：
  * **【原文转述话术】**：微软报告指出，钓鱼邮件伪装成 Microsoft Teams 会议邀请发送至目标邮箱；目标点击会议邀请后，页面提示其使用攻击者生成的设备码完成身份验证，且该设备码在伪造邀请中被直接包装为虚假 Teams 会议的 ID。

#### 阶段 3：诱导目标在微软官方设备码页面输入代码并批准授权

* **行为序列与强迫交互**：
  1. 目标点击钓鱼邮件中的引导链接后，跳转到**真实合法的**微软官方设备码登录网页（如 `microsoft.com/devicelogin` 或 `login.microsoftonline.com/common/oauth2/deviceauth`），该页面本身无任何微软代码漏洞。
  2. 受害者在官方页面中输入攻击者提供的“会议代码”，并按正常登录流程输入自己的企业账号、密码以及完成多因素认证（MFA）。
  3. 尽管微软自 2021 年起已在认证交互中要求用户确认（“Cancel”或“Continue”）是否正在登录预期应用，但处于真实会议预期下的受害者仍完成确认授权，从而把与该设备码绑定的会话授权授予了攻击者所持有的客户端。
* **真实诱骗原话 / 界面文案**：
  * **【官方认证页确认按钮文案】**：`"Cancel"`（取消） / `"Continue"`（继续）——微软指出官方交互提示会要求用户点击确认是否登录目标应用。

![阶段 3 实景（报告原图）：OAuth 设备码钓鱼 6 步完整攻击链示意（攻击者申码→诱导输码→受害者输入凭据与 MFA→攻击者回收令牌）](../../assets/report_screenshots/p1_perm/www-microsoft-com-69f951f20f_f41b492d.png)

#### 阶段 4：令牌接管、设备注册提权（PRT）与 Graph API 邮件窃取

* **行为序列与强迫交互**：
  1. 受害者完成认证后，一直在后台轮询的攻击者立即回收有效访问令牌（Access Token）与刷新令牌（Refresh Token），全程无需知晓受害者密码即可绕过常规密码与 MFA 拦截接管账户。
  2. **2025 年 2 月 14 日升级手法**：微软监测到 Storm-2372 迅速切换为在设备码流程中使用 Microsoft Authentication Broker 的特定客户端 ID，藉此拿到的刷新令牌向设备注册服务请求新令牌，直接将攻击者控制的恶意设备注册进目标组织的 Microsoft Entra ID，进而获取主刷新令牌（Primary Refresh Token, PRT）实现对组织资源的持久化访问。
  3. 攻击者使用与受害者地域相符的代理 IP 登录隐藏异常，并通过 Microsoft Graph API 在受害者邮箱中按关键词检索敏感邮件（检索词包括 `username`、`password`、`admin`、`teamviewer`、`anydesk`、`credentials`、`secret`、`ministry`、`gov`）并批量外传。
  4. 同时，攻击者利用已被接管的内部邮箱向组织内其他同事发送带有新设备码链接的钓鱼邮件，实现组织内部横向扩散。
* **真实诱骗原话 / 界面文案**：原文未披露横向传播钓鱼邮件的具体正文原话。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: Storm-2372 conducts device code phishing campaign](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign)
