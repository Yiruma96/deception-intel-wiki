# [事件] ESET 发布 AI 对话与智能体端侧防骗架构（2026-10）：跨 macOS 与 Android 扫描 LLM 恶意脚本及下载拦截链

- **追踪批次**：`Hop-183B`
- **涉及地区**：全球（跨 macOS / Android / iOS / Windows 个人与企业终端）
- **披露/更新时间**：2026-10-28
- **§0 准入自检**：符合 §0：针对 2026 年爆发的 AI 共享对话钓鱼、LLM 投毒脚本生成与恶意 AI Agent 自动化下载，给出覆盖 macOS、Android、iOS 与 Windows 的“AI 对话安全 + AI 智能体安全”端侧前置拦截防线。

## 1. 机制与诱骗面综述

2026 年 10 月 28 日，ESET 发布针对 AI 赋能新型诈骗与终端攻击的端侧防护架构解析。面对攻击者借 ChatGPT/Gemini/Copilot 等大模型对话投递钓鱼链接、生成恶意终端脚本（如 macOS ClickFix 命令）以及操纵 AI Agent 自动下载恶意载荷的严峻态势，ESET 在跨平台（macOS、Android、iOS、Windows）安全体系中推出了两项核心端侧能力：其一为“AI 对话安全（AI Conversation Security）”，在用户与主流 LLM 交互时实时扫描对话回复中的外部 URL 与生成的代码脚本，在点击或运行前预警钓鱼与恶意代码；其二为“AI 智能体安全（AI Agent Security）”，在 AI Agent 发起文件下载、脚本执行或外联前完成前置安全审查，补齐传统杀软对 AI 交互入口的盲区。

## 2. 端侧四阶段交互链

1. **入口风险转移（AI 聊天与 Agent 成为新投递面）**：诈骗与木马投递不再仅来自传统网页与邮件，而是大量隐藏于 AI 共享对话链接、投毒提示词诱导生成的 Shell/AppleScript 脚本及 AI Agent 自动拉取的外部资源中。
2. **对话层实时扫描（AI Conversation Security）**：端侧防护直接介入用户与 ChatGPT 等主流大模型的交互层，主动检测回复文本中的钓鱼/恶意 URL 及可执行代码片段，在用户复制粘贴前发出风险告警。
3. **执行前智能体门禁（AI Agent Security）**：当本地 AI Agent 试图访问外部 URL、下载第三方依赖或运行脚本时，端侧代理安全模块在执行前拦截不安全文件与可疑外联。
4. **跨四端统一闭环防御**：将同一套 AI 交互防骗能力同步落地至 macOS、Android、iOS 与 Windows 终端，对抗跨平台 ClickFix 与金融诈骗链。

## 3. 核心要点提炼

- **防护边界正式前移至 LLM 对话框与 AI Agent 工具调用层**：有效直击 `claude.ai`/`chatgpt.com` 共享链接投毒与 AI 诱导生成恶意命令的新型 ClickFix 变体。
- **兼顾 URL 信誉扫描与生成脚本静态语义审查**：即便回复文本来自可信大模型官网域名，也能精准捕获内嵌的恶意下载与提权脚本。
- **与 `page-tagger` + `3B Agent` 端侧防护理念高度同构**：均强调在用户点击、复制粘贴或 Agent 执行前完成语义级风险阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立面向主流 LLM 对话内容与 AI Agent 下载目录的恶意脚本特征库，重点拦截伪装排查步骤的 `curl | sh`/`osascript` 单行指令与恶意 APK 链接。
- **HSDR（高危行为动态审计）**：对本地 AI Agent 进程发起的文件写入、子进程派生（Terminal/Shell/ADB）与未知外部域名下载实施执行前沙箱与策略拦截。
- **page-tagger（端侧界面意图分类）**：在浏览器 AI 对话窗口与共享对话页实时识别诱导复制执行混淆命令或下载未签名安装包的危险代码块。
- **3B Agent（端侧多模态语义研判）**：对 LLM 输出中的可执行脚本与外部链接开展本地意图复核，在用户复制进终端或点击下载前给出明确风险拆解与阻断。

## 5. 一手验证来源

- [AI-aided scams are here. And ESET comes up with tools to stop them - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/ai-aided-scams/)
