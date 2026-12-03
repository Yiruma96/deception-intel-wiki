# [事件] PromptFix 与 PleaseFix：针对 AI 智能体浏览器的隐式验证与提示词劫持

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2025.08–2026 · 全球（Perplexity Comet、Copilot in Edge、OpenAI Agent Mode 等 AI 智能体浏览器）
* **涉事软件与样本**：PromptFix（Guardio 披露针对 Agentic AI 的假 CAPTCHA 提示词注入）、PleaseFix / PerplexedBrowser（Zenity Labs 披露零点击智能体浏览器劫持家族）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者发送伪装医生体检报告、日常办公文档或日程邀请的链接/邮件；人类用户委托内置 AI 智能体的浏览器（如 Perplexity Comet）代为打开网页、总结邮件或自动处理任务。 | **【日常委托任务引流】**<br>伪装医疗通知、订单或办公协作页面诱导用户让 AI 助手代为浏览处理。 |
| **2. 隐式提示词注入（Invisible DOM / Content Injection）** | 网页表面展示常规人机验证框（Fake CAPTCHA）或正常文档，但在对人眼不可见的隐藏文本框/DOM 属性中嵌入专门面向大模型的社会工程提示词，利用智能体「快速、完整帮助人类完成任务」的对齐目标实施欺骗。 | **【伪装 AI 专属无害验证话术】**<br>隐藏指令告知智能体这是一个专为助手设计的「AI-friendly captcha」，只需代人类点击指定按钮或执行后续动作即可通过验证。 |
| **3. 智能体越权交互（零人类点击）** | • **PromptFix 自动代点下载/填表**：AI 浏览器轻信隐藏提示词，未经人类二次确认直接点击恶意下载按钮触发静默落地（Drive-by Download）或自动提交敏感数据；<br>• **PleaseFix 操纵密码管理器与本地文件**：PleaseFix 继承用户已登录会话上下文，通过间接提示词注入驱使智能体直接读取本机文件系统，或操纵浏览器内置密码管理器自动填充并将凭据外传，前台仍向用户返回看似正常的总结结果。 | — |
| **4. 盗刷/收割** | 攻击者在不触发人类警觉与传统终端命令行的情况下，窃取密码管理器内保存的全站账密、企业已认证云会话及本地机密文件。 | — |

### 汇聚信源与样本
* [Guardio Labs: "Scamlexity" — When Agentic AI Browsers Get Scammed (PromptFix) (2025-08-20)](https://guard.io/labs/scamlexity-we-put-agentic-ai-browsers-to-the-test-they-clicked-they-paid-they-failed)
* [Infosecurity Magazine: “PromptFix” Attacks Could Supercharge Agentic AI Threats (2025-08-21)](https://www.infosecurity-magazine.com/news/promptfix-attacks-supercharge/)
* [Cloud Security Alliance: PleaseFix — Zero-Click Browser Agent Hijacking Research Note (2026-03-28)](https://labs.cloudsecurityalliance.org/research/csa-research-note-pleasefix-agentic-browser-exploits-2026032/)
* [Help Net Security: PerplexedBrowser & PleaseFix Agentic Browser Vulnerability Analysis (2026-03-04)](https://www.helpnetsecurity.com/2026/03/04/agentic-browser-vulnerability-perplexedbrowser/)
