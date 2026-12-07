# [事件] SANS ISC 在 macOS 27.0 实机拆解 Macfinger 载荷（2026-09）：分架构 arm64 载荷落地 `securityd` 缓存与 AMOS 差异分析

- **追踪批次**：`Hop-177B`
- **涉及地区**：全球（macOS 27.0 Golden Gate 实机分析，SANS ISC Diary 33368）
- **披露/更新时间**：2026-09-25
- **§0 准入自检**：满足 §0 准入要求：基于 SANS ISC 在 macOS 27.0（Golden Gate）物理机上的实机感染分析，揭示 Macfinger ClickFix 区别于 AMOS 通用胖二进制的分架构下发机制及伪装 `/Library/Caches/com.apple.securityd/` 落盘路径。

## 1. 机制与诱骗面综述

2026 年 9 月 25 日，SANS ISC 研究员 Brad Duncan 在运行 **macOS 27.0（Golden Gate）** 的物理机上完整复现了 **Macfinger ClickFix** 感染链（Diary 33368），并明确指出该窃密木马并非早期误判的 Atomic macOS（AMOS）变种：不同于 AMOS 采用包含 arm64 与 x86_64 的通用胖二进制安装器，Macfinger 的一阶段 Shell 加载器会根据受害者主机芯片架构分别精准下发独立的 arm64 或 x86_64 Mach-O 载荷，在数据采集、外传协议与持久化机制上均自成体系，并将载荷伪装为系统安全守护组件保存于用户 `/Library/Caches/com.apple.securityd/` 目录。

## 2. 端侧四阶段交互链

1. 阶段 1（假验证域名剪贴板注入）：受害者访问 Macfinger 仿冒验证页，网页脚本将恶意终端指令静默写入系统剪贴板并弹出粘贴指引。
2. 阶段 2（Terminal 粘贴触发分架构加载器）：受害者在 macOS 27.0 终端粘贴运行后，指令经 `?force=1` 拉取 Shell 加载脚本并探测本机芯片架构。
3. 阶段 3（伪装 `com.apple.securityd` 缓存落盘）：加载器下载匹配架构的独立 Mach-O 二进制，伪装苹果安全服务名称写入用户 `/Library/Caches/com.apple.securityd/` 目录。
4. 阶段 4（独立窃密与外传执行）：在无需 AMOS 常见假 DMG 流程的情况下直接展开凭据与敏感文件采集外传。

## 3. 核心要点提炼

- 确认全新独立 macOS 窃密家族：在采集、外传、持久化与单架构二进制下发上均与 AMOS 截然不同，避免防御方套用旧 AMOS 规则漏报。
- macOS 27.0 Golden Gate 实战检验：证明 ClickFix 社工路径即便在新一代 macOS 27.0 上仍能借用户亲手执行绕过常规下载隔离。
- 高频仿冒苹果安全组件目录：`/Library/Caches/com.apple.securityd/` 极具欺骗性，是端侧猎杀的关键路径特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立针对用户缓存目录中仿冒 `com.apple.securityd`、`com.apple.update` 等系统名称但无 Apple 官方签名可执行文件的实时监控与阻断规则。
- **HSDR（高敏权限动态收敛）**：在 macOS 27.0+ 终端严格限制终端子进程从外部 IP 直接下载并执行未公证单架构 Mach-O 二进制。
- **page-tagger**：在浏览器前置层识别 Macfinger 风格假人机验证页与剪贴板强制写入行为。
- **3B Agent**：结合网页剪贴板注入、终端异常架构探测脚本与用户缓存目录可疑二进制落盘，第一时间拦截执行。

## 5. 一手验证来源

- [A Closer Look at Malware From the Macfinger ClickFix Campaign - SANS ISC](https://isc.sans.edu/diary/33368)
