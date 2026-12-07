# [事件] North Pole Security 解析 ClickFix 静默挂载 DMG 防御（2026-12）：`hdiutil` 无浏览隐藏挂载 AMOS 与 Santa CEL 祖先规则链

- **追踪批次**：`Hop-186B`
- **涉及地区**：全球（macOS 企业与个人桌面终端）
- **披露/更新时间**：2026-12-03
- **§0 准入自检**：符合 §0：完整还原假 CAPTCHA ClickFix 诱导终端粘贴单行命令下载 DMG 至 `/tmp`、调用 `hdiutil attach -nobrowse` 隐藏 Finder 挂载痕迹并直接启动卷内自签名 AMOS 窃密木马的四阶段链，并给出可落地的 Santa CEL 祖先进程与 `/Volumes/` 无 Team ID 兜底阻断规则。

## 1. 机制与诱骗面综述

2026 年 12 月 3 日，North Pole Security 在 Santa Advent 2026 Day 3 专栏中深度拆解 Unit 42 捕获的“ClickFix 静默挂载 DMG”攻击链及端侧精细化拦截方案。该攻击通过伪造 CAPTCHA 页面诱导 macOS 用户向 Terminal 粘贴单行命令，后台静默下载恶意 `.dmg` 至 `/tmp`，随即调用 `hdiutil attach -nobrowse` 使其在 Finder 桌面与侧边栏完全隐身挂载，再直接运行卷内自签名的 Atomic Stealer（AMOS）窃密木马。由于 Homebrew、Sparkle 与 AutoPkg 等合法工具也会使用 `-nobrowse` 隐藏挂载，文章给出基于 Santa 2026.3+ CEL 规则的精准区分方案：利用 `ancestors` 进程血缘拦截“父进程为 `zsh`/`bash` 等交互式 Shell 且非 root 执行的 `hdiutil`/`diskutil` 隐藏挂载”，并辅以阻断 `/Volumes/` 路径下无 Team ID（未签名/自签名）应用的兜底规则。

## 2. 端侧四阶段交互链

1. **入口诱骗（假 CAPTCHA ClickFix 粘贴单行命令）**：钓鱼页伪装人机验证弹窗诱导受害者复制单行 Shell 命令并粘贴至 Terminal 执行。
2. **隐藏落地与无痕挂载（`/tmp` + `hdiutil attach -nobrowse`）**：命令将恶意磁盘镜像拉取至 `/tmp`，利用 `hdiutil attach -nobrowse` 静默挂载至 `/Volumes/` 且不在 Finder 显示任何磁盘图标，消除视觉警觉。
3. **运行卷内自签名 AMOS 窃密载荷**：直接从隐藏挂载卷启动自签名/临时签名的 Atomic Stealer 载荷，绕过传统双击下载 DMG 的 Gatekeeper 视觉交互流程并收割凭据。
4. **Santa CEL 祖先进程 + `/Volumes/` 无 Team ID 双层阻断**：在放行 Homebrew/Sparkle 与 root MDM 合法挂载的同时，精准封堵 Shell 派生的非 root 隐藏挂载及挂载卷内任意无 Team ID 应用启动。

## 3. 核心要点提炼

- **`hdiutil attach -nobrowse` 彻底消除传统假 DMG 的 Finder 桌面露出**：让受害者在粘贴命令后完全看不到任何磁盘挂载动画或安装窗口。
- **精准区分合法工具（Homebrew/Sparkle/MDM）与恶意 Shell 单行命令**：利用 `euid != 0` 与 `ancestors[0].signing_id` 锁定交互式 Shell 父进程，实现零误杀拦截。
- **`/Volumes/` 路径无 Team ID 兜底规则直击自签名/临时签名窃密木马**：即便隐藏挂载未被拦截，卷内未公证无 Team ID 二进制仍会在执行瞬间被阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：部署 Santa CEL 规则拦截非 root 状态下由 `zsh`/`bash`/`dash`/`ksh`/`csh` 派生的 `hdiutil attach -nobrowse` 与 `diskutil mount -b`，并启用 `/Volumes/` 下无 Team ID 二进制兜底封禁。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控 `/tmp/*.dmg` 写入后紧随隐藏挂载至 `/Volumes/` 并启动自签名 Mach-O 读取 Keychain 与浏览器数据的完整行为链。
- **page-tagger（端侧界面意图分类）**：在浏览器端拦截伪造 CAPTCHA 诱导复制 `hdiutil`/`curl` 单行命令至终端的 ClickFix 页面。
- **3B Agent（端侧多模态语义研判）**：解析剪贴板与终端命令中同时出现远程下载、`hdiutil attach -nobrowse` 与运行 `/Volumes/` 载荷的组合，即刻阻断并提示隐蔽 DMG 窃密骗局。

## 5. 一手验证来源

- [ClickFix that mounts a disk image silently | Santa Advent 2026 Day 3 - North Pole Security](https://northpole.security/advent/2026/3)
