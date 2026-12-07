# [事件] Darktrace披露macOS AppleScript滥用钓鱼行动（2026-02）：社工诱导TCC绕过失败、LaunchAgents持久化与隐藏Node.js模块化加载链

- **追踪批次**：`Hop-159B`
- **涉及地区**：全球
- **披露/更新时间**：2026-02
- **§0 准入自检**：Darktrace 2026-02-05一手威胁报告拆解针对macOS用户的多阶段钓鱼活动：借社工诱导执行恶意AppleScript并企图滥用TCC隐私权限，同时通过LaunchAgents持久化并向~/.nodes目录落地模块化Node.js加载器分架构拉取远控载荷，精准映射M1+M3+M4复合macOS诱骗链。

## 1. 机制与诱骗面综述

依据Darktrace 2026年2月5日发布的《AppleScript Abuse: Unpacking a macOS Phishing Campaign》调查报告：面对macOS日益收紧的SIP与Gatekeeper防线，攻击者转向以社工诱导配合原生AppleScript脚本触发多阶段感染。该行动首先诱导受害者运行伪装的脚本或下载载荷，尝试探测并滥用macOS TCC隐私授权（报告特别指出，现代macOS已对TCC数据库重载实施更严格的完整性校验，且在MDM纳管设备上MDM策略会直接覆盖本地TCC）；随后恶意脚本与C2交互解码Base64指令，按CPU架构（Intel/Apple Silicon）拉取并存储模块化Node.js载荷至隐藏目录`~/.nodes`，同时写入用户级`LaunchAgents`实现重启持久化与持续数据窃取。

## 2. 端侧四阶段交互链

1. 受害者点击钓鱼链接或下载伪装文档/更新包，在社工提示引导下手动触发恶意AppleScript执行以绕过Gatekeeper自动拦截 → 2. 恶意AppleScript尝试弹出欺骗性交互提示索取权限与凭证，并探测本地TCC访问边界 → 3. 脚本向C2请求并解码Base64二阶段载荷，在用户主目录隐蔽创建`~/.nodes`并按本机架构拉取Node.js模块化窃密与执行组件 → 4. 恶意载荷写入`~/Library/LaunchAgents`建立持久化，在后续每次登录自动连接C2回传敏感文件与凭据

## 3. 核心要点提炼

> 社工驱动AppleScript绕过Gatekeeper + 隐藏目录`~/.nodes`模块化Node.js载荷 + `LaunchAgents`持久化已成为避开传统Mach-O静态特征的新型macOS轻量化感染范式。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

macOS端侧HSDR应结合Endpoint Security严密监控`osascript`子进程发起`curl`/Base64解码并在用户家目录写入隐藏可执行目录（如`~/.nodes`）及`LaunchAgents`的行为链；SG与3B Agent需对诱导双击或终端运行外部脚本的钓鱼页与文档触发强阻断，并借助企业MDM统一收紧TCC基线。

## 5. 一手验证来源

- [AppleScript Abuse: Unpacking a macOS Phishing Campaign - Darktrace](https://www.darktrace.com/blog/applescript-abuse-unpacking-a-macos-phishing-campaign)
