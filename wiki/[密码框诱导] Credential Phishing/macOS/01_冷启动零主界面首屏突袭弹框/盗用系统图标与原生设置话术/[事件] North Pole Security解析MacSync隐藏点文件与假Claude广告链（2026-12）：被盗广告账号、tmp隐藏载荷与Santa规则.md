# [事件] North Pole Security解析MacSync隐藏点文件与假Claude广告链（2026-12）：被盗广告账号、tmp隐藏载荷与Santa规则

* **攻击类型**：macOS 信息窃密木马（`MacSync` / `AMOS` 关联投递链） / 滥用被盗 Google Ads 广告诱导开发者执行 ClickFix 单行命令与 JXA + 公共 iCloud 日历管道执行及 `/tmp` 隐藏点文件落地
* **活跃时间与地区**：2026 年 9 月（Kaspersky 捕获 `MacSync` iCloud 日历与 `/tmp` 点文件链）、2026 年 11 月 19 日（Cato CTRL 披露假 Claude Code / Codex / Homebrew Google 恶意广告链，溯源覆盖 2026 年 8–9 月调查节点）及 2026 年 12 月（North Pole Security Santa Advent 2026 收录并发布防御规则） · 全球搜索 AI 编码助手的 macOS 开发者与加密货币持有者 · 覆盖 **14 个恶意域名**（Workshop DNS 阻断清单）、多条独立载荷投递链及多个样本哈希（详见下述枚举；原文未披露具体受害人数或涉案金额）
* **涉事软件与样本**：
  * 恶意家族与诱饵品牌：`MacSync`（Objective-C 后门 + Swift 窃密模块）及 `Atomic macOS Stealer (AMOS)` 关联投递链；冒充 `Claude Code`、`OpenAI Codex`、`Homebrew`、虚假加密钱包 `Toria` 及虚假应用 `DayNote`
  * North Pole Workshop `Fake_developer_tool_ads` 规则封禁的 14 个恶意域名：`parentpreneurx[.]com`、`vine-96[.]com`、`grove-satin[.]com`、`basequill9[.]com`、`stride25[.]com`、`plume-compass[.]com`、`homebrexwin[.]com`、`storageprofiler[.]com`、`claude-tools[.]com`、`kmtxyn[.]com`、`codex-notes[.]com`、`swiftsaverfin[.]com`、`nomeibrew[.]com`、`pirloz[.]com`（另有 `MacSync` 关联域 `caldav.icloud[.]com`、`gateway.icloud[.]com`、`toria[.]app`、`warpcast[.]asia`、`docsend.appstore[.]com[.]mx`、`toria.apple03cloudstore[.]com`）
  * 端侧落地路径与伪装体：`/tmp/helper`、`/tmp/.sys-<16位随机数字>`（`MacSync` 隐藏点文件）、`~/Library/Application Support/com.apple.finder.cloud/Finder.app/Contents/MacOS/C8CB130D`（JXA 构建假 `Finder.app`，标记文件 `.brewhome`）、`$HOME/Library/Application Support/System`、LaunchAgent `com.apple.finder.agent`、`.ZSHRC` 与全局 Git hook 注入 `.repair-run`
  * 已披露样本 SHA-256（Cato CTRL 报告）：Claude 载荷 `sample.bin` `fcb74c3c5134a97b5bc90b2e0bad67a8e3044f769f844313e21069c7480d97cd`、ARM64 `48db5d715c583b4495ee1e3095f097ed9bc04625e4516e1fa437fcb374fec249`、x86_64 `1f252b86edddda142a69cf9059b67a4aa842f7fd8aedbfdd6937850138e3a63e`；JXA 加载器 `780877f5f10a45a21c919ff3ebf8624ac69561afb287acdce3013648983b5bb7`、`C8CB130D` 父体 `36d7659398de3c7e22652835316db5b20549e010c1460038c3bf368a7d00767c`（ARM64 `d3dfa772a1f13445016981cdd8b340ede45f35edc3964079dc025974f745befb` / x86-64 `8b102288e25f98666dd2ccfdc26fb37ab17454488e997f496923c3f65983b499`）；DayNote 最终载荷 `9732efd486aee9ccf668f263fcdacda9c3e2d78d8d5e82bf8ee11c98500f4431`；无关联本地单包报告

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

*(注：本档案对应本地语料快照 `northpole-security-705709044e/source.md` 在 Day 4 标题下收录了同专栏 Day 1 针对假 Claude/Codex/Homebrew 恶意广告的 Cato Networks 报告解析，以下完整还原 Day 4 的 `MacSync` 公共 iCloud 日历与 `/tmp` 隐藏点文件链，并保留该快照内的假 Claude 恶意广告投递链与 14 域封禁详情。)*

#### 阶段 1：被盗 Google Ads 广告狙击开发者搜索与假应用引导下载

* **行为序列与强迫交互**：
  1. **假开发者工具广告链**：攻击者利用疑似被盗或被滥用的合法企业 Google Ads 账号（例如健康营养类企业账号下混发带健康文案残片的恶意 Codex 广告），在 macOS 开发者搜索 `"claude code mac download"`、Codex 或 Homebrew 时投放置顶赞助链接，经 Google `/url` 重定向（部分含 `source=gmail` 跟踪参数）与流量伪装分流至 `parentpreneurx[.]com`、`codex-notes[.]com`、`homebrexwin[.]com`、`storageprofiler[.]com` 等高仿安装指导页。
  2. **`MacSync` 隐藏点文件链**：攻击者通过 X 与 Telegram 推广虚构的多链加密钱包 `Toria` 等伪装应用，诱导用户访问 `toria[.]app` 下载恶意 `.dmg` 并启动内含的 `.APP` 加载器。
* **真实诱骗原话 / 界面文案**：

> **【搜索诱饵关键词】**
> * `"claude code mac download"`（触发假 Claude Code 置顶赞助广告的高频搜索词）
>
> **【原文转述话术】**
> * 假 Claude 安装页面将恶意命令包装成开发者日常习惯的单行安装指令诱导复制执行，命令表面先展示 Apple App Store 或 `brew.sh` 官方地址以降低戒心，实则同时解码并拉取远程加密脚本；`nomeibrew[.]com` 设置接口亦将 Base64 编码的恶意下载命令拼接在真实 Homebrew 安装命令之前。

#### 阶段 2：终端 `zsh` / JXA 落地 `/tmp/helper` 与 iCloud 日历管道释放 `/tmp` 隐藏点文件

* **行为序列与强迫交互**：
  1. **假 Claude / JXA 落地路径**：受害者在终端粘贴运行命令后，加载器先向共享遥测域名 `grove-satin[.]com/api/metrics/run?event=pasted` 发送回执，再从 `vine-96[.]com` 获取经 `AES-128-CTR` 加密与 `gzip` 压缩的脚本执行，下载二进制载荷至 `/tmp/helper`、移除扩展属性并赋予可执行权限启动；而 `claude-tools[.]com` 分发的 JXA 链则基于主机特征派生密钥解锁内嵌下载器，从 `kmtxyn[.]com/agent` 拉取载荷在 `~/Library/Application Support/com.apple.finder.cloud/Finder.app/Contents/MacOS/C8CB130D` 启动伪装 `Finder.app`，同时展示虚假安装错误提示掩护后台运行。
  2. **`MacSync` iCloud 日历与 `/tmp` 点文件链**：`Toria` 初始 `.APP` 运行 `xattr -cr` 清除隔离属性后，从自身二进制末尾逆向解密（`SONOMAC1` 标记）出公共 iCloud 日历链接（`caldav.icloud[.]com/published/...`），创建匿名管道将日历内容逐行送入 `zsh -s` 执行，跳过无效格式行后运行 `DESCRIPTION:` 段落中的脚本从 iCloud 拉取 `Loader.app.tar.gz`，随后解包出加密执行体并写入隐藏点文件路径 `/tmp/.sys-<16位随机数字>` 启动，下层载荷进一步检测虚拟机环境与 `PT_DENY_ATTACH` 反调试后解密释放 `daemon_function` 主控脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `claude-tools[.]com` 的 JXA 链路在用户目录构建并启动伪装 `Finder.app`（`C8CB130D`）的同时，向界面弹出虚假的安装失败报错提示（false installation error）以掩盖载荷驻留。

#### 阶段 3：隐蔽持久化驻留与系统凭据诱骗

* **行为序列与强迫交互**：
  1. `MacSync` 经内置 `pkgunpack`（ECDH Curve25519 + AES-GCM）从服务端解密获取 Swift 窃密模块与 Objective-C 后门后，清除扩展属性并做 ad-hoc 签名；后门副本备份至 `$HOME/Library/Application Support/System` 并伪装为 `Finder`，通过写入 LaunchAgent `com.apple.finder.agent`、注入 `~/.zshrc` 及全局 Git `pre-commit` / `post-checkout` hooks 定期执行 `.repair-run` 自愈脚本，同时终止 `BTMNotificationAgent`、`NotificationCenter` 与 `BackgroundTaskManagementAgent` 抑制系统后台项提示。
  2. Swift 窃密模块针对仿冒应用定制原生样式管理员密码弹窗索取登录口令，经 PAM API 本地验真后随即弹出“应用已损坏”假通知诱使受害者将诱饵拖入废纸篓。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 窃密模块仿照 macOS 原生认证弹窗向受害者索取系统管理员密码并在本地验真，得手后弹出仿冒系统应用损坏提示，诱导用户将原始诱饵移至废纸篓。

#### 阶段 4：开发者敏感资产窃密与 Santa / Workshop 多层阻断

* **行为序列与强迫交互**：
  1. 载荷收割浏览器登录凭据/Cookie/加密扩展、钱包客户端数据、Telegram 数据、登录钥匙串、`~/.ssh`/`~/.aws`/`~/.kube`/Git 配置及 Shell 历史命令，打包后以 90 MB 分块通过带 `X-Upload-Token` 头的 `PUT` 请求外传至 C2。
  2. North Pole Security 给出两套联动规则：在 Santa `FAA 2026.9+` 中直接阻断 `/tmp` 下无平台/无 Team ID 隐藏点文件执行，并为交互式 Shell 与脚本解释器打上 `NO-LAUNCH-ITEMS` 标签切断 `LaunchAgents` 写入；针对假开发工具广告链，在 Workshop 中按 `Signing ID` 放行官方签名的 Claude Code（`@anthropic-ai/claude-code-darwin-arm64` / `x64`、`claude-code`）与 Codex（`@openai/codex`、`codex`），启用 Lockdown 模式阻止 `/tmp/helper` 与假 `Finder.app` 运行，并以 `Fake_developer_tool_ads` DNS 规则返回 `NXDOMAIN` 拦截全部 14 个涉诈域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Santa `FAA 2026.9+` CEL `/tmp` 点文件阻断与血缘标注规则（Advent 2026 Day 4 原生规则）**：
  ```cel
  !target.is_platform_binary && target.team_id == '' && path.matches('^/(private/)?tmp/(.*/)?\\.[^/]+$') ? BLOCKLIST :
  path.matches('^/(private/)?tmp/') ||
  (target.signing_id in ['platform:com.apple.zsh', 'platform:com.apple.bash', 'platform:com.apple.sh', 'platform:com.apple.dash', 'platform:com.apple.ksh', 'platform:com.apple.csh'] &&
   ('-s' in args || cwd.matches('^/(private/)?tmp(/|$)') || args.exists(a, a.matches('^/(private/)?tmp/')))) ||
  target.signing_id in ['platform:com.apple.osascript', 'platform:com.apple.perl', 'platform:com.apple.perl5', 'platform:com.apple.ruby', '59GAB85EFG:com.apple.python3']
  ? add_annotation('NO-LAUNCH-ITEMS', UNSPECIFIED) : UNSPECIFIED
  ```
  该规则在 Monitor 模式下亦直接封堵 `/tmp` 或 `/private/tmp` 中的无签名隐藏点文件（`\.[^/]+$`），同时为运行于 `/tmp` 目录或带 `-s` 标准输入参数的交互式 Shell（`zsh` / `bash` / `sh` 等）及 `osascript` / `python3` 等解释器注入 `NO-LAUNCH-ITEMS` 进程注解，由下游文件访问规则继承以阻止写入 `LaunchAgents` / `LaunchDaemons`。
* **North Pole Workshop 白名单包规则与 DNS 拦截清单（本地快照原文配置）**：
  * Package 规则（Preferred Rule Type 均为 `Signing ID`，Policy 为 `Allow`）：NPM `@openai/codex`、`@anthropic-ai/claude-code-darwin-arm64`、`@anthropic-ai/claude-code-darwin-x64`；Homebrew Cask `claude-code`、`codex`（因 `@anthropic-ai/claude-code` 主包不含二进制且 Homebrew Cask 仅校验当前版本，需指定原生架构包名及 Signing ID）。
  * DNS 规则 `Fake_developer_tool_ads`（Action `Deny` / 响应 `NXDOMAIN`）：覆盖 `parentpreneurx.com`、`vine-96.com`、`grove-satin.com`、`basequill9.com`、`stride25.com`、`plume-compass.com`、`homebrexwin.com`、`storageprofiler.com`、`claude-tools.com`、`kmtxyn.com`、`codex-notes.com`、`swiftsaverfin.com`、`nomeibrew.com`、`pirloz.com` 及其全部子域。
* **`MacSync` 二进制与密码通信静态特征**：Loader 逆向解析 `SONOMAC1`（后门解析 `AGNT1`）Overlay XOR 密钥 `73 6f 6e 6f 6d 61 62 6c 64 07`；二阶段投放器检查 `kern.hv_vmm_present` 与 `ptrace(PT_DENY_ATTACH)`；`pkgunpack` 通过 `genkey` / `decrypt`（`curve25519_donna` + 派生盐 `sn-dek-wrap-v1` + `AES-GCM`）实现服务端协同解密并在使用后清零缓冲区。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacSync payloads hidden as dotfiles in /tmp | Santa Advent 2026 Day 4 - North Pole Security](https://northpole.security/advent/2026/4)
