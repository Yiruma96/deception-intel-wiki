# [事件] 25个短命诱饵站下发gzip与Base64压缩无文件流式管道直喂osascript窃取钥匙串并植入持久远控案

* **攻击类型**：高危权限诱导 / ClickFix 剪贴板命令投递（MITRE ATT&CK `T1204.004`）与 macOS 无文件流式执行（Fileless Streaming to `osascript`）窃密及持久化远控植入
* **活跃时间与地区**：2026 年 6 月 17 日由 Netskope 首次披露（MagicSword 于 2026 年 8 月 10 日联合复盘 2026 年 6–8 月夏季 ClickFix 跨平台演化态势） · 受害者分布于亚洲（Asia）、北美（North America）及大洋洲（Oceania）；关联同期变体波及全球 **33 个国家**（其中欧洲占比超半数） · 原文披露定量指标：Netskope 捕获 **25 个**快速轮换的短命诱饵域名（short-lived lure domains）；MagicSword 同期追踪的关联 ClickLock 变体记录至少 **100 名**受害者；ClickGrab 2026 年 8 月 10 日夜间快照分析 **100 个**站点、判定 **40 个**可疑，检出 **52 项**剪贴板操纵指标、**18 项**伪 Cloudflare 指标、**18 项** PowerShell 命令指标、**15 项**高风险命令指标、**415 个** Base64 字符串及 **445 项**隐写指标（以上为扫描器信号而非确认受害者数量）
* **涉事软件与样本**：
  * **伪装场景与载体**：虚假 CAPTCHA 验证（含仿冒 Cloudflare 人机验证页）、浏览器报错、会议异常提示、文档修复提示、伪造软件安装指南及 SEO 投毒配合伪造 GitHub 页面；
  * **滥用系统原生工具与路径**：macOS Terminal、`zsh`、`bash`、`curl`、`/usr/bin/osascript`、`eval`、`hdiutil`、`open`、`/tmp` 临时目录及 LaunchAgents / LaunchDaemons 持久化机制；
  * **关联载荷家族**：Netskope 披露的未具名无文件 AppleScript 加载器（窃密 + 持久化远控）；2026 年 6 月下旬经 `/tmp` 挂载 DMG 投递的 Atomic macOS Stealer；2026 年 7 月 Group-IB 披露的模块化 macOS 窃密器 ClickLock；Fortgale 观测到企图部署的 MacSync；同期 Windows 侧关联演进包括 Cisco Talos 披露的 UAT-11795（`mshta.exe` 远程 HTA + VBScript + 批处理 + Python 加载器 + Starland RAT + PowerShell 内存 C2 框架 WLDR）；
  * **哈希与具体域名**：原文未公开 25 个短命诱饵域名列表及样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短命诱饵域名轮换与伪造人机验证引流

* **行为序列与强迫交互**：
  1. **批量轮换短命诱饵域名**：在 2026 年 6 月的 macOS 攻击活动中，攻击者部署并高频轮换多达 **25 个**存活周期极短的 ClickFix 诱饵域名，以规避基于传统 URL 信誉库或静态黑名单的网关拦截。
  2. **跨变体诱饵场景切换**：除了本次核心追踪的虚假 CAPTCHA 验证页外，2026 年夏季同期生态（包括 7 月的 ClickLock、MacSync 及 ClickGrab 8 月快照）还频繁将前端画面伪装为 Cloudflare 人机验证、浏览器故障修复、视频会议错误、文档修复提示或通过 SEO 投毒导流的伪造 GitHub 页面，以此人为制造“需要用户动手修复”的交互上下文。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诱饵网页向受害者展示虚假的 CAPTCHA / Cloudflare 验证页、浏览器报错、会议异常、文档修复提示或软件安装指南，并在页面中指示用户打开 macOS 受信任的原生系统终端（Terminal），将页面提供或已写入剪贴板的命令粘贴运行，以完成所谓“验证”或“故障修复”。

![阶段 1–4 实景（报告原图）：MagicSword 汇总的 2026 年 6–8 月 ClickFix 跨平台攻击链流程图（包含 6 月 macOS 假 CAPTCHA 诱导 Terminal 粘贴 curl 检索编码 AppleScript 并由 osascript 无文件执行链）](../../../../assets/report_screenshots/p1_perm/www-magicsword-io-9fb7e6cfe2_e4625558.png)

#### 阶段 2：诱导跨边界粘贴命令与内存流式解压投递

* **行为序列与强迫交互**：
  1. **用户主动跨越边界（T1204.004）**：由于终端命令由受害者本人复制并粘贴至本地 Terminal 执行，攻击流绕过了依赖邮件附件扫描、浏览器下载落地检查及 Mark of the Web（隔离标记）的传统外围防线。
  2. **网络检索与内存管道流式解码**：面向受害者的单行命令调用 macOS 原生 `curl` 工具从远端拉取经 **gzip 压缩与 Base64 编码**的 AppleScript 加载器（stager），不经过先行落盘与 `chmod +x` 赋权，而是直接通过管道流式解压解码；在同季关联变体（如 Fortgale 观测到的 MacSync 链）中，命令还会依次经过 shell 下载、`base64` 与 `gzip` 解码及 `eval` 间接展开。
  3. **高频重复重试行为**：Fortgale 在企业 macOS 终端防护事件中还观察到明确的用户强迫重试模式——一名企业 Mac 用户在初次粘贴执行恶意命令被终端策略拦截后，受诱饵页面或操作惯性驱动，连续**重试了三次（retried the malicious command three times）**才放弃。
  4. **同期 DMG 侧载替代路径（6 月下旬变体）**：在 6 月下旬另一条 macOS 变体中，假 CAPTCHA 则诱导命令将磁盘映像（`.dmg`）下载至 `/tmp` 目录，调用 `hdiutil` 绕过正常 Finder 交互静默挂载，再以 `open` 启动恶意应用或安装器投递 Atomic macOS Stealer。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱饵页面呈现的具体逐字命令文本或重试提示文案。

#### 阶段 3：流式注入原生签名 `osascript` 无文件执行与密码弹窗诱导

* **行为序列与强迫交互**：
  1. **stdin 直喂 `/usr/bin/osascript` 实现初始无文件驻留**：经 `curl` 获取并在管道中完成解码解压的 AppleScript 加载器，直接通过标准输入（stdin）流式喂给苹果官方签名的系统原生二进制 `/usr/bin/osascript` 在内存中执行；在建立持久化之前的整个初始阶段，磁盘上不产生任何可疑脚本或二进制文件落地（fileless），使依赖文件创建事件或文件哈希信誉的检测机制失效。
  2. **多层进程血缘间接交接**：为逃避简单的直接父进程规则，部分链路采用 `osascript` 启动 shell、shell 再启动 `curl`、下载内容再拉起下一级解释器或嵌套调用的方式增加调用深度。
  3. **拉起高敏系统密码弹窗诱导**：进入端内执行后，AppleScript / `osascript`（以及同期 ClickLock 变体）向用户弹出隐藏或仿冒的 macOS 认证弹窗，模拟系统安全校验或 Cloudflare 验证续期，直接索要受害者的 macOS 本地登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意载荷在无漏洞利用、无初始高权限的前提下，通过 `osascript` 拉起密码提示框要求受害者输入其 macOS 登录密码（报告原文表述为 `"demanded the user’s macOS password"` 及 `"hidden credential prompt"`）。

#### 阶段 4：钥匙串与加密资产收割及持久化远控植入

* **行为序列与强迫交互**：
  1. **全量凭证与金融资产窃取**：无文件加载器直接在内存中实施凭证与数据收割，重点提取受害者浏览器数据与登录态会话（browser data, sessions）、macOS 钥匙串材料（Keychain material）、加密货币钱包信息（wallet information）以及剪贴板敏感数据；在同季关联变体（ClickLock / MacSync）中，采集范围进一步扩大至密码管理器数据、Shell 历史记录及 FTP 凭据，并打包归档经由 `curl` 外传至攻击者基础设施。
  2. **最终落地写入持久化远控**：仅在初始无文件窃密阶段完成后，恶意载荷才向磁盘写入持久化配置（如 LaunchAgents / LaunchDaemons）与持久化远程访问控制组件（persistent remote access / backdoor），确保攻击者可在后续随时回连控机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨阶段进程血缘与无文件对抗原语**（来自 MagicSword 对 2026 年夏季 ClickFix 链的完整技术拆解）：
  * **初始边界跨越**：`Browser / Office -> Terminal / zsh / bash -> curl / wget`；
  * **载荷检索与编码混淆**：通过 `curl` 检索远端负载，以 `base64` 解码、`gzip` 解压、`eval` 展开及 AppleScript 间接调用隐藏恶意内容，全程不向磁盘写入中间加载器文件；
  * **合法二进制借用（LOOBins / Native Utilities）**：核心滥用组件全部为系统自带且带有合法苹果签名的二进制工具——Terminal、`zsh`、`bash`、`curl`、`osascript`、`hdiutil`、`open`；
  * **异常临时暂存与持久化路径**：在涉及磁盘落地的分支或最终持久化阶段，集中使用 `/tmp`、用户可写目录、挂载 DMG 以及 `LaunchAgents` / `LaunchDaemons` 维持长期访问权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [June–August 2026 macOS Evolution: 25 Short-Lived Lures Piping Gzip+Base64 Fileless Stagers Directly to osascript - MagicSword / Netskope](https://www.magicsword.io/blog/how-magicsword-stops-clickfix-windows-macos-linux)
