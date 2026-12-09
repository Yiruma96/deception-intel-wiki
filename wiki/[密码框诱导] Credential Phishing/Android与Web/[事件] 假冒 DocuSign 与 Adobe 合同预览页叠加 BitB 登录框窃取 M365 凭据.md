# [事件] 假冒 DocuSign 与 Adobe 合同预览页叠加 BitB 登录框窃取 M365 凭据

* **攻击类型**：密码框诱导 · 多品牌信任链式串联与浏览器内嵌伪弹窗（BitB）及合法 SaaS 托管电子签章钓鱼
* **活跃时间与地区**：2023-06 至 2026-09（Proofpoint 于 2023-09-01 披露托管于 Amazon Amplify 的电子签章凭据收割案例；Barracuda 于 2026-09-08 披露串联 DocuSign、CAPTCHA、Adobe Acrobat 与 M365 BitB 的多层攻击活动） · 美国及全球企业用户（覆盖拥有 2,000 名员工的汽车行业企业及广泛 M365 组织） · 定量指标：Proofpoint 于 2023 年 6 月单月即检出超 75,000 起突破 19 家邮件安全厂商防线的同类 SaaS 电子签章钓鱼威胁
* **涉事软件与样本**：仿冒企业品牌与认证流包括 `DocuSign`、`Adobe Acrobat Reader`（伪造授权弹窗显示 `acrobat.adobe.com`）、`Adobe Sign`、`OneSpan Sign` 与 `Microsoft 365`；滥用的合法云托管服务包括 `Amazon Amplify`（`amplifyapp.com`，域名注册逾 5 年且解析 IP 归属 Amazon）；Barracuda 实景样本展示伪造发件域显示名 `combinedserviceshvac.com- Automated Delivery Center` 及落地页域名 `bergbjs.com`（URL 携带伪造 OAuth 参数 `client_id=5757b692-61ba-4c53-a73e-cf9b96ef175b` 与 `redirect_uri=https%3A%2F%2Fm365.cloud.microsoft%2Flandingv2`）；无独立客户端二进制样本或本地 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：个性化企业域名伪装与电子签章待签署邮件投递（接触与引流）

* **行为序列与强迫交互**：
  1. **Barracuda 披露的多层信任链启动（2026-09-08）**：攻击者投递以 `DocuSign` 为主题的纯 HTML 钓鱼邮件，刻意将发件人显示名称定制为包含受害者所在企业自身域名的格式（如 `examplecompany.com – Automated Delivery Centre`；实测邮件显示为 `combinedserviceshvac.com- Automated Delivery Center`），使收件人误以为请求源自内部业务流而非外部攻击者。邮件主题与正文进一步利用从收件人邮箱提取的姓名进行个性化问候（如 `"randy ,Your Document is ready for Review"`），底部附带规范的保密免责声明，并仅设置单一引导按钮 `"Review Document Here"`。
  2. **Proofpoint 披露的合同签署精准诱饵（2023-09-01）**：针对一家拥有 2,000 名员工的汽车公司，攻击者精准锁定负责企业合同与受托职责、日常频繁与董事会成员、客户及供应商沟通的员工，发送仿冒 `Adobe Sign` 的邮件，邀请其审阅并会签一份所谓“更新后的敏感合同”。该邮件因滥用知名 SaaS 基础设施且上下文高度贴合目标岗位职责，一度绕过传统安全检查。
* **真实诱骗原话 / 界面文案**：

> **【Barracuda 实景 DocuSign 钓鱼邮件原话】**
> * 邮件主题：`"ATTN: Complete with Docusign: Review and Sign Agreement When Available - 18/6/2026 09:36:20"`（注意：请通过 DocuSign 完成：有空时审阅并签署协议 - 2026/6/18 09:36:20）
> * 正文问候与按钮：`"randy ,Your Document is ready for Review"` / `"Review Document Here"`（randy，您的文档已准备好审阅 / 点击此处审阅文档）
> * 底部免责声明：`"Notice: This message and any attachments are intended only for the designated recipient and may include internal company information..."`（通知：本邮件及任何附件仅面向指定收件人，可能包含公司内部信息……）
>
> **【Proofpoint 案例原文转述话术】**
> * 邮件冒充 Adobe Sign 向目标合同经办员工发出邀请，催促其点击查看并会签一份所谓更新后的重要合同文件。

![阶段 1 实景（报告原图）：Barracuda 捕获的仿冒 DocuSign 钓鱼邮件（显示名伪装为收件人企业域名 `combinedserviceshvac.com- Automated Delivery Center`，附 `"Review Document Here"` 按钮）](../../assets/report_screenshots/p2_cred/blog-barracuda-com-c2b5a4ed39_2ab12d0f.png)

#### 阶段 2：CAPTCHA 人机挑战拦截或高信誉 SaaS 域中转（诱导进入）

* **行为序列与强迫交互**：
  1. 在 Barracuda 追踪的现代 Web 应用架构钓鱼活动中，受害者点击 `"Review Document Here"` 后并不会直接看到登录框，而是先进入一道 `CAPTCHA` 人机验证关卡，以此阻断自动化安全扫描器、爬虫与沙箱环境的解析访问，延长钓鱼基础设施存活周期。
  2. 在 Proofpoint 披露的案例中，邮件内恶意链接直接指向托管在 `Amazon Amplify`（`amplifyapp.com`）上的页面；由于该域名已存在五年以上且 IP 归属 Amazon，常规基于域名年龄与 IP 信誉的检测机制往往直接判定为干净放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互文案，页面以标准 CAPTCHA 人机校验提示作为通行前置条件。

#### 阶段 3：模糊文档背景叠加假 Adobe 授权模态框与 BitB 模拟登录窗（端内强迫交互与凭据输入）

* **行为序列与强迫交互**：
  1. **假冒 Adobe Acrobat Reader 跨平台授权弹窗**：在 Barracuda 案例中，受害者通过 CAPTCHA 后，真实浏览器地址栏停留在攻击者域名（实测截图为 `bergbjs.com/?client_id=...&redirect_uri=https%3A%2F%2Fm365.cloud.microsoft%2Flandingv2...`），页面背景展示一张被模糊处理的发票/合同文档，中央叠加弹出伪装成 `Adobe Acrobat Reader`（标示 `acrobat.adobe.com`）的认证授权提示框，宣称需要通过 Microsoft 账户登录以“安全共享并查看文档”。
  2. **点击触发 BitB 浏览器内模拟登录框**：受害者点击 `"Sign in with Microsoft"` 后，页面不呼出真实浏览器独立弹窗，而是完全在当前网页内用 HTML、CSS 与 JavaScript 自绘出一个高仿 Chrome 窗口——包含标题栏、窗口控制按钮、浏览器标签页、Microsoft 品牌登录表单以及显示真实微软登录地址的**伪造地址栏**。整个过程中，真实浏览器顶部的地址栏始终未离开攻击者控制的域名，而该伪弹窗因非原生窗口，无法被拖出主浏览器边界。
  3. **SaaS 托管页仿冒登录框（Proofpoint 案例）**：点击 `amplifyapp.com` 链接后，浏览器直接加载外观与合法登录门户一致的伪造登录页面，诱骗企业员工提交账号密码（Proofpoint 指出此类攻击流中传统 MFA 防护亦可能失效）。
* **真实诱骗原话 / 界面文案**：

> **【假 Adobe Acrobat Reader 授权弹窗界面原话】**
> * 标题与提示：`"Adobe Acrobat Reader"` / `"acrobat.adobe.com"` / `"Sign in required"` / `"Adobe Acrobat Reader wants to share a document to your Microsoft account"`（需要登录 / Adobe Acrobat Reader 希望将文档共享至您的 Microsoft 账户）
> * 权限说明框：`"This will allow Adobe Acrobat Reader to securely share your document with your Microsoft account for cloud storage and collaboration."`（这将允许 Adobe Acrobat Reader 将您的文档安全共享至您的 Microsoft 账户，用于云端存储与协作。）
> * 授权列表项与按钮：`"Securely view your document"`、`"Access your Basic profile information"`、`"Keep you signed in"` / `"Sign in with Microsoft"`（安全查看您的文档、访问您的基本个人资料信息、保持登录状态 / 使用 Microsoft 登录）
>
> **【Proofpoint 案例原文转述话术】**
> * 点击恶意链接后呈现与合法登录门户高度相似的伪造登录界面，诱导目标输入企业凭据以查看并签署所请求的合同文件。

![阶段 3 实景（报告原图）：Barracuda 捕获的模糊发票背景叠加高仿 Adobe Acrobat Reader 微软授权弹窗界面（顶部真实地址栏仍停留在攻击者域名 `bergbjs.com`）](../../assets/report_screenshots/p2_cred/blog-barracuda-com-c2b5a4ed39_38fca4f3.png)

#### 阶段 4：窃取 M365 企业凭据与账号接管（窃密与收割）

* **行为序列与强迫交互**：
  1. 受害者受前述 DocuSign 邮件、CAPTCHA 验证与 Adobe 授权提示的三重信任叠加诱导，误以为正在微软官方弹窗中完成日常跨平台工作流认证，遂在 BitB 伪登录框或 `amplifyapp.com` 仿冒页中输入企业邮箱与密码。
  2. 提交的所有凭据均被直接回传至攻击者控制的后台基础设施（Barracuda 指出该站点具备嵌入式访客行为分析与可复用钓鱼套件架构），进而引发企业 M365 账号接管（ATO）及后续供应链或内部欺诈风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Browser-in-the-browser phishing campaign chains DocuSign, Adobe and Microsoft trust - Barracuda Blog](https://blog.barracuda.com/2026/09/08/browser-in-the-browser-phishing-docusign-adobe-microsoft)
  * [Cybersecurity Stop of the Month: E-Signature Phishing - Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/esignature-phishing-threat)
