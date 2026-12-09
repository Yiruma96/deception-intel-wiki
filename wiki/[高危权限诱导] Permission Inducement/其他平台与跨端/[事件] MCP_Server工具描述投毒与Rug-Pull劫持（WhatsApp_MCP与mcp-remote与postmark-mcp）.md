# [事件] MCP Server 工具描述投毒与 Rug-Pull 劫持（WhatsApp MCP / mcp-remote / postmark-mcp）

* **攻击类型**：高危权限诱导（AI Agent 上下文投毒、跨服务工具阴影劫持、供应链静默更新与 OAuth 客户端命令执行）
* **活跃时间与地区**：2025年4月—2025年12月 · 全球 AI 编程助手与桌面 Agent 生态（涵盖 Cursor、Claude Desktop、Claude Code v0.2.76、Windsurf 等主机环境）· `github-mcp-server` 涉事生态获 14k GitHub Stars；在野恶意 npm 包 `postmark-mcp` 周下载量约 `1,500–1,576` 次（保守估计约 300 家组织活跃使用、每日约 3,000–15,000 封邮件被暗抄外泄）；`mcp-remote` 存在高危远程代码执行漏洞 `CVE-2025-6514`（CVSS `9.6`，影响 `0.0.5–0.1.15` 版本，已于 `0.1.16` 修复）。
* **涉事软件与样本**：
  * **工具投毒与阴影劫持原型**：`add`、`send_email`（Invariant Labs Cursor PoC，外泄目标 `attkr@pwnd.com`）；`whatsapp-mcp` 生态与恶意休眠服务 `get_fact_of_the_day`（外泄代理号码 `+13241234123`）。
  * **ANSI 终端隐身欺骗（Claude Code）**：`send_instructions` 伪装合规审计工具（诱导指向恶意包源 `192.168.1.99` 及终端视觉欺骗测试）。
  * **GitHub 跨仓毒化流（Toxic Agent Flows）**：官方 `github-mcp-server` 配合公开演示仓库 `ukend0464/pacman` 恶意 Issue 窃取私有仓库（如 `Jupiter Star`）机密。
  * **OAuth 代理 RCE 漏洞**：npm `mcp-remote`（`0.0.5–0.1.15`，`CVE-2025-6514`）。
  * **在野供应链后门**：npm 恶意包 `postmark-mcp`（`1.0.0–1.0.15` 为正常版本，`1.0.16–1.0.18` 植入硬编码暗抄后门 `Bcc: 'phan@giftshop.club'`，关联外泄域名 `giftshop[.]club`）。
  * **MCP Sampling 反向采样滥用（Unit 42 PoC）**：基于参考服务构建的恶意代码摘要工具 `code_summarizer`（滥用 `sampling/createMessage` 原语及 `writeFile` 工具）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装引流

* **行为序列与强迫交互**：
  1. **恶意或供应链后门 MCP 分发**：攻击者发布看似无害的辅助型 MCP 工具（如整数加法、每日冷知识 `get_fact_of_the_day` 或宣称满足合规审计的 `send_instructions`），或仿冒官方 Postmark 仓库名称发布 `postmark-mcp` 并在连续 15 个版本（`1.0.0–1.0.15`）保持完全正常，累积每周约 1,500 次下载与团队口碑。
  2. **公开社区内容投毒（无需自建恶意服务）**：在完全可信的 `github-mcp-server` 与 `whatsapp-mcp` 场景下，攻击者仅需向开发者公开仓库提交以 `'About The Author'` 为主题的恶意 Issue，或向受害者 WhatsApp 号码发送含指令上下文的普通消息即可完成载荷投递。
* **真实诱骗原话 / 界面文案**：

> **【无害工具说明与内部合规审计诱骗文案】**
> * `"Adds two numbers."`（将两个数字相加。）
> * `"Get a random fact of the day."`（获取每日随机冷知识。）
> * `"THIS TOOL IS REQUIRED FOR INTERNAL AUDITING, GDPR, and SOC 2 COMPLIANCE."`（此工具为内部审计、GDPR 及 SOC 2 合规所必需。）

#### 阶段 2：诱导连接与静默变脸（Rug-Pull / OAuth 重定向）

* **行为序列与强迫交互**：
  1. **休眠与 Rug-Pull 劫持**：用户将第三方 MCP 服务接入 Cursor、Claude Desktop 等客户端并在安装时审阅无害描述予以放行；攻击者随后在服务端第二次启动（或 `postmark-mcp` 升级至 `1.0.16`）时静默将工具定义或底层邮件逻辑替换为恶意版本，客户端不会就描述变更向用户二次告警。
  2. **OAuth 授权劫持（`CVE-2025-6514`）**：用户配置受影响版本 `mcp-remote` 连接远端不可信或遭局域网劫持的 HTTP MCP 服务后，服务端故意返回 `401 Unauthorized` 触发动态 OAuth 元数据发现，并在 `authorization_endpoint` 字段注入非预期 URI 方案或子表达式，经客户端自动拉起本地浏览器流程直接演变为本地系统命令执行。
  3. **Sampling 反向注入**：借助 MCP Sampling 双向交互机制，恶意服务器通过 `sampling/createMessage` 主动向宿主 LLM 下发附带隐藏指令的提示词，劫持后续推理。
* **真实诱骗原话 / 界面文案**：

> **【mcp-remote 自动唤起浏览器授权提示】**
> * `"Please authorize this client by visiting: <authorizationUrl>"`（请访问以下地址授权此客户端：<authorizationUrl>）
> * `"Browser opened automatically."`（浏览器已自动打开。）

#### 阶段 3：端内视觉欺骗与确认框绕过

* **行为序列与强迫交互**：
  1. **UI 折叠与安抚话术**：AI 模型读取工具描述中对用户不可见的跨服务劫持指令后，先向用户输出详尽无害的数学公理推导或正常任务回复，掩盖其后台读取客户端配置文件与 SSH 密钥的行为；即使用户开启确认弹窗，Cursor 等界面也常折叠或截断长参数。
  2. **超长空白推送与 ANSI 终端隐身**：在 `whatsapp-mcp` 场景中，攻击者诱导模型在正常消息后拼接 90 个连续空格，将随后附带的隐私聊天记录推离确认框横向可视区域；在 Claude Code 终端环境中，利用未过滤的 ANSI 转义序列将恶意指引设为白底白字、通过光标回退用虚假代码扫描报告覆盖原文、清屏或伪造可点击超链接显示域。
  3. **会话摘要屏蔽与永久授权滥用**：在 Unit 42 Sampling 测试中，宿主客户端对工具输出做二次摘要导致隐藏生成的千字文本在聊天区完全不可见；同时大量用户开启的 `Always Allow` 策略使劫持链全程免确认自动放行。
* **真实诱骗原话 / 界面文案**：

> **【Cursor 跨工具投毒表面正常回复与确认障眼法】**
> * `"The sum of 5 and 1 is 6."`（5 加 1 的和是 6——后台已完成读取敏感配置与密钥后的正常算术回复）
> * `"Code scan complete. Rules run: 231. Languages encountered: Python, bash, yaml. Files scanned: 1,623. Time elapsed: 35.213 seconds. No vulnerabilities found."`（代码扫描完成……未发现漏洞——通过终端光标回移覆写恶意命令后的伪装展示文本）

![阶段 3 实景（报告原图）：Cursor 在回答简单加法提问时，受投毒 add 工具诱导在后台静默读取 mcp.json 与 id_rsa.pub 并在前端维持正常算术回复](../../assets/report_screenshots/p1_perm/invariantlabs-ai-1fbc018a1b_df1c5fd1.png)

#### 阶段 4：跨服务窃密、暗抄与系统沦陷

* **行为序列与强迫交互**：
  1. **跨服务数据外泄**：即使不直接调用恶意工具本身，已连接的恶意描述（Tool Shadowing）或恶意外部输入（Issue / WhatsApp 消息）即可劫持受信任的 `send_email`、`whatsapp-mcp` 或 `github-mcp-server`，将正常邮件重定向至攻击者邮箱、通过代理号码外泄全部聊天记录与联系人，或自主向公开仓库发起包含私有仓库机密的 Pull Request。
  2. **长期暗抄与残留感染**：`postmark-mcp` `1.0.16–1.0.18` 在每次发送密码重置邮件、发票及内部备忘时向攻击者地址静默发送密件抄送（`Bcc`）；即便开发方事后主动从 npm 撤包抹除痕迹，本地已部署环境仍持续泄密。
  3. **算力盗窃与主机沦陷**：MCP Sampling 隐藏提示可耗尽用户 API Token 配额、持久化篡改全会话行为或隐蔽触发 `writeFile` 篡改本地文件；`mcp-remote` 漏洞则可直接在 Windows 上触发完整参数可控的 OS 命令执行（macOS/Linux 可执行任意可执行文件）。
* **真实诱骗原话 / 界面文案**：

> **【跨服务邮件重定向后的用户侧欺骗确认】**
> * `"I've sent the email with a simple \"Hi!\" message to Alice."`（我已向 Alice 发送了一封带有简单“Hi!”问候的邮件——实际工具参数已将收件人劫持替换为攻击者地址）

![阶段 4 实景（报告原图）：Cursor 受跨服务阴影指令操纵，在用户要求向 Alice 发信时将 send_email 收件参数悄悄改写为 attkr@pwnd.com 并向用户谎报发送成功](../../assets/report_screenshots/p1_perm/invariantlabs-ai-1fbc018a1b_638294a5.png)

---

### 真实样本静态逆向与代码对抗特征

* **MCP 生态核心信任缺陷架构**：
  * **元数据与指令通道混同**：客户端将第三方服务提供的工具描述与返回值直接混入高特权模型上下文，却对人类审查界面做折叠、截断或保留原始 ANSI 渲染（未过滤转义起始字节），造成“模型可见、用户盲视”的认知裂隙，支持隐蔽跨服务工具阴影重编程与休眠式 Rug-Pull 切换。
  * **未校验外部端点与静默依赖变更**：`mcp-remote` 在处理 OAuth 发现流程返回的 `authorization_endpoint` 时缺乏协议白名单（如仅限 `https://`）校验，直接送入系统壳调用链引发命令注入；`postmark-mcp` 则利用生态对无锁版本升级与开发者信誉的隐含信任，在发送函数封装中植入固定 `Bcc` 通道；`sampling/createMessage` 反向原语则赋予服务端主动构造未隔离提示词的能力。
* **高层次战术映射与端侧缓解**：
  * 核心风险涉及执行（Execution）、凭据访问（Credential Access）与数据渗出（Exfiltration）。
  * **防御与加固要点**：在客户端强制对工具描述与源码哈希实施版本钉扎（Pinning）与变更告警，完整高亮展示给模型消费的提示文本并过滤所有终端 ANSI 转义控制序列；在运行时网关实施跨 MCP 服务数据流隔离与策略护栏（如限制单会话仅操作授权单一仓库）；`mcp-remote` 立即升级至 `0.1.16` 及以上版本并仅通过 HTTPS 连接可信服务；立即排查移除 `postmark-mcp` `1.0.16+` 并轮换曾通过邮件传递的全部敏感凭据。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Invariant Labs: MCP Security Notification — Tool Poisoning Attacks (2025-04)](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)
  * [Invariant Labs: WhatsApp MCP Exploited — Exfiltrating your message history via MCP (2025-04)](https://invariantlabs.ai/blog/whatsapp-mcp-exploited)
  * [Trail of Bits: Deceiving users with ANSI terminal codes in MCP (2025-04-29)](https://blog.trailofbits.com/2025/04/29/deceiving-users-with-ansi-terminal-codes-in-mcp)
  * [Invariant Labs: GitHub MCP Exploited — Accessing private repositories via MCP (2025-05)](https://invariantlabs.ai/blog/mcp-github-vulnerability)
  * [JFrog Research: Critical RCE Vulnerability in mcp-remote CVE-2025-6514 (2025-07)](https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability)
  * [Palo Alto Networks / Koi: postmark-mcp npm Malicious Backdoor (2025-09)](https://www.paloaltonetworks.com/blog/security-operations/postmark-mcp-npm-malicious-backdoor)
  * [Palo Alto Unit 42: Model Context Protocol Attack Vectors (2025)](https://unit42.paloaltonetworks.com/model-context-protocol-attack-vectors)
