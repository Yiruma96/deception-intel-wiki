# [事件] ConsentFix：纯浏览器内伪造本地重定向失败窃取 OAuth 授权码

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2025.12–2026 · 全球（跨平台浏览器，重点针对 Microsoft 365 / Azure / 企业云账户）
* **涉事软件与样本**：ConsentFix（又名 Auth Code Fix，免终端命令执行、免二进制落地的纯身份层 ClickFix 变种；常借用 Azure CLI 等第一方应用固定 `client_id=04b07795-8ddb-461a-bbee-02f9e1bf7b46`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者入侵正规网站或利用 Google 搜索 SEO 水坑（Watering Hole）引流，完全绕过企业邮件网关反钓鱼检测，在网页弹出高仿安全/身份验证框。 | **【伪装常规登录验证】**<br>诱导用户点击按钮登录验证企业账户身份以查看文档或继续访问。 |
| **2. 诱导跳转真实官方登录页** | 点击验证按钮后，跳转至**真实合法的微软官方 OAuth 授权地址**（`login.microsoftonline.com/.../authorize`），请求参数指定微软第一方应用（如 Azure CLI）并将回调地址设为 `http://localhost:8400`；若浏览器已有登录态，甚至无需再次输入密码或触发 MFA。 | — |
| **3. 端内强迫交互** | 官方认证通过后，浏览器重定向至 `http://localhost:8400/?code=...`；因受害者本机并未监听该端口，浏览器必然显示「无法访问此网站 / 连接失败」报错页。钓鱼页将该预期报错包装成「最后一重验证步骤」，强迫指导受害者**复制（或拖拽）报错页地址栏中的完整 localhost URL 并粘贴回钓鱼网站输入框**。 | **【利用预期报错页诱导复制粘贴 URL】**<br>指示用户复制跳转后加载失败页面的完整网址并粘贴至验证框以「完成账号核验」。 |
| **4. 盗刷/收割** | 攻击者从受害者粘贴的 URL 中提取 OAuth `authorization code`，立即向官方身份提供商换取 `access_token` 与 `refresh_token`，在不触碰终端命令行、不触发任何 EDR 进程告警的情况下持续接管受害者云邮箱、网盘与企业内网资源。 | — |

### 汇聚信源与样本
* [Push Security: ConsentFix — Browser-Native ClickFix Hijacks OAuth Grants (2025-12-11)](https://pushsecurity.com/blog/consentfix)
* [Trend Micro JP: Consent Phishing 与 ConsentFix 机制拆解与防御对策 (2026-03-11)](https://www.trendmicro.com/ja_jp/jp-security/26/c/expertview-20260311-01.html)
* [ThreatLocker: What Is a ConsentFix Attack and How Does It Differ from ClickFix? (2026-11-17)](https://www.threatlocker.com/blog/what-is-a-consentfix-attack-and-how-does-it-differ-from-clickfix)
* [NTT Data: FY2025 Q3 全球安全动向季报 — ClickFix / FileFix / JackFix / ConsentFix / GlitchFix 演进谱系](https://www.nttdata.com/jp/ja/-/media/nttdatajapan/files/services/security/nttdata_fy2025_3q_securityreport.pdf)
