# [事件] Sophos拆解假ChatGPT Atlas谷歌广告ClickFix行动（2026-03）：Google Sites仿冒页、stats.php电报埋点与MacSync密码窃取链

* **攻击类型**：搜索引擎恶意广告与可信平台滥用、ClickFix 终端自执行社工诱导及多阶段信息窃密/应用篡改（macOS）
* **活跃时间与地区**：2025 年 11 月至 2026 年 2 月连续演进的三波行动（2026 年 3 月由 Sophos X-Ops 公开拆解） · 波及全球 macOS 用户（2026 年 2 月第三波活跃感染聚集于比利时、印度及北美、南美部分地区） · 2025 年 12 月第二波经分析逾 2,000 个 URL 样本与 12 个仿冒域名，截至 2025 年 12 月 22 日累计记录 **29,180 次**命令复制点击交互（12 月 15 日 3,512 次 → 12 月 18 日 18,100 次；其中 `mymachub[.]com` 单域达 10,807 次、`mymacsoft[.]com` 7,218 次、`mac-faster[.]com` 5,843 次、`get-mactech[.]com` 4,572 次）
* **涉事软件与样本**：恶意家族 `MacSync` 信息窃取木马（Sophos 检出名 `OSX/InfoStl-FQ`、`OSX/InfoStl-FR`、`OSX/InfoStl-FH`；远程脚本内含俄语生态特征字符串）；仿冒载体覆盖 OpenAI ChatGPT Atlas 浏览器（托管于合法 `sites.google.com`）、ChatGPT 官方共享对话页、高仿 GitHub 安装页（刻意嵌入 Apple 官方域名）及仿冒 Apple 官网；代表仿冒与分发域包括 `mymachub[.]com`、`mymacsoft[.]com`、`mac-faster[.]com`、`get-mactech[.]com`、`getmacnow[.]com`、`macfixnow[.]com` 等（均使用 Cloudflare CDN 隐藏后端并内嵌 `/app/stats.php` 电报转化统计接口）；高危目标涵盖 macOS 登录密码、钥匙串、浏览器凭据与扩展、SSH/AWS/Kubernetes 云密钥、Telegram Desktop、Safari 备忘录及本地 `/Applications/Ledger Wallet.app` 与 `/Applications/Ledger Live.app` 硬件钱包桌面端

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 赞助广告劫持与可信平台（Google Sites / ChatGPT 共享对话）引流

* **行为序列与强迫交互**：
  1. **第一波（2025 年 11 月，仿 OpenAI Atlas）**：用户在 Google 搜索 `chatgpt atlas` 等热门 AI 工具词条时，置顶赞助广告将其导向托管于合法 `sites.google.com` 的高仿 OpenAI/ChatGPT 网站，借谷歌自有子域消除警惕。
  2. **第二波（2025 年 12 月，滥用 ChatGPT 共享对话）**：攻击者购买 ChatGPT 相关搜索广告，先将用户导向正版 ChatGPT 站点上预制的公开共享对话（伪装为“如何清理 Mac”或软件安装指南），再借对话内链接跳转至高仿 GitHub 风格的恶意安装页。
  3. **第三波（2026 年 2 月，仿 Apple 官网）**：改用高仿苹果官方网站承接 ClickFix 流量，并在落地页部署 User-Agent 指纹过滤与 Cloudflare CDN 以规避分析检测。
* **真实诱骗原话 / 界面文案**：

> **【仿冒落地页标题与 Meta 引导文案（源自 2,000+ 样本静态提取）】**
> * `"macOS Application Download — Terminal & DMG Options"`（“macOS 应用下载 — 终端与 DMG 选项”）
> * `"Download for macOS — DMG or via bash"`（“下载 macOS 版 — 通过 DMG 或 bash”）
> * `"Get the latest macOS application using DMG installer or terminal command installation method"`（“使用 DMG 安装器或终端命令安装方式获取最新 macOS 应用”）
> * 共享对话诱饵主题：`"how to clean up your Mac"`（“如何清理你的 Mac”）

#### 阶段 2：点击下载触发 ClickFix 分步终端指令与 `stats.php` 实时电报埋点

* **行为序列与强迫交互**：
  1. 受害者在仿冒页点击右上角 `"Download for macOS"` 按钮后，页面并未下发正常 `.dmg` 安装包，而是弹出分步式 ClickFix 操作指令框；在假 GitHub 模板中，页面刻意使用 `"For experienced users"` 等奉承性话术并嵌入正版 Apple 域名以增强可信度。
  2. 页面引导用户通过 Spotlight 打开系统 Terminal 并点击复制混淆命令；点击复制瞬间，内嵌 JavaScript 静默请求 `/app/stats.php`，记录访客 IP、地理位置、时间戳并去重计数，实时推送至攻击者 Telegram 机器人以量化各域名转化效果。
* **真实诱骗原话 / 界面文案**：

> **【ClickFix 界面分步引导与心理奉承原话】**
> * `"Download for macOS"`（“下载 macOS 版”）
> * `"For experienced users"`（“面向资深用户”）
> * `"How to open Terminal on Mac"`（“如何在 Mac 上打开终端”）
> * `"Spotlight Search"`（“聚焦搜索”）
> * `"Press Command"`（“按下 Command 键”）
> * `"Type Terminal and press Return"`（“输入 Terminal 并按回车键”）
> * `"paste the command"`（“粘贴该命令”）
> * `"Enter your device password"`（“输入您的设备密码”）
> * `"confirm the installation"`（“确认安装”）

#### 阶段 3：终端自执行绕过系统拦截与端内系统密码诱骗

* **行为序列与强迫交互**：
  1. 受害者按指引将混淆命令粘贴至 macOS Terminal 并回车运行；由于属于用户主动在终端触发脚本执行，该路径天然绕过浏览器下载隔离、Gatekeeper、XProtect 校验以及 FIDO2 等抗钓鱼认证机制。
  2. 第一、二波中，解码后拉取的 Bash 脚本弹出系统样式对话框要求输入 macOS 登录密码，随后以用户态权限拉取运行 `MacSync` Mach-O 窃密载荷；2026 年 2 月第三波则升级为后台静默运行的压缩编码壳脚本加载器，携带硬编码 API Key 与唯一 Token 向 C2 鉴权拉取远程动态 AppleScript 并在内存中直接执行，同时通过校验检查或仿系统弹窗诱骗获取设备密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（端内索密与事后伪装报错）】**
> * 恶意脚本在采集前通过仿 macOS 系统样式的对话框提示用户输入设备密码，并在完成本地数据搜刮后弹出伪造的系统错误提示以掩盖异常。

#### 阶段 4：全盘敏感凭证窃密、分片外传与 Ledger 钱包桌面端篡改

* **行为序列与强迫交互**：
  1. 内存执行的动态 AppleScript 全面搜刮 Chromium/Firefox 与 Safari 浏览器数据（配置文件、Cookie、自动填充、历史、登录凭据、扩展存储与备忘录）、Apple 钥匙串、SSH/AWS/Kubernetes 云密钥、Telegram Desktop 数据，以及桌面/文稿/下载目录中的钱包、密钥与助记词文件。
  2. 窃取数据在临时目录打包后由后台加载器切分为 10MB 分片并带唯一会话 ID 重试上传至 C2，上传完毕立即删除本地压缩包抹除痕迹，并以后台守护方式维持驻留。
  3. 针对检测到已安装 `/Applications/Ledger Wallet.app` 或 `/Applications/Ledger Live.app` 的受害终端，窃密器拉取恶意替换组件篡改 Electron 应用包内的 `app.asar` 与 `Info.plist`，经临时自签名（ad-hoc signature）绕过校验后整体替换本地应用，伺机窃取硬件钱包助记词以盗空资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **从原生二进制向“多阶段无文件脚本加载器”演进**：相较早期直接投递 Mach-O 的变种，2026 年 2 月新版 `MacSync` 转向多阶段加载器即服务架构，结合编码压缩壳脚本、伪装浏览器请求头、API Key/Token 鉴权防沙箱批量抓取及内存动态调用 `osascript`，大幅压缩磁盘静态落盘指标。
* **增长运营级埋点与静默抗取证**：仿冒页通过 `/app/stats.php` 与 Telegram 机器人实现实时漏斗监控；载荷端采用标准输入输出重定向隐藏回显、分片外传并自删临时归档，配合事后伪造系统报错降低用户察觉概率。
* **Electron 应用包完整性篡改与防御要点**：恶意载荷直接修补合法 Ledger Electron 应用的 `app.asar` 并同步更新 `Info.plist` 校验与临时自签名以维持表面可信。端侧防御应重点阻断浏览器剪贴板向 Terminal 粘贴未知脚本的异常行为链、监控非信任脚本派生 `osascript` 索密与外连，以及校验本地高价值金融/钱包应用的官方代码签名变化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Evil evolution: ClickFix and macOS infostealers - Sophos](https://www.sophos.com/en-us/blog/evil-evolution-clickfix-and-macos-infostealers)
