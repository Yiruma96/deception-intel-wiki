# [事件] ConsentFix：纯浏览器内伪造本地重定向失败窃取 OAuth 授权码

* **攻击类型**：ClickFix命令诱导（纯浏览器与身份层变种 / OAuth 授权码劫持）
* **活跃时间与地区**：2025.12–2026 · 全球（跨平台桌面浏览器，重点针对 Microsoft 365 / Microsoft Entra ID / Azure 企业云账户）
* **涉事软件与样本**：ConsentFix（又名 Auth Code Fix，免终端命令执行、免二进制落地的纯浏览器原生 ClickFix 变种）；滥用微软第一方应用 **Microsoft Azure CLI**（固定 `client_id=04b07795-8ddb-461a-bbee-02f9e1bf7b46`，关联资源 `Windows Azure Active Directory` `00000002-0000-0000-c000-000000000000` 及 `Microsoft Intune Checkin`）；末段载荷投递域名 `trustpointassurance[.]com`、`fastwaycheck[.]com`、`previewcentral[.]com`；攻击者非交互式登录回源 IP `12.75.216.90`、`182.3.36.223`、`12.75.116.137`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Google 搜索水坑与伪造 Turnstile 条件筛选）

* **行为序列与强迫交互**：
  1. 攻击者批量入侵具有高域名信誉的正规网站并植入恶意载荷，或借助恶意广告（Malvertising）及定制建站页面实施 Google 搜索水坑（Watering Hole）引流；受害者通过日常搜索引擎检索访问相关网页，从而完全绕过企业邮件网关的反钓鱼检测（Push Security 监测显示其拦截的 ClickFix 攻击中约五分之四通过 Google 搜索投递）。
  2. 网页加载后，攻击者在页面中注入伪造的 Cloudflare Turnstile 人机验证组件（页面样式亦复用过此前 ClickFix 活动中的嵌入式视频播放器伪装），要求访客先输入电子邮箱地址方可继续访问。
  3. 该邮箱输入环节实质上是**条件加载（Conditional Loading）**与目标筛选门控：若访客输入个人邮箱（如 `@hotmail.com`）或不在攻击者目标名单内的域名，页面将提示改用工作/学校邮箱，或直接将访客跳回原始正常网页；同时所有关联站点在后端共享**同步 IP 封锁（Synchronized IP Blocking）**机制——一旦某一 IP 完成检测或未通过筛选，该 IP 后续再访问活动关联的任何网站均不再触发钓鱼载荷，以阻断安全机器人与分析人员复现取证。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Cloudflare Turnstile 邮箱门控界面原话】**
> * `"Verify you are human by completing the action below."`（请完成以下操作以验证您是人类。）
> * `"Enter a valid email address"`（请输入有效的电子邮箱地址）
> * `"You can't use a personal account. Use your work or school account instead."`（您不能使用个人账户。请改用您的工作或学校账户。）
> * 按钮文案：`"Verify"`（验证）

![阶段 1 实景（报告原图）：伪造 Cloudflare Turnstile 提示输入企业/学校邮箱的门控筛选界面](../assets/report_screenshots/p4_cf/pushsecurity-com-045c5b09ba_0d32b553.png)

#### 阶段 2：诱导跳转真实微软官方 OAuth 授权页

* **行为序列与强迫交互**：
  1. 当受害者输入符合目标域名清单的企业或学校邮箱并通过后端会话/IP 校验后，钓鱼站点动态下发下一阶段 JavaScript 模块并加载“进一步身份核验”指引界面。
  2. 页面诱导受害者点击 `"Sign In"` 按钮；点击后会在新标签页中打开**完全合法的微软官方 OAuth 2.0 授权 URL**（`https://login.microsoftonline.com/common/oauth2/v2.0/authorize`），并自动携带受害者邮箱信息。
  3. 该官方授权链接中的 `client_id` 指向微软第一方原生应用 **Microsoft Azure CLI**（`04b07795-8ddb-461a-bbee-02f9e1bf7b46`），且将回调地址 `redirect_uri` 设为本地回环地址 `[http://localhost:8400](http://localhost:8400)`（或 `http://localhost:<port>`）。
  4. 若受害者浏览器中已存在有效的 Microsoft 365 登录会话，甚至无需再次输入密码或完成新的多因素认证（MFA）/通行密钥（Passkey）挑战，仅需在账号下拉列表中点选对应账户即可通过认证；若未登录，则直接在官方页面完成正常登录。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼验证按钮原话】**
> * 按钮文案：`"Sign In"`（登录）
>
> **【原文转述话术】**
> * 报告指出，输入经核准的企业邮箱后，页面加载进一步核验步骤，要求受害者点击 `"Sign In"` 按钮并从下拉框选择或登录对应的微软账户，将其包装为继续访问目标网页前的常规账户验证流程。

#### 阶段 3：端内强迫交互（利用预期 localhost 报错页诱导回传授权码 URL）

* **行为序列与强迫交互**：
  1. 受害者在微软官方页面完成账户选择或登录后，Microsoft 身份平台依据请求参数生成一次性 OAuth `authorization code`，并将浏览器重定向至 `[http://localhost:8400/?code=](http://localhost:8400/?code=)...`。
  2. 由于受害者本机并未运行监听 `8400` 端口的 Azure CLI 本地服务，浏览器必然加载失败并显示「无法访问此网站 / 连接失败」页面，而包含完整授权码的回调 URL 仍保留在浏览器地址栏中。
  3. 原钓鱼页面将该**预期中的本地重定向失败**包装为正常验证环节的最后一步，通过分步图文指引强迫要求受害者将失败标签页地址栏中的完整 `localhost` URL **复制并粘贴**（或直接拖拽）回原钓鱼页面的输入框中。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告披露，钓鱼页面将本地回环地址重定向失败页面包装为验证流程中的正常提示，指示受害者将加载失败页面地址栏中的完整 URL 复制粘贴（或拖拽）回原钓鱼网页输入框，以完成所谓的身份核验。

#### 阶段 4：令牌换取与云端窃密收割

* **行为序列与强迫交互**：
  1. 攻击者从受害者粘贴回传的 `localhost` URL 中解析出 OAuth `authorization code`。由于桌面/原生应用（如 Azure CLI）在 OAuth 2.0 授权码流中无法安全保存 `client_secret`，身份提供商允许仅凭该 `authorization code` 直接向 `/oauth2/v2.0/token` 端点换取 `access_token` 与 `refresh_token`，无需提供应用密钥。
  2. 由于 Azure CLI 属于微软第一方应用，在所有 Microsoft Entra ID 租户中默认受隐式信任，不仅可免管理员审批请求高危权限（包括遗留或内部 Graph 作用域、Office/Entra 管理功能），还无法通过常规第三方应用同意限制策略加以禁用或删除。
  3. 攻击者随后从自身基础设施（如美国及印度尼西亚 IP）发起非交互式登录，利用窃取的令牌调用 Microsoft Graph API（如访问 `Windows Azure Active Directory` 与 `Microsoft Intune Checkin` 资源），持续窃取受害者 Teams 聊天记录、SharePoint/OneDrive 文件、Exchange 邮箱数据及 Entra AD 枚举信息，并可借被控邮箱向关联企业或客户发送二次钓鱼载荷；全过程完全滞留于浏览器与云身份层，不在终端执行任何命令行或二进制文件，规避传统 EDR 进程告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：微软身份平台 OAuth 2.0 授权码流与令牌换取机制示意图](../assets/report_screenshots/p4_cf/pushsecurity-com-045c5b09ba_a616d5fa.png)

---

### 真实样本静态逆向与代码对抗特征

* **恶意构建的官方 OAuth 2.0 授权请求 URL 结构**（Trend Micro JP 还原之典型 ConsentFix 诱导参数）：
```text
https://login.microsoftonline.com/common/oauth2/v2.0/authorize
?client_id=04b07795-8ddb-461a-bbee-02f9e1bf7b46
&response_type=code
&redirect_uri=hxxp://localhost:<port>
&response_mode=query
&scope=openid%20profile%20offline_access%20https://graph.microsoft.com//.default
&state=12345
```
* **反分析与条件投递机制**：
  * **双层筛选与隐藏载荷**：后端依据访客源 IP、会话唯一标识符及输入邮箱所属企业域名白名单校验；仅在全部条件满足时才下发后续核心 JavaScript 模块，否则完全不加载 Turnstile 组件或静默跳回被入侵宿主正常页面。
  * **跨站同步 IP 封锁**：参与同一活动的各钓鱼站点共享 IP 状态库，同一 IP 触发一次后即被全局标记失效，使 URL 沙箱扫描与事后复访取证仅能看到正常网站。
* **身份与云端遥测差异特征**：
  * **合法登录与攻击利用的资源字段差异**：实验室与真实事件对比显示，使用 PowerShell CLI 正常调用 Azure CLI 时登录日志中的 Resource 为 `Azure Resource Manager`；而 ConsentFix 钓鱼套件交互式登录记录中 `Application ID` 为 `04b07795-8ddb-461a-bbee-02f9e1bf7b46`（Microsoft Azure CLI），`Resource ID` 为 `00000002-0000-0000-c000-000000000000`（`Windows Azure Active Directory`），且其源 IP 为受害者本人浏览器真实 IP。
  * **非交互式接管日志**：攻击者换取令牌后立刻从异地基础设施（观测到美国与印度尼西亚 IP `12.75.216.90`、`182.3.36.223`、`12.75.116.137`）发起非交互式登录，访问 `Windows Azure Active Directory` 与 `Microsoft Intune Checkin` 等资源，并常滥用旧版作用域，需依赖 `AADGraphActivityLogs` 捕获 AD 枚举异常。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Push Security: ConsentFix — Browser-Native ClickFix Hijacks OAuth Grants (2025-12-11)](https://pushsecurity.com/blog/consentfix)
  * [Trend Micro JP: Consent Phishing 与 ConsentFix 机制拆解与防御对策 (2026-03-11)](https://www.trendmicro.com/ja_jp/jp-security/26/c/expertview-20260311-01.html)
  * [ThreatLocker: What Is a ConsentFix Attack and How Does It Differ from ClickFix? (2026-11-17)](https://www.threatlocker.com/blog/what-is-a-consentfix-attack-and-how-does-it-differ-from-clickfix)
  * [NTT Data: FY2025 Q3 全球安全动向季报 — ClickFix / FileFix / JackFix / ConsentFix / GlitchFix 演进谱系](https://www.nttdata.com/jp/ja/-/media/nttdatajapan/files/services/security/nttdata_fy2025_3q_securityreport.pdf)
