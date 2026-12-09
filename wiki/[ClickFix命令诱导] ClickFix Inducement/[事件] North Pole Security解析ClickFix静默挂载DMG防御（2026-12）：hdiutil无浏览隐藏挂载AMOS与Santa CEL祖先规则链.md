# [事件] North Pole Security解析ClickFix静默挂载DMG防御（2026-12）：hdiutil无浏览隐藏挂载AMOS与Santa CEL祖先规则链

* **攻击类型**：macOS 终端粘贴诱导与隐藏磁盘镜像投递（ClickFix 配合 `hdiutil -nobrowse` 静默挂载执行）
* **活跃时间与地区**：2026-12-03（North Pole Security Santa Advent 2026 Day 3 发布，援引 Palo Alto Networks Unit 42 2026 年 6 月披露案例） · 全球 macOS 终端 · 定量指标：原文未披露具体在野感染数量或涉案金额
* **涉事软件与样本**：恶意家族：`Atomic Stealer (AMOS)`（卷内自签名/无 Team ID 载荷）；滥用系统二进制与路径：`hdiutil`（`platform:com.apple.hdiutil`）、`diskutil`（`platform:com.apple.diskutil`）、系统 Shell（`platform:com.apple.zsh`、`platform:com.apple.bash`、`platform:com.apple.dash`、`platform:com.apple.ksh`、`platform:com.apple.csh`）、`/tmp` 与 `/Volumes/`、凭据窃取辅助工具 `osascript` 与 `dscl`；合法对照工具：Homebrew、Sparkle、AutoPkg；防御体系：Santa `2026.3+` 与 Workshop（CEL 祖先规则与 `/Volumes/` 兜底规则）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 CAPTCHA 页面诱导终端粘贴单行命令

* **行为序列与强迫交互**：
  1. 钓鱼页面伪装为人机验证（CAPTCHA）弹窗，诱导 macOS 受害者复制指定单行命令并粘贴至 Terminal 执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假 CAPTCHA 验证页面要求用户将特定命令粘贴至 Terminal 运行以完成验证（`"a fake CAPTCHA page that has you paste a command into Terminal"`）。

#### 阶段 2：下载 DMG 至 `/tmp` 并以 `-nobrowse` 隐身挂载

* **行为序列与强迫交互**：
  1. 交互式 Shell（如 `zsh`、`bash` 等）执行粘贴命令，将恶意 `.dmg` 磁盘镜像静默下载至 `/tmp` 目录。
  2. 随即调用 `hdiutil attach -nobrowse` 将镜像挂载至 `/Volumes/`；`-nobrowse`（或 `diskutil` 的 `-b` 参数）使挂载卷完全不在 Finder 桌面与侧边栏显示，避免传统 DMG 弹窗引起用户怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：直接启动隐藏卷内自签名 AMOS 窃密载荷

* **行为序列与强迫交互**：
  1. 命令紧接着启动隐藏挂载卷中携带的应用程序——一个采用自签名（无官方 Team ID）的 `Atomic Stealer (AMOS)` 家族窃密木马，进一步借助 `osascript` 与 `dscl` 等工具收割用户登录凭据及敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Santa 2026.3+ CEL 祖先进程与 `/Volumes/` 无 Team ID 双层阻断

* **行为序列与强迫交互**：
  1. 鉴于 Homebrew、Sparkle 与 AutoPkg 等合法工具也会使用 `-nobrowse` 挂载镜像，但它们直接拉起 `hdiutil`/`diskutil` 而非由交互式 Shell 派生，因此采用 Santa `2026.3+` CEL 规则校验 `euid != 0`（放行 root 级 MDM 部署）与直接父进程签名标识，精准切断 Shell 触发的隐身挂载。
  2. 针对仍处于 Monitor 模式（未全面启用 Lockdown 模式阻断未知二进制）的主机，补充针对 `/Volumes/` 路径下非平台且无 Team ID 二进制的兜底拦截规则（并通过 Workshop 标签限定作用域以避免影响研发外接盘）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Santa 2026.3+ CEL 祖先进程规则**：同时核查运行权限、挂载隐身参数及父进程 `signing_id`（防止攻击者将系统 Shell 复制到其他路径以逃避路径匹配）：
```cel
// SIGNINGID platform:com.apple.hdiutil and platform:com.apple.diskutil
euid != 0 &&
args.exists(a, a.lowerAscii() in ['attach', 'mount']) &&
args.exists(a, a.lowerAscii().contains('nobrowse') || a == '-b') &&
ancestors.size() > 0 &&
ancestors[0].signing_id in [
    'platform:com.apple.zsh',
    'platform:com.apple.bash',
    'platform:com.apple.dash',
    'platform:com.apple.ksh',
    'platform:com.apple.csh'
] ? BLOCKLIST : ALLOWLIST
```
* **Monitor 模式 `/Volumes/` 兜底阻断规则**：拦截从挂载卷直接运行的未签名、临时签名或自签名窃密应用，实际部署建议配合 Workshop 标签限定适用主机组以兼顾合法 U 盘与网络共享使用场景：
```cel
path.startsWith('/Volumes/') && !target.is_platform_binary && target.team_id == '' ? BLOCKLIST : UNSPECIFIED
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix that mounts a disk image silently | Santa Advent 2026 Day 3 - North Pole Security](https://northpole.security/advent/2026/3)
