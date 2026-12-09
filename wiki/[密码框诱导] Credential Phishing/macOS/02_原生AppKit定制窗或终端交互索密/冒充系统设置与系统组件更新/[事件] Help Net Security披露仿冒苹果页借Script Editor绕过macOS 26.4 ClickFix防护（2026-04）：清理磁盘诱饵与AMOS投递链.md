# [事件] Help Net Security披露仿冒苹果页借Script Editor绕过macOS 26.4 ClickFix防护（2026-04）：清理磁盘诱饵与AMOS投递链

* **攻击类型**：ClickFix 社会工程学诱导与系统脚本编辑器滥用（投递 macOS 窃密木马）
* **活跃时间与地区**：2026 年 4 月 10 日由 Help Net Security 报道 Jamf 研究人员披露 · 面向全球运行 macOS（针对引入 Terminal 粘贴扫描警告的 macOS 26.4 及以上版本）桌面用户 · 原文未披露具体感染数量或涉案金额
* **涉事软件与样本**：
  * **仿冒诱饵页面与域名**：`cleanupmac.mssg.me`（实景截图可见带搜索广告追踪参数的 URL `cleanupmac.mssg.me/?gad_source=1&gad_campaignid=23708793071&gbraid=0AAAA...`，页面高度仿冒 Apple 官网顶部导航及 `"Reclaim disk space on your Mac"` 支持页样式）
  * **滥用系统原生工具**：`Script Editor`（macOS 默认预装的 AppleScript / JavaScript for Automation 脚本编辑器，用于替代已被纳入粘贴扫描的 `Terminal`）
  * **投递恶意家族**：`Atomic Stealer`（简称 `AMOS`，订阅制 macOS 窃密木马，目标涵盖系统信息、macOS Keychain 凭证、浏览器自动填充/密码/Cookie/信用卡数据及加密货币钱包）
  * **样本哈希**：原文未公开具体 SHA-256/MD5 哈希（仅说明 Jamf 研究人员另行发布了关联 IOC）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒苹果官方磁盘清理支持页接触与引流

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎广告投放（实景截图地址栏可见 `gad_source=1` 与 `gad_campaignid=23708793071`）将寻求清理磁盘空间的 Mac 用户引导至仿冒网页 `cleanupmac.mssg.me`。
  2. 页面顶部复刻 Apple 官网标准导航栏（`Store`、`Mac`、`iPad`、`iPhone`、`Watch`、`Vision`、`AirPods`、`TV & Home`、`Entertainment`、`Accessories`、`Support`），并以“释放存储空间且不影响个人文档”的常规系统维护话术建立可信度。
* **真实诱骗原话 / 界面文案**：

> **【仿冒苹果支持页主视觉与说明文案（报告截图实拍及原文）】**
> * `"Reclaim disk space on your Mac"`（释放您 Mac 上的磁盘空间）
> * `"Find out how to recover storage when your Mac warns about low disk space, or when there isn't enough room to save, install, or transfer files."`（了解在 Mac 提示磁盘空间不足，或没有足够空间保存、安装或传输文件时如何恢复存储空间。）
> * `"How this script works: Scans and deletes unnecessary temporary files from the system / Purges stale application caches and old log entries / Recovers storage without affecting your personal documents"`（此脚本的工作方式：扫描并删除系统中不必要的临时文件 / 清除过期应用缓存与旧日志条目 / 在不影响个人文档的前提下恢复存储空间）

![阶段 1 实景（报告原图）：仿冒苹果风格的恶意磁盘清理页（cleanupmac.mssg.me），引导点击 Execute 打开 Script Editor](../../../../assets/report_screenshots/p1_perm/www-helpnetsecurity-com-da4d1fc7fa_aa3293f9.png)

#### 阶段 2：绕过 macOS 26.4 Terminal 粘贴检测，经浏览器弹窗唤起 Script Editor

* **行为序列与强迫交互**：
  1. 由于苹果在 macOS 26.4 中新增了针对粘贴至 `Terminal` 命令的事前扫描拦截机制，攻击者放弃传统“复制粘贴进终端”手法，改在网页伪造 `Script Editor` 预览框并提供 `"Execute"` 按钮。
  2. 受害者点击 `"Execute"` 后，浏览器弹出协议确认提示，诱导用户授权网页直接调用本地默认预装的 `Script Editor`。
* **真实诱骗原话 / 界面文案**：

> **【第一步操作引导与按钮文案（报告截图实拍）】**
> * `"Step 1: Open the Cleanup Script — Click the Execute button below — the script will open automatically in Script Editor"`（步骤 1：打开清理脚本 —— 点击下方的 Execute 按钮，脚本将在脚本编辑器中自动打开）
> * `"Execute"`（网页交互按钮文案）
>
> **【原文转述话术】**
> * 页面弹出提示请求受害者“允许该网站打开 Script Editor”（ask them to allow the website to open Script Editor）。

#### 阶段 3：自动预填恶意脚本并诱导忽略安全提示运行

* **行为序列与强迫交互**：
  1. 受害者放行后，`Script Editor` 随即打开且编辑窗口内已自动预填攻击者的混淆下载脚本（AppleScript / JXA 形态，实景预览框展示其基于远程拉取模式的混淆指令结构）。
  2. 页面第二步提前向受害者提供交互指引，诱导其面对后续安全提示时选择 `"New Script"`，并通过 `Command (⌘) + R` 或工具栏 `"▶ Play"` 按钮保存并执行脚本。
* **真实诱骗原话 / 界面文案**：

> **【第二步绕过安全提示指引（报告截图实拍）】**
> * `"Step 2: Confirm and Run"`（步骤 2：确认并运行）
> * `"A security prompt will appear — click New Script to continue"`（系统将出现安全提示 —— 点击 New Script 继续）
> * `"In the Script Editor window, press Command (⌘) + R or click the ▶ Play button in the toolbar"`（在脚本编辑器窗口中，按下 Command (⌘) + R 或点击工具栏中的 ▶ Play 按钮）

#### 阶段 4：静默下载执行 AMOS 窃密木马并收割端侧凭据

* **行为序列与强迫交互**：
  1. 受害者若忽略不同 macOS 版本弹出的附加执行警告并允许脚本保存与运行，脚本即在后台静默下载并执行 `Atomic Stealer`（AMOS）变种。
  2. AMOS 随即采集设备系统信息，窃取 macOS Keychain 内存储凭据、浏览器自动填充记录、密码、Cookie、信用卡信息以及加密货币钱包资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（载荷下载与窃密过程在后台静默执行）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix campaign delivers Mac malware via fake Apple page - Help Net Security](https://www.helpnetsecurity.com/2026/04/10/clickfix-mac-malware-script-editor)
