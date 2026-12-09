# [事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS

* **攻击类型**：ClickFix 终端命令诱导 · 搜索广告投毒、伪装软件/人机验证与 macOS Gatekeeper 绕过窃密
* **活跃时间与地区**：2025 年 6 月至 2026 年 10 月持续演化（2025 年 11 月、2025 年 12 月、2026 年 2–3 月及 2026 年 10 月多轮波次） · 全球范围（重点波及比利时、印度、南北美洲及日本等地 macOS 用户） · 定量指标：Sophos 分析超 **2,000** 条恶意落地页 URL 样本；2025 年 12 月单轮战役截至 12 月 18–22 日累计记录高达 **29,180** 次「复制命令」按钮点击（其中 `mymachub[.]com` 10,807 次、`mymacsoft[.]com` 7,218 次、`mac-faster[.]com` 5,843 次、`get-mactech[.]com` 4,572 次）。
* **涉事软件与样本**：
  * **伪装载体与诱饵**：OpenAI ChatGPT Atlas 浏览器（`sites.google.com` 托管站）、ChatGPT 合法共享对话页面跳转、仿冒 GitHub/Apple 安装引导页、被攻陷大学 WordPress 站点（NICT 2026-10-19 案例）及 Web3 认证镜像 `Oauth3API.dmg`（`bzip2` 封装 HFSX 镜像，`221,285` 字节，内释 `$HOME/Applications/installer.app`，`CFBundleIdentifier` 为 `com.app.installer`，无合法开发者签名）
  * **恶意家族与分类**：`MacSync` Stealer（原生 Mach-O 版及 Loader-as-a-Service 动态 AppleScript 版，Sophos 检出名 `OSX/InfoStl-FQ`/`FR`/`FH`）、`Atomic macOS Stealer (AMOS)`、匿名 C++/Go 持久化后门、加密剪贴板劫持模块、`ClickFix-macOS-DMG`、`ClickFix-macOSDropper`
  * **钓鱼域名与下载/C2 基础设施**：2025 年 12 月集群域名包括 `get-mactech[.]com`、`getmaclab[.]com`、`getmacnow[.]com`、`imaclife[.]com`、`insta-macer[.]com`、`instmac[.]com`、`mac-faster[.]com`、`mac-fast[.]com`、`mac-space[.]com`、`macfixnow[.]com`、`mymachub[.]com`、`mymacsoft[.]com`（受 Cloudflare CDN 保护），中转地址 `hxxp://jmpbowl.[top|xyz]/curl/<sha256_hash>` 与统计端点 `/app/stats.php`（Telegram 机器人实时回传）；NICT/SOC Prime 披露投递域 `interseq[.]at`（结合 Telegram 与 DNS 死亡掉落解析器及 DGA）；本地实样端点 `hxxps://cdn[.]filestackcontent[.]com/EVvXtHQTTeWyiJ1rM62A`、`hxxps://54654[.]alphacinder[.]digital/apps[.]bin`
  * **高危权限与持久化**：终端引导套取 macOS 登录口令、引导手动授予系统设置 **完全磁盘访问权限（TCC Full Disk Access）**、`~/Library/LaunchAgents/com.app.installer.plist` 及 `/Library/LaunchDaemons` 持久化
  * **关联本地实样 SHA-256**：`636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761`（`Oauth3API.dmg`）；`58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a`（`170` 字节 `.sh` 下载器）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告置顶、ChatGPT 共享对话寄生与被黑站点引流

* **行为序列与强迫交互**：
  1. **恶意广告置顶与可信域托管（2025 年 11 月）**：攻击者购买 Google 搜索「赞助商链接」广告，投放 `chatgpt atlas` 等高频关键词，将托管于可信域 `sites.google.com` 的仿冒页置顶于 OpenAI 官方页面之上。
  2. **寄生合法 AI 对话外链（2025 年 12 月）**：改进引流方式，先通过搜索广告将用户导入 `chatgpt.com` 上真实存在的「Mac 清理方法 / 工具安装指南」共享对话页面，利用用户对 AI 平台域名的信任，再由对话内容跳转至 GitHub 风格的恶意下载落地页。
  3. **被入侵网站按 UA 精准识别（2025 年 6 月–2026 年 10 月）**：在被攻陷的大学 WordPress 网站（NICT 于 2026 年 10 月 19 日观测）及其他泛化站点注入检测脚本，识别浏览器 `User-Agent` 后仅向 macOS 访客展示专属人机验证或安装弹窗；本地实样 `Oauth3API.dmg` 则以 Web3 OAuth API 认证为名诱导用户接触未签名磁盘镜像。
* **真实诱骗原话 / 界面文案**：

> **【Google 恶意赞助搜索结果标题与摘要（Sophos 图 1）】**
> * `"ChatGPT™ Atlas for macOS - Only available on macOS"`（英语：“ChatGPT™ Atlas macOS 版——仅支持 macOS”）
> * `"Highlight anything on a webpage and get smart responses in seconds. Use the AI-powered sidebar..."`（英语：“高亮网页任意内容即可秒获智能回复，使用 AI 驱动侧边栏……”）

![阶段 1 实景（报告原图）：伪装 ChatGPT Atlas 的恶意 Google 赞助搜索结果置顶于官网之上](../assets/report_screenshots/p4_cf/www-sophos-com-4e32ca387b_e09e21bb.png)

#### 阶段 2：高仿安装/验证界面与多阶段加载引导

* **行为序列与强迫交互**：
  1. 受害者点击伪造页面右上角的 `"Download for macOS"` 按钮或触达假人机/安装验证界面后，页面弹出高度仿真的 macOS 安装指引弹窗或 GitHub 风格安装页，以「面向经验丰富的用户」等恭维性话术或紧迫提示引导用户放弃常规 `.dmg` 拖拽，转用命令行完成验证或安装。
  2. 点击「Copy」按钮时，嵌入落地页的 JS 通过 `/app/stats.php` 静默上报受害者 IP、地理位置与时间戳至攻击者 Telegram 机器人看板（含去重计数）。
  3. 若受害者通过镜像载体进入（如实样 `Oauth3API.dmg`），挂载后 Finder 窗口直接附带面向 Terminal 的三步运行指南，诱导手动执行卷内安装脚本。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 GitHub / 安装引导页高频社工文案（Sophos 表 2，日文报道引述）】**
> * 「経験豊富なユーザー向け」（“面向经验丰富的用户”）
> * 「Mac でターミナルを開く方法」（“如何在 Mac 上打开终端”）
>
> **【Oauth3API.dmg 卷内 Finder 安装引导文案（本地实样核验）】**
> * `"How to install:\n1. Open Terminal (double-click the Terminal icon in this window)\n2. Copy and paste this command into Terminal:\n   bash \"/Volumes/Installer/Install.sh\"\n3. Press Enter and follow the on-screen instructions"`（英语：“安装方法：1. 打开终端（双击此窗口中的 Terminal 图标） 2. 将以下命令复制并粘贴到终端中…… 3. 按回车键并按屏幕提示操作”）

#### 阶段 3：端内强迫交互、Terminal 粘贴执行与隔离机制绕过

* **行为序列与强迫交互**：
  1. 页面或镜像弹窗指示受害者依次按下 `Command + Space` 打开 Spotlight 搜索、输入 `Terminal` 并回车，随后按 `Command + V` 粘贴已写入剪贴板的混淆指令并按 `Return` 执行（该流程由用户主动在本地终端发起，可绕过 FIDO2 等抗钓鱼认证并规避浏览器下载触发的 Gatekeeper 与 XProtect 拦截）。
  2. **2026 年 2 月演进与实样行为**：早期版本直接拉取 Bash 脚本并下载原生 Mach-O 二进制；2026 年初新变体改用隐藏输入输出的后台 Shell 加载器，附带伪装浏览器 UA、API 密钥与唯一会话令牌向 C2 验证身份后，动态拉取苹果脚本并在内存通过 `osascript` 执行，同时清除二阶段文件（如 `update` 或 `/tmp/client_download`）的扩展隔离属性。
  3. **密码与系统权限诱导**：安装脚本在终端回显伪装进度，并通过循环提示或高仿系统弹窗套取受害者 macOS 登录密码（部分变体调用本地目录服务校验口令真伪），同时引导用户在系统弹窗中放行权限或手动开启 **完全磁盘访问权限（FDA）**。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Atlas macOS 安装引导弹窗逐字文案（Sophos 图 3）】**
> * `"Installation required"` / `"Complete these steps to set up Atlas on your Mac"`（英语：“需要安装” / “请完成以下步骤以在您的 Mac 上配置 Atlas”）
> * `"1. Open Terminal: Press Command ⌘ + Space -> type Terminal and press Return"`（英语：“1. 打开终端：按 Command ⌘ + Space -> 输入 Terminal 并按 Return”）
> * `"2. Run installer: Paste the command into the Terminal window and press Return"`（英语：“2. 运行安装器：将命令粘贴到终端窗口并按 Return”）
> * `"3. Grant access: Allow system permissions when macOS prompts you"`（英语：“3. 授予访问权限：在 macOS 提示时允许系统权限”）
>
> **【本地实样终端假进度、口令索取与全盘权限诱导文案（636fa90a 核验）】**
> * `"Downloading..."` / `"OK"`（英语：“正在下载……” / “完成”）
> * `"Password: "` / `"Password cannot be empty"` / `"Incorrect password"`（英语：“密码：” / “密码不能为空” / “密码错误”）
> * `"Full Disk Access required"` / `"System Settings > Privacy & Security > Full Disk Access"` / `"Enable 'installer' in the list"`（英语：“需要完全磁盘访问权限” / “系统设置 > 隐私与安全性 > 完全磁盘访问权限” / “在列表中启用 ‘installer’”）

![阶段 3 实景（报告原图）：假冒 Atlas 安装界面分步引导打开 Terminal 并粘贴编码命令](../assets/report_screenshots/p4_cf/www-sophos-com-4e32ca387b_c46bf90e.png)

#### 阶段 4：全面窃密、正版钱包篡改与持久化驻留

* **行为序列与强迫交互**：
  1. **系统与浏览器凭据收割**：MacSync 与 AMOS 遍历 Chromium、Firefox、Safari 浏览器配置文件、Cookie、自动填充与密码库，提取 macOS 钥匙串数据库、SSH 密钥、AWS 与 Kubernetes 凭证、Telegram Desktop 会话、Apple Notes 备忘录，以及桌面/文档/下载目录中含钱包、助记词、密钥特征的敏感文件。
  2. **篡改合法钱包应用（2026 年 2 月新特性）**：显式探测 `/Applications/Ledger Wallet.app` 与 `/Applications/Ledger Live.app`，下载恶意 `app.asar` 与 `Info.plist` 替换 Electron 应用核心逻辑以劫持并外传钱包助记词，维护校验和后执行临时自签名覆盖原应用包。
  3. **分块回传与伪装收尾**：将收集数据打包归档（如 `/tmp/osalogging.zip`），按 10MB 分块并附带唯一会话 ID 重试上传至 C2 后删除本地压缩包擦除痕迹，部分变体随后向用户弹出伪造系统错误提示以掩盖异常。
  4. **后门驻留与剪贴板劫持**：NICT 披露的 AMOS 链路还同步部署两款 C++/Go 后门与加密剪贴板替换模块，借助 `LaunchDaemons`/`LaunchAgents` 建立持久化驻留，并通过 Telegram、DNS 死亡掉落解析器及 DGA 维系隐蔽通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体报错弹窗逐字话术（Sophos 指出 MacSync 在完成窃密后向用户展示伪造系统错误提示以掩饰后台活动）。

---

### 真实样本静态逆向与代码对抗特征

* **Web 端统计追踪与反分析控制（Sophos 剖析）**：落地页通过 `fetch("stats.php")` 与查询参数（`v`、`sid`、`uid`、`tag`）监控点击转化并利用 Cloudflare CDN 掩护；2026 年 2 月「服务化加载器（Loader-as-a-Service）」架构引入 API 密钥、唯一令牌与伪造 macOS UA 校验，抵御自动化沙箱批量抓取载荷，并改用内存 `osascript` 执行替代早期静态特征明显的原生 Mach-O 投递。
* **本地实样结构特征（`636fa90a` 与 `58cb0b62` 核验）**：
  * `58cb0b62`（170 字节纯 Shell）：无持久化配置，仅在 `${TMPDIR:-/tmp}` 暂存二阶段可执行体，调用 `xattr -c` 清除 `com.apple.quarantine` 隔离标志后赋权运行，缩减文件驻留暴露面。
  * `636fa90a`（`Oauth3API.dmg`）：采用 `bzip2`（魔数 `BZh`）封装 HFSX 镜像且无合法 Apple 签名证书；解码后的安装脚本利用 `dscl` 离线校验用户登录口令真伪，构建隐藏 Dock 图标（`LSUIElement`/`LSBackgroundOnly`）的 `$HOME/Applications/installer.app` 并写入用户级 `LaunchAgents`，随后循环轮询 `/tmp/installer_fda_granted` 等待受害者手动授予 TCC 完全磁盘访问权限。
* **原则性防御缓解**：在策略与终端侧重点拦截浏览器或非受信任页面引导复制 Terminal 执行命令的行为，严密监控 `${TMPDIR:-/tmp}` 写入可执行文件后紧接 `xattr` 属性清除、`osascript` 内存拉起脚本、非受信任路径写入 `LaunchAgents`/`LaunchDaemons`、异常调用 `dscl` 验证口令，以及对 `/Applications/Ledger*.app` 等关键应用包 `app.asar` 与签名状态的篡改行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [進化する悪意：ClickFix 手法と macOS を狙う情報窃取型マルウェア - Sophos](https://www.sophos.com/ja-jp/blog/evil-evolution-clickfix-and-macos-infostealers)
  * [ClickFix活动向macOS传递AMOS - SOC Prime](https://socprime.com/zh/active-threats/amos-and-backdoors-target-macos-through-clickfix)
* **真实下载样本**：
  * 本地实样档案：[ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[ClickFix命令诱导]%20ClickFix%20Inducement/[sample]%20ClickFix_macOS_2026Mar_Oauth3API_ShToDMG_636fa90a.md)（来源池：`MalwareBazaar_MacLocal` · SHA-256：`636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761` · 样本总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOS-DMG_636fa90aebab_636fa90aebab98534dcdbe50508ed8d3607c284c72f831a4503e223540d3f761.zip` 与 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOS-DMG_636fa90aebab9853.dmg`）
  * 本地实样档案：[ClickFix_macOS_TmpUpdateDropper_58cb0b62.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[ClickFix命令诱导]%20ClickFix%20Inducement/[sample]%20ClickFix_macOS_TmpUpdateDropper_58cb0b62.md)（来源池：`live_malwarebazaar` · SHA-256：`58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a` · 样本总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/ClickFix-macOSDropper_58cb0b629ff8_58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip` 与 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/ClickFix-macOSDropper_58cb0b629ff837a8.sh`）
