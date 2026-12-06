# [事件] Rilide、OkoBot、PDF Identity Verifier 与 Edgecution 浏览器 DOM 遮罩夺权

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球（Chrome / Edge / Firefox）
* **涉事软件与样本**：Rilide MV3（伪装 Google Drive / Palo Alto 扩展，`76afc4a7ef10d760c3fa42458e8f133f1ed4d76071ab6f4207037f64a4bffab7`）、OkoBot 框架（`extl.exe` Hook `chrome.dll`）、Firefox `PDF Identity Verifier`（`pdf-para-texto@extensao.local`，`dc717b5ab9a8eccf6b6187880ba90b004cb00f503ff8bceb8405ccc33d1c6e3e`）、UNC6692 `Edgecution`（`da1cf68c9dc1cebcebf8ec7d1cf99ac9c0291db7b21bf279b9cad24c7a49948c`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Edgecution（UNC6692）**：先向目标企业员工发起垃圾邮件轰炸制造混乱，随即用外部 Microsoft Teams 账号伪装内部 IT 支持致电，诱导开启 Windows `Quick Assist` 远程协助；<br>• **PDF Identity Verifier**：伪装无害 PDF 工具上架 Firefox 官方附加组件商店。 | **【假冒企业内部 IT 紧急排障】**<br>Teams 伪装显示名：「IT Support \| Corporate IT Service (Internal)」 |
| **2. 隐蔽驻留与防线剥离** | • **内存 Hook 隐藏扩展**：OkoBot 通过 `extl.exe` 注入 `chrome.dll`/`msedge.dll` 静默挂载 Rilide 并在扩展管理页隐藏图标，随后借 `declarative_net_request` 剥离所有网页的 `Content-Security-Policy` 安全响应头；<br>• **Edgecution 沙箱逃逸**：静默侧载 Edge 监控扩展并注册 Python `Native Messaging Host` 打通宿主机命令执行。 | — |
| **3. 端内强迫交互** | • **故意报错逼迫二次核对输密（Edgecution）**：导航至伪造的 Office 365 更新控制台，用户第一次输入密码提交后，脚本**故意清空输入框并弹出密码错误红字提示**，逼迫用户仔细核对后再输一遍以确保拿到零拼写错误的真实密码；<br>• **全屏遮罩下静默改密（PDF Identity Verifier）**：安装 5 秒后自动跳转真实 `accounts.google.com`，在顶层覆盖全屏等待遮罩，后台自动触发 Passkey 挑战并在 `changepasswordform` 静默填入攻击者随机密码；<br>• **篡改通知邮件 + 伪造 2FA 弹窗（Rilide）**：篡改邮箱内交易所通知信诱导重登，并在前台注入伪造 2FA 验证框。 | **【故意报错防输错 / 全屏身份核验遮罩】**<br>首次输密强制报错：「That password is incorrect for your account.」<br>二次输密后等待页：「Installing updates. Please wait...」<br>Google 账户劫持顶层遮罩：「Validating your identity…」 |
| **4. 盗刷/收割** | 攻击者直接劫持已改密的 Google 主账户、截获 `oauth_token` 或借伪造 2FA 弹窗实时中继提币请求，绕过交易所与企业 SSO 双因素认证完成盗转。 | — |

### 汇聚信源与样本
* [Pulsedive: Rilide — An Information Stealing Browser Extension (2025-03-21)](https://blog.pulsedive.com/rilide-an-information-stealing-browser-extension/)
* [Kaspersky Securelist: OkoBot — New Sophisticated Malware Framework Targets Cryptocurrency Users (2026-07-15)](https://securelist.com/okobot-framework-targets-cryptocurrency-wallets/120660/)
* [Socket: Malicious Firefox Extension Poses as PDF Identity Verifier to Hijack Google Accounts (2026-09-23)](https://socket.dev/blog/firefox-google-account-takeover)
* [eSentire TRU: Email Bombing, IT Impersonation, Quick Assist, and Edgecution — UNC6692 Tradecraft (2026-07-22)](https://www.esentire.com/blog/email-bombing-it-impersonation-quick-assist-and-edgecution-breaking-down-unc6692s-tradecraft)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ztorg_EmailService_PrivacyProtection_SysDefIcon_9ecd82dd|[sample] Android_Ztorg_EmailService_PrivacyProtection_SysDefIcon_9ecd82dd（Ztorg远端插件木马EmailService：应用名与无障碍名Privacy protection矛盾+借系统默认机器人图标+冷启动无UI自毁加载远端半透明诱导遮罩）]]（`sha256:9ecd82dd6b67` · 本地实样已落盘）
