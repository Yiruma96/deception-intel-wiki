# [事件] The Hacker News 披露微软追踪 MacSync Stealer（2026-08）：30 余轮换域名、`zsh` ClickFix 与 `osascript` 全量窃密链

- **追踪批次**：`Hop-169B`
- **涉及地区**：全球（macOS 终端，Microsoft Defender Experts 追踪）
- **披露/更新时间**：2026-08-19
- **§0 准入自检**：满足 §0 准入要求：聚焦 Microsoft Defender Experts 关联 30+ 轮换域名的 MacSync Stealer，涵盖交互式 `zsh` 终端 ClickFix 诱骗、`osascript` 执行与钥匙串/浏览器/开发凭据全量收割链。

## 1. 机制与诱骗面综述

2026 年 8 月 19 日，The Hacker News 报道 Microsoft Defender Experts 通过关联进程父子链、命令行特征与网络外发模式，将超过 **30 个轮换域名**归因至活跃 macOS 窃密木马 **MacSync Stealer**。该木马典型以 ClickFix 社工诱骗起始，诱导受害者在交互式 `zsh` 终端粘贴执行命令，借系统自带 `curl`、`base64`、`gunzip` 与 `osascript` 绕过常规下载校验，全面收割 macOS 钥匙串、浏览器凭据与 Cookie、Apple Notes、SSH 密钥、AWS 凭证及 Kubernetes 配置，并打包分片外传后清理痕迹。

## 2. 端侧四阶段交互链

1. 阶段 1（ClickFix 交互式终端诱骗）：受害者在伪造验证页或软件修复页的引导下，复制恶意指令并粘贴至交互式 `zsh` 终端中执行，直接绕过浏览器下载隔离（Quarantine）防线。
2. 阶段 2（原生工具链无文件拉取）：终端命令调用系统自带 `curl` 从轮换域名的 `/curl/` 路径拉取载荷，并利用 `base64`/`gunzip` 解码后交由 `osascript` 启动 AppleScript 辅助执行。
3. 阶段 3（全量个人与开发资产收割）：脚本结合弹窗套密或原生系统工具，集中采集 macOS 钥匙串、主流浏览器凭据与会话 Cookie、Apple Notes、SSH 密钥、AWS 及 Kubernetes 配置文件。
4. 阶段 4（临时打包分片外传与自清）：在 `/tmp/sync*` 暂存并压缩为 `/tmp/osalogging.zip`，通过 `curl` HTTP PUT 分片上传后立即删除临时压缩包与锁文件以消除痕迹。

## 3. 核心要点提炼

- 交互式 `zsh` 绕过隔离标记：经由 ClickFix 引导用户在终端手动粘贴运行，使后续 `curl` 拉取的载荷天然免受浏览器 Quarantine/Gatekeeper 拦截。
- 面向开发者的高价值收割：除常规浏览器与钥匙串外，精准覆盖 Apple Notes、SSH、AWS 与 Kubernetes 配置，对企业云资产威胁极大。
- 行为关联胜过域名封禁：攻击者频繁轮换 30+ 域名，必须依靠“交互式终端 -> `curl`+解码 -> `osascript` -> 敏感目录打包外传”的行为链检测。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“交互式 `zsh` 启动 `curl` 拉取并解码执行 -> `osascript` 触发密码弹窗或遍历钥匙串/浏览器/云密钥目录 -> `/tmp` 打包外传”的 macOS 窃密行为图谱。
- **HSDR（高敏权限动态收敛）**：对终端子进程跨目录批量读取浏览器凭据库、Apple Notes 与 `~/.ssh`/`~/.aws`/`~/.kube` 实施细粒度访问告警与阻断。
- **page-tagger**：在浏览器前置层精准识别“复制命令打开 Terminal 粘贴运行以完成验证/安装”的 ClickFix 诱骗网页卡片。
- **3B Agent**：结合网页剪贴板复制事件、终端异常解码子进程链与敏感凭据目录打包行为，在数据分片外发前即时熔断。

## 5. 一手验证来源

- [Microsoft Links 30+ Rotating Domains to MacSync Stealer Infrastructure - The Hacker News](https://thehackernews.com/2026/08/microsoft-links-30-rotating-domains-to.html)
