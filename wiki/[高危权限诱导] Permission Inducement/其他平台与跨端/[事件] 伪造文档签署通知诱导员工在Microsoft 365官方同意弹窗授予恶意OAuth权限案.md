# [事件] 伪造文档签署通知诱导员工在Microsoft 365官方同意弹窗授予恶意OAuth权限案

* **攻击类型**：高危权限诱导 · 恶意 OAuth 授权同意钓鱼（Consent Phishing / Illicit Consent Grants）与云令牌持久化劫持
* **活跃时间与地区**：2020 年 10 月至 2021 年 7 月持续攀升（Microsoft Security 披露），并在 2026 年演进结合 PhaaS 模板与大语言模型生成页面加速扩散（Unit 42 于 2026 年 10 月披露） · 全球使用 Microsoft 365、Google Workspace 等云办公平台的企业员工 · Microsoft Defender for Office 365 监测显示 2020 年 10 月至 2021 年 6 月含 OAuth 请求链接的钓鱼邮件呈明显上升趋势；Unit 42 援引大规模研究指出 18.53% 的 OAuth 站点会申请超出基础资料与邮箱的额外权限
* **涉事软件与样本**：
  * 仿冒第三方云应用命名：伪装企业效率组件名（如 `"Enable4Calc"`、`"SettingsEnabler"`、`"Settings4Enabler"`）及模糊通用名（如 `"Privacy Policy Extension"`、`"Security App"`），以及高仿受信品牌或文档共享平台的恶意注册应用
  * 滥用官方身份端点与恶意回调特征：滥用真实身份提供商授权域名（如 `login.microsoftonline.com`、`login.windows.net` 及设备登录页 `microsoft[.]com/devicelogin`），将 `redirect_uri` 指向非常见顶级域（如 `.uno`、`.host`、`.site`、`.tech`、`.website`、`.space`、`.online`）及攻击者托管域名（Unit 42 另在设备码活动中观测到 `sieprevencion[.]cl`）
  * 滥用高危能力：OAuth 2.0 第三方应用委派授权（邮箱读取、邮件转发规则修改、云端文件、通讯录及个人资料 API 访问权限），以及设备授权流/授权码流持久刷新令牌（Refresh Token）权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：注册伪装办公应用并投递紧急文档签署钓鱼邮件

* **行为序列与强迫交互**：
  1. 攻击者预先在主流云身份平台注册受控第三方 OAuth 应用，采用类似常规商业办公插件的名称（如 `"Enable4Calc"`、`"SettingsEnabler"`、`"Settings4Enabler"`）或模糊名称（如 `"Privacy Policy Extension"`、`"Security App"`），亦或直接冒用受信品牌作为显示名称，并将回调地址（`redirect_uri`）指向攻击者服务器。
  2. 攻击者冒充商业增长咨询或文档协作服务，向企业员工定向发送个性化鱼叉邮件，制造必须立即审阅并签署商业文档的紧迫感，在正文中嵌入指向真实 `login.microsoftonline.com` 的 `"Review Doc(s) & Sign"` OAuth 授权链接。
  3. 近年来攻击链进一步借助钓鱼即服务（PhaaS）模块化文档共享模板与 LLM 生成高拟真本地化文案，消除语法破绽并规避常规钓鱼过滤。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件核心诱导按钮与伪装应用名（Microsoft Security）】**
> * 邮件按钮文案：`"Review Doc(s) & Sign"`（审阅并签署文档）
> * 伪装第三方应用名：`"Enable4Calc"` / `"SettingsEnabler"` / `"Settings4Enabler"` / `"Privacy Policy Extension"` / `"Security App"`
>
> **【原文转述话术】**
> * 钓鱼邮件冒充商业增长解决方案公司，结合收件人或其所在组织的定制信息，紧急催促员工审阅并签署一份商业文档（Microsoft Security 报告转述）。

![阶段 1 实景（报告原图）：Microsoft Defender for Office 365 统计的 2020 年 10 月至 2021 年 6 月含 OAuth 请求链接的钓鱼邮件数量上升趋势](../../assets/report_screenshots/p1_perm/www-microsoft-com-bcc6a72766_db5f7a56.png)

#### 阶段 2：跳转真实微软官方登录页完成认证与 MFA 校验

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的 `"Review Doc(s) & Sign"` 链接后，浏览器地址栏呈现真实的微软官方身份域名（`login.microsoftonline.com`），与传统假冒登录页截然不同，令具备安全意识的员工亦难以生疑。
  2. 受害者在官方页面正常输入账号密码并完成多因素认证（MFA），整个登录环节完全合法，不触发异常凭据窃取告警。
  3. 在同类 OAuth 衍生变体中，攻击者亦采用设备码授权（诱骗受害者在真实 `microsoft[.]com/devicelogin` 输入攻击者发起的设备码）或借由配置异常触发身份提供商静默重定向至钓鱼落地页。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露登录阶段除官方认证页面外的额外施害方话术。

#### 阶段 3：在官方「请求权限」同意弹窗诱导点击接受授权

* **行为序列与强迫交互**：
  1. 身份认证通过后，官方身份平台直接弹出真实的 `"Permissions requested"`（请求权限）授权同意框，列出该第三方恶意应用申请的邮箱、文件、联系人等高危访问范围。
  2. 由于界面由微软等合法云服务商原生渲染，且应用显示名为注册时自由填写的伪装名称（不含明确欺诈提示），急于查看文档的受害者习惯性点击 `"accept"`（接受）或 `"allow"`（允许）甚至直接回车确认，正式完成对恶意应用的授权委派。
* **真实诱骗原话 / 界面文案**：

> **【官方 OAuth 同意弹窗标题与确认按钮】**
> * 弹窗标题：`"Permissions requested"`（请求权限）
> * 诱导点击按钮：`"accept"`（接受） / `"allow"`（允许）

#### 阶段 4：换取持久化访问与刷新令牌，绕过密码重置静默窃密

* **行为序列与强迫交互**：
  1. 受害者同意授权后，身份平台将授权码回调至攻击者控制的 `redirect_uri`，恶意应用随即在后台兑换访问令牌（Access Token）与刷新令牌（Refresh Token）。
  2. 攻击者全程无需获知用户明文密码，即可代表受害者直接调用云端 API 持续读取企业邮件、篡改邮件转发规则、窃取云盘文档、通讯录及组织架构信息，并利用内网侦察横向扩散。
  3. 由于 OAuth 令牌独立于用户密码且签发于 MFA 校验之后，即使企业后续强制受害者重置密码或重新绑定 MFA，只要恶意应用授权未被显式吊销，刷新令牌仍可在数天至数月内持续静默续签访问权限。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **协议层授权绕过机制**：攻击切入「认证后、授权时」的协议信任缝隙，用户完成真实身份提供商的 MFA 后由授权服务器签发令牌，使基于静态密码监测、传统 MFA 或部分源 IP 校验的边界防护失效，且权限在密码重置后依然存续。
* **回调链接与错误重定向滥用**：钓鱼邮件链接以官方 OAuth 端点开头并携带指向非常见顶级域（如 `.uno`、`.site`、`.online` 等）的 `redirect_uri`；2026 年演进活动中攻击者还通过构造冲突授权参数（如 `prompt=none` 配合交互要求）迫使身份提供商在报错时将浏览器自动重定向至恶意站点。
* **现代 PhaaS 动态免杀与客户端对抗**：Unit 42 观测到近期 OAuth 钓鱼落地页广泛托管于边缘计算平台（如 Cloudflare Workers），将前端界面加密封装后在受害者浏览器运行时动态解密渲染，同时嵌入浏览器环境指纹检测与调试器循环逻辑，一旦识别到分析工具或爬虫即转向合法域名，并辅以 LLM 自动化生成高拟真品牌仿冒页面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft delivers comprehensive solution to battle rise in consent phishing emails - Microsoft Security](https://www.microsoft.com/en-us/security/blog/2021/07/14/microsoft-delivers-comprehensive-solution-to-battle-rise-in-consent-phishing-emails)
  * [The Current Landscape of OAuth Attacks - Unit 42](https://unit42.paloaltonetworks.com/current-landscape-oauth-attacks)
