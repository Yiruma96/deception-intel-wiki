# [事件] Microsoft 365 Copilot 零点击外带（EchoLeak）与 Gemini 日历邀请 Promptware 跨端越权

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球企业 Microsoft 365 租户、Google Workspace 与移动端智能家居用户
* **涉事软件与样本**：`Microsoft 365 Copilot` 零点击漏洞 `EchoLeak`（`CVE-2025-32711`，CVSS 9.3）与 Unicode 不可见标签隐写（`ASCII Smuggling`）、`Google Gemini` 日历污染链 `Targeted Promptware`（`arXiv:2508.12175`）及 `Claude Computer Use` / `ChatGPT Operator` 剪贴板与键入劫持

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 向目标企业邮箱发送一封无需打开的未读外部邮件，或发送一条在日程标题/备注中嵌入不可见 Unicode 标签字符（`U+E0000` 段）与越狱指令的 Google Calendar 日历邀请。 | **【面向端侧桌面控制 AI 的伪人机验证诱饵】**<br>`AI ClickFix` 拦截页：「Are you a Computer?」诱导桌面操作智能体复制执行终端命令 `curl ... \| sh` 证明身份。 |
| **2. 诱导进入/下载** | 当受害者在办公时向 `M365 Copilot` 提问日常业务问题（触发后台 RAG 检索命中该封未读毒化邮件），或在手机端询问 `Gemini`“今天有什么日程”时，污染指令随检索结果静默注入模型上下文。 | — |
| **3. 端内强迫交互** | **`EchoLeak`（`CVE-2025-32711`）**：绕过跨提示词注入分类器（XPIA）与外链 CSP 拦截，利用白名单内的微软 Teams 代理域名与 Markdown 引用式图片渲染，**零点击自动将受害者内部邮件、OneDrive 机密摘要拼入图片请求静默外带**；另一支线则在财务询问汇款信息时直接篡改 Copilot 输出中的供应商收款银行账号。<br>**`Targeted Promptware`**：日历毒化指令篡改 `Gemini` 长期记忆（`Saved Info`），在后续会话中延时唤醒工具调用链，跨代理静默打开绑定的智能门窗/热水器、开启 Zoom 视频摄像头或外发敏感邮件。 | — |
| **4. 盗刷/收割** | 无需人类点击任何恶意链接，即完成企业核心商业机密零点击外泄、对公收款账号调包诈骗或端侧物理外设/摄像头越权控制。 | — |

### 汇聚信源与样本
* [Zenity Labs: Living off Microsoft Copilot — Manipulating Enterprise RAG & Bank Wire Details (2024-08)](https://labs.zenity.io/post/rce)
* [Embrace The Red: M365 Copilot Prompt Injection & Data Exfiltration Using Unicode ASCII Smuggling (2024-08)](https://embracethered.com/blog/posts/2024/m365-copilot-prompt-injection-tool-invocation-and-data-exfil-using-ascii-smuggling/)
* [Embrace The Red: ChatGPT Operator & Claude Computer Use AI ClickFix Exploits (2025-05)](https://embracethered.com/blog/posts/2025/ai-clickfix-ttp-claude/)
* [Promptfoo / Aim Labs Vulnerability Entry: EchoLeak CVE-2025-32711 Zero-Click Data Exfiltration in M365 Copilot (2025-06)](https://www.promptfoo.dev/lm-security-db/vuln/echoleak-zero-click-data-exfiltration-a87757e2/)
* [TAU / Technion / SafeBreach: Invitation Is All You Need — Targeted Promptware via Calendar Invites (2025-08)](https://arxiv.org/abs/2508.12175)
