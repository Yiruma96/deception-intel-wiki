# [事件] CSA 研究报告披露 AI 共享对话信任武器化（2026-05）：Google 广告跳转 `claude.ai` 假苹果指南与 MacSync 无文件绕过链

- **追踪批次**：`Hop-179B`
- **涉及地区**：全球（macOS 桌面与企业云端用户）
- **披露/更新时间**：2026-05-12
- **§0 准入自检**：符合 §0：完整涵盖 Google 广告合法域名信任背书、`claude.ai` 共享对话仿冒“Apple Support”分步安装指南诱导粘贴 Base64 终端命令、纯内存多态 gzip 脚本绕过 Gatekeeper 及 MacSync 窃密全链。

## 1. 机制与诱骗面综述

2026 年 5 月 12 日，云安全联盟（Cloud Security Alliance, CSA）AI 安全倡议发布研究报告，系统剖析攻击者将主流 AI 平台共享对话链接武器化的 macOS 恶意广告战役。攻击者购买 Google 搜索广告，其展示的目标域名完全是合法可信的 `claude.ai`，将受害者直接引导至仿冒“Apple Support”官方排查指南的公开共享对话页，诱导用户在 Terminal 粘贴 Base64 编码命令。该命令在内存中直接执行服务端按次动态生成的多态 gzip 压缩脚本，彻底绕过 Gatekeeper 文件检查与静态哈希检测，最终部署 MacSync MaaS 窃密木马收割八大类核心凭据。

## 2. 端侧四阶段交互链

1. **入口信任劫持（Google 广告 + 合法 `claude.ai` 域名）**：攻击者投放针对 macOS 排障或软件安装关键词的 Google 广告，点击后跳转至真实 `claude.ai` 托管的共享对话，彻底消除用户依赖“检查网址域名真伪”的传统防线。
2. **权威话术诱导（仿冒“Apple Support”终端修复步骤）**：共享对话内容精心编排为官方技术支持口吻，指导非技术背景的 Mac 用户复制一段 Base64 混淆命令并粘贴到 Terminal 执行。
3. **纯内存多态绕过（脱离 Gatekeeper 视野）**：粘贴的命令拉取 gzip 压缩 Shell 脚本并在内存中直接解压执行；攻击服务器对每次请求生成唯一混淆变体，既规避文件哈希查杀，又因无落地安装包而完全绕开 Gatekeeper 检查。
4. **八大类资产全量收割（MacSync MaaS）**：载荷落地后系统性窃取浏览器凭据与会话 Cookie、macOS 钥匙串条目、SSH 私钥、云厂商凭据文件、加密钱包助记词/私钥及 Shell 历史记录等八类高敏数据。

## 3. 核心要点提炼

- **合法 AI 平台域名使 URL 识假彻底失效**：继 2025 年底滥用 ChatGPT 与 Grok 共享对话投递 AMOS 之后，2026 年 5 月进一步扩展至 `claude.ai`，且被独立证实存在多套并行仿冒基础设施。
- **按次多态 + 纯内存 gzip 执行双杀静态检测与 Gatekeeper**：服务端实时变异载荷哈希并避免触发磁盘下载隔离属性，令传统防病毒与系统门卫双双失明。
- **内容级意图识别成为唯一有效前置信号**：当域名与 HTTPS 证书均完全合法时，只有识别“网页聊天界面指示复制 Base64 终端命令”的语义异常才能前置阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立针对 AI 平台公开共享链接（`/share/`）引流后短时间内终端执行 `curl | gunzip | sh` 或 `base64 -d | bash` 的跨进程行为规则。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控终端直接管道执行内存解压脚本并随后访问 `~/.ssh`、云 CLI 凭据目录、Shell 历史与 Keychain 的高危序列。
- **page-tagger（端侧界面意图分类）**：在浏览器内容层直接识别托管于合法域名（含 AI 共享页、文档协作页）中伪装“官方支持指南”并诱导复制混淆终端命令的 ClickFix 话术块。
- **3B Agent（端侧多模态语义研判）**：打破“合法域名即安全”盲区，直接对页面图文指令与剪贴板 Base64 解码结果进行语义审计，即时向用户揭露假冒官方安装命令骗局。

## 5. 一手验证来源

- [AI Chat Trust Weaponized in Mac Malvertising Campaign - Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-platform-url-trust-weaponized-malvertis/)
