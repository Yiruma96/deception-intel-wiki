# [事件] ESET 发布 AI 对话与智能体端侧防骗架构（2026-10）：跨 macOS 与 Android 扫描 LLM 恶意脚本及下载拦截链

* **攻击类型**：AI 赋能社会工程学诈骗与终端交互诱导 · 包括 AIFix（AI 增强型 ClickFix 诱导手工执行恶意命令）、恶意 AI 智能体技能插件（AI agentic skills）、深度伪造音视频冒充（Vishing 2.0 / 会议视频冒充）、聊天机器人实时诱骗、仿冒高信度站点及钓鱼/SEO 投毒
* **活跃时间与地区**：2026 年 10 月 28 日 ESET 专题披露（文中援引 2025 年全年诈骗统计与 2026 年 3 月至 5 月 AI 技能插件分析数据） · 全球范围（覆盖 Windows、macOS、Android 与 iOS 个人及 SOHO 小微企业终端；具体损失统计重点援引美国市场） · 定量指标：
  - **2025 年美国诈骗损失**：援引全球反诈骗联盟（GASA）报告，美国民众 2025 年因诈骗损失 `$648 亿 / $64.8 billion`，人均每年遭遇诈骗企图 `377` 次（相当于每天超过 1 次）；
  - **LLM 恶意提示词分布**：援引 Verizon 2026 年数据泄露调查报告（对 Anthropic Claude 模型滥用数据的分析），平均每名攻击者尝试借助大模型辅助约 `15` 类既定恶意技术，主要集中于钓鱼（`44%`）、软件漏洞利用（`32%`）及密码与登录凭据滥用（`21%`）；
  - **AI 智能体技能（Agentic Skills）投毒分析**：ESET 在 2026 年 3 月至 5 月间分析约 `800,000` 个 AI 智能体技能扩展包，发现超过 `25,000` 例可疑样本，以及超过 `2,500` 例可直接判定为恶意的插件；
  - **企业 AI 失陷比例**：援引 IBM 2026 年数据泄露成本报告，已有 `21%` 的受访组织报告发生过涉及自身 AI 模型或应用的入侵事件；
  - **在野 AI 恶意软件现状**：ESET 提及自身发现的在野 AI 驱动恶意软件样本目前仅少数（如 `PromptSpy`），并指出截至撰文时 ESET 威胁遥测中尚未出现生成式 AI 在直接生成恶意代码或脚本中发挥显著“主动”作用的实战事件，攻击者当前更普遍利用 AI 规模化赋能传统社工诱骗及攻击主流合法 AI 工具。
* **涉事软件与样本**：
  - **受波及或被利用的 AI 生态与平台**：主流大语言模型与对话工具（`ChatGPT`、`Claude`、`Gemini`、`Copilot`）、AI 智能体及其扩展技能插件（AI agentic skills）；
  - **关联在野样本家族**：`PromptSpy`（ESET 研究人员发现的少数在野 AI 驱动恶意软件之一）；
  - **对应防护产品与端侧模块**：`ESET HOME Security`（含面向 iOS 的 `ESET Mobile Security for iOS`）与 `ESET Small Business Security`（跨 Windows、macOS、Android、iOS 四端），核心包含 **ESET AI Security**（`AI Conversation Security`、`AI Agent Security`、`AI Skills Checker`、`AI Behavioral Monitoring`）及传统反诈矩阵（`Anti-Phishing`、`Safe Banking & Browsing`、`Browser Privacy & Security` Windows 浏览器扩展、`Browser Screen Protection`、`Identity Protection`、`ESET LiveGuard`、`Real-Time File System Protection`、`Exploit Blocker`、`Safe Server`、`Web Control`）；
  - 原文未披露具体恶意插件包名、钓鱼域名或样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AI 自动化侦察与高拟真钓鱼/广告/深伪诱饵生成

* **行为序列与强迫交互**：
  1. 攻击者将目标公开资料（LinkedIn 个人档案、公司官网、社交媒体动态或泄露数据）投喂至 AI 工具，自动完成社交关系与作息习惯测绘，批量生成语法完美、语气自然且支持多语种本地化的精准鱼叉式钓鱼邮件，消除传统拼写破绽。
  2. 在广告与网页侧，攻击者利用 AI 生成名人代言虚假广告（推广虚假奇迹产品或高回报投资机会）、专业级仿冒着陆页与虚假网店，并通过人工智能伪造刷单好评、发票、证件、截图与付款确认单以建立初始可信度。
  3. 同步针对主流合法 AI 工具生态投毒：在 2026 年 3–5 月间 ESET 检测的约 80 万个 AI 智能体技能插件（类似浏览器插件）中，有超过 2.5 万个存在可疑行为、逾 2,500 个为直接恶意插件，用于将用户的 AI 智能体变成间谍软件或木马投递器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：聊天机器人交互引导、Vishing 2.0 与 AIFix 界面诱导

* **行为序列与强迫交互**：
  1. **实时交互诱导**：欺诈分子部署 AI 聊天机器人（Chatbot）在假冒技术支持等场景中实时回答受害者疑问并建立信任；或利用深度伪造语音（Vishing 2.0，模仿 CEO 或亲属声音）与视频会议换脸（冒充高管批准欺诈交易，或在招聘骗局中冒充招聘官/应聘者）实施紧迫感施压。
  2. **AIFix（AI 增强型 ClickFix）界面强迫交互**：攻击者借助 AI 生成高逼真度的虚假技术支持提示消息、虚假人机验证（fake CAPTCHA checks）或伪造报错界面（fabricated error screens），制造紧急故障或验证阻断，诱导用户在本地设备上亲手复制并执行恶意命令。
  3. **LLM 对话与智能体投毒入口**：用户在与 ChatGPT 等主流大模型交互或使用 AI 智能体执行任务时，模型回复中夹带来自钓鱼/恶意来源的外部 URL 或可执行代码脚本，或被恶意 AI Skill 注入隐蔽指令，触发后续外部资源下载与执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（紧迫施压与 AIFix 社工借口）】**
> * 诈骗分子常通过强调事项“紧急（urgent）”或“机密（confidential）”向受害者施压，要求立即采取行动（`"They may say something is urgent or confidential"`）。
> * 在 **AIFix** 攻击中，攻击者利用 AI 生成虚假技术支持通知、虚假 CAPTCHA 人机验证或伪造系统错误屏幕，诱骗用户在自己设备上手动运行恶意命令（`"uses AI-generated content (fake tech support messages, fake CAPTCHA checks, or fabricated error screens) to trick users into manually running malicious commands on their own devices"`）。

#### 阶段 3：端侧对话脚本扫描、智能体执行前门禁与远程屏幕防护拦截

* **行为序列与强迫交互**：
  1. **用户侧/智能体侧高危执行触发**：在缺乏端侧防御时，受害者会点击 LLM 回复中的钓鱼链接、运行大模型生成的恶意脚本，或在虚假技术支持骗局中向诈骗分子授予远程访问权限（remote access privileges）；若运行了受损 AI 智能体或恶意 AI Skill，智能体则会尝试主动访问可疑外部 URL 并下载不安全文件或脚本。
  2. **ESET 四端（Windows/macOS/Android/iOS）前置防护介入**：
     - **AI Conversation Security**：介入用户与 ChatGPT（后续将集成 Gemini 与 Copilot）的交互层，主动扫描 LLM 回复中的 URL 与生成的代码脚本，在用户点击或执行前标记钓鱼、恶意或潜在不受欢迎来源并给出预警；
     - **AI Agent Security & AI Skills Checker & AI Behavioral Monitoring**：在 AI 智能体执行动作前审查其试图访问的外部 URL 与下载的文件/脚本，在安装 AI Skill 插件前扫描恶意或高风险行为，并持续监控智能体运行时异常；
     - **Browser Privacy & Security 与 Browser Screen Protection**：Windows 浏览器扩展扫描 Google 搜索结果与渲染后的 HTML 以拦截 SEO 投毒与恶意链接；同时 `Safe Banking & Browsing` 扩展出 **浏览器屏幕保护（Browser Screen Protection）**，即便受害者在假冒技术支持中被骗授予远程访问权限，也能阻断攻击者对安全隔离浏览器窗口进行截图或录屏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨端恶意载荷投递阻断或金融/凭据/远控收割

* **行为序列与强迫交互**：
  1. 若交互链未被拦截，攻击者借恶意命令执行、恶意 AI Skill 插件、欺诈附件或远程控制权限，在终端侧投放信息窃取/间谍载荷（如 `PromptSpy` 等）、窃取登录凭据与财务资产，或通过虚假网店/加密货币投资骗局与仿冒高管指令完成资金转移（2025 年美国受害者单年总损失达 648 亿美元）。
  2. 在配备完整防护体系的终端上，即便攻击者跳过对话层直接诱导下载邮件恶意附件或探测未更新应用（如浏览器、PDF 阅读器、邮件客户端、Microsoft Office 组件）漏洞，仍将先后触发实时文件系统保护（Real-Time File System Protection）、漏洞拦截器（Exploit Blocker）及云端虚拟沙箱 `ESET LiveGuard` 完成闭环阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AI-aided scams are here. And ESET comes up with tools to stop them - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/ai-aided-scams)
