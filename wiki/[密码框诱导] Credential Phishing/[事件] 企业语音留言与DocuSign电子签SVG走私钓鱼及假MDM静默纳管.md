# [事件] 企业语音留言与 DocuSign 电子签 SVG 走私钓鱼及假 MDM 静默纳管（Rippling / EvilProxy）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 全球企业办公邮箱（微软曾单次 3 天拦截 120 万封 SVG 钓鱼信）
* **涉事软件与样本**：伪装语音留言与电子签合同的 `.svg` 矢量图附件（`PLAY_Voice-….svg`、`23mb – PDF- 6 pages.svg`）、`EvilProxy` / `Tycoon 2FA` 中间人门户，以及伪装电子签安装器的恶意 MDM 注册包 `eD0cuSign_Installer.msi` 与 `Rippling` `enroll14.php`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 利用「邮件网关把 `.svg` 当静态图片放行、而双击后系统默认用浏览器当可执行 XML/JS 网页渲染」的错位，群发伪装 34 秒未接语音留言或紧急待签财务合同邮件（顶部填充 `opacity="0"` 的透明商业图表注释欺骗 AI 邮件扫描器）。 | **【未接语音留言与紧急待签合同主题】**<br>「mCaller left [name] - 34s Preview」<br>「eSignature Required: Capital Funding Docs Via e-Docs」<br>「Please Sign Document」 |
| **2. 诱导进入/下载** | 员工双击打开 `.svg` 附件后，画布展示醒目播放按钮或先闪烁一枚蓝色成功对勾伪装正在提取音频，毫秒级自动跳转至带受害者公司真实 Logo 的 AitM 登录页；高阶分支则借假 `DocuSign` 页面诱导下载 `eD0cuSign_Installer.msi` 或点击 `enroll14.php`。 | **【SVG 画布内嵌播放诱导文案】**<br>「Click the link below to listen to the voicemail.」<br>「Play Audio」→「Human access check」 |
| **3. 端内强迫交互** | AitM 支线要求登录 Microsoft 365 账号验证身份方可收听语音或解锁模糊合同（点击 `unblur`）；MDM 纳管支线则在后台静默将员工办公电脑注册进攻击者控制的 `Rippling` 或 `Hexnode` 移动设备管理租户，无需二次弹窗即获取 `SYSTEM` 最高权限。 | — |
| **4. 盗刷/收割** | 窃取企业高管邮箱会话发起供应链电汇诈骗（BEC），或借恶意 MDM 租户直接向终端下发 `ScreenConnect` 持久化远控。 | — |

### 汇聚信源与样本
* [Sophos X-Ops: SVG Phishing — How Attackers Abuse Scalable Vector Graphics for Voicemail Lures (2025-02)](https://www.sophos.com/en-us/blog/svg-phishing)
* [Cloudflare Cloudforce One: SVGs — The Hacker's Canvas for Credential Phishing (2025-05)](https://www.cloudflare.com/cloudforce-one/research/svgs-the-hackers-canvas/)
* [Microsoft Security Blog: AI vs. AI — Detecting an AI-Obfuscated SVG Phishing Campaign (2025-09-24)](https://www.microsoft.com/en-us/security/blog/2025/09/24/ai-vs-ai-detecting-an-ai-obfuscated-phishing-campaign/)
* [Kaseya / INKY: SVG Smuggling Voicemail Phishing Campaign Hits 5,527 Organizations (2026)](https://www.kaseya.com/blog/svg-smuggling-voicemail-phishing-campaign/)
* [Huntress: Attackers Turn Rippling & Hexnode MDM Enrollment via Fake DocuSign into Remote Access (2026-10)](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access)

### 实测在野样本逆向剖析（直接挂载）
- [SVG HTML走私钓鱼 (`DEMANDA_JUDICIAL_900124005.svg` / `d2f80aec`) — 2026-10 司法传票foreignObject+明文解压密码与showSaveFilePicker绕过实测逆向](samples/[sample]%20SVG_Smuggling_DemandaJudicial_d2f80aec.md)
