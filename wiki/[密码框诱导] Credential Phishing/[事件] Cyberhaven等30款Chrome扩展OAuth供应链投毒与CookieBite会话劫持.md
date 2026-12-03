# [事件] Cyberhaven 等 30+ 款 Chrome 扩展 OAuth 供应链投毒与 Cookie-Bite 会话劫持

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024.12–2026 · 全球（Chrome / Edge 桌面浏览器）
* **涉事软件与样本**：Cyberhaven v24.10.4（ID `pajkjnmeojmbapicmbpliphjmcekeaac`，CRX SHA-256：`b53007dc2404dc3a4651db2756c773aa8e48c23755eba749f1641542ae796398`）、GraphQL Network Inspector、Proxy SwitchyOmega V3、Reader Mode 等 30+ 款被劫持扩展；Cookie-Bite、AiFrame（26 万用户）、Com 团伙侧载 `Google Chrome` 调试扩展（`930898e8b65e9cf4e2595ac4092042a707cca8922751e723ad8b86260655154a`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **开发者供应链线**：伪装成 `Webstore Extension` 官方审核团队向数十款知名 Chrome 扩展开发者发送紧急下架警告钓鱼邮件；<br>• **虚假 AI 助手与语音侧载线**：在商店用「100% 本地处理」宣传语诱导安装恶意 AI 侧边栏（AiFrame / Chrome MCP Server），或由 Com 团伙通过 IT 语音钓鱼诱导员工开启开发者模式侧载名为 `Google Chrome` 的恶意 CRX。 | **【商店合规下架恐吓 / 本地隐私背书】**<br>邮件标题：「Action Required: <EXTENSION NAME> Requires Changes to Comply with Chrome Web Store Policy」<br>恶意 AI 扩展宣传语：「100% local processing - your data never leaves your browser」 |
| **2. 诱导进入/下载** | 开发者点击邮件中的 `Go To Policy` 按钮跳转至**真实 Google OAuth 授权页**，同意恶意应用 `Privacy Policy Extension` 获取 `chromewebstore` 发布权限；攻击者随即上传植入 `<all_urls>` 脚本的带毒更新，借浏览器静默自动更新机制瞬间覆盖百万终端。 | **【伪装政策合规 OAuth 授权】**<br>诱导点击「Go To Policy」并批准恶意 OAuth 应用请求：「see, edit, update, or publish」 |
| **3. 端内强迫交互** | • **AiFrame 全屏远程 iframe 注入**：在网页顶层注入指向 `*.tapnetic[.]pro` 的全屏远程 `iframe` 随时热更新钓鱼框并读取 Gmail 邮件；<br>• **同名伪装掩盖原生调试告警（Com 团伙）**：将侧载扩展直接命名为 `Google Chrome`，使浏览器顶部强弹的高危 `chrome.debugger` 警告横幅看起来像浏览器自身的正常提示；<br>• **Cookie-Bite 借原生登录框驻留**：监听 `login.microsoftonline.com` 依赖用户点击微软原生持久登录提示获取 90 天免 MFA 令牌。 | **【混淆系统原生安全横幅】**<br>浏览器顶部显示：「Google Chrome started debugging this browser」<br>借用微软提示：「Keep me signed in」 |
| **4. 盗刷/收割** | 在 `document_start` 阶段静默钩取 Facebook Business、ChatGPT、Microsoft Entra ID（`ESTSAUTHPERSISTENT`）及各大交易所的登录密码框（`input[name="pass"]`）、API Key、登录二维码与会话 Cookie，跨端重放直接绕过硬件 MFA 接管企业云与广告账户。 | — |

### 汇聚信源与样本
* [Sekoia TDR: Targeted Supply Chain Attack Against Chrome Browser Extensions (2025-01-22)](https://www.sekoia.com/blog/targeted-supply-chain-attack-against-chrome-browser-extensions)
* [Secure Annex: Cyberhaven Extension Compromise Analysis (2024-12-26)](https://secureannex.com/blog/cyberhaven-extension-compromise/)
* [Varonis Threat Labs: Cookie-Bite — Bypassing MFA via Browser Extensions (2025-05-19)](https://www.varonis.com/blog/cookie-bite)
* [Akamai (LayerX): “AiFrame” — Fake AI Assistant Extensions Targeting 260,000 Chrome Users (2026-02-12)](https://www.akamai.com/blog/security-research/aiframe-fake-ai-assistant-extensions-targeting-260000-chrome-users-via-injected-iframes)
* [Palo Alto Unit 42: High-Risk GenAI Browser Extensions (2026-04-30)](https://unit42.paloaltonetworks.com/high-risk-gen-ai-browser-extensions/)
* [Palo Alto Unit 42: Dialing for Data — Inside the Com's Vishing & Sideloaded Extension Heists (2026-11-20)](https://unit42.paloaltonetworks.com/com-affiliate-vishing-attacks/)
