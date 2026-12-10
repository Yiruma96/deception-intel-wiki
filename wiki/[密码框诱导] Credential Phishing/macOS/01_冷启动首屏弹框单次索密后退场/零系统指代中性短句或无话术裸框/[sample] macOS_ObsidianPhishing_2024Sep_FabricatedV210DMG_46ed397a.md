# [sample] macOS 平台伪造 `Obsidian v2.10` 超前大版本 DMG 诱骗升级与 `osascript` 索密样本分析

* **攻击类型**：密码框诱导 · 仿冒生产力软件虚假升级包 + `osascript` 原生风格模态密码框窃密
* **活跃时间与地区**：2024-09-09 首次捕获（与 `Obsidian_v.1.7.malware.dmg` `2d52d65e` 同日并行投放） · 面向 macOS 知识库工具及研发用户群；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`Obsidian-Phishing-DMG`
  * 伪装软件与投递文件名：仿冒 Obsidian 桌面端（虚构超前版本号 `Obsidian_v.2.10.dmg`，同期官方最新仅 `v1.6/1.7`）
  * 签名标识与授权：DMG 无内嵌证书链（`certs=[]`）；内层 3 个 Mach-O 均采用 Ad-Hoc 签名 `signing_id="setup-55554944906ab095050839c585d128ec81692f81"`，权限声明仅 `com.apple.application-identifier`
  * 载荷形态与体积：zlib 压缩 UDIF DMG（5,032,880 字节 / 5.03 MB；解压后 3,602,432 字节）
  * 核心 SHA-256：`46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670`
  * 归档包 SHA-256：`b14adcaf275b2298ff27c1db1cb8884744d3a560b7018b52a39847b27b79cbad`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Obsidian-Phishing-DMG_46ed397a3907_46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Obsidian-Phishing-DMG_46ed397a3907971f.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚构超前版本诱饵投放与镜像挂载引导

* **行为序列与强迫交互**：
  1. 2024-09-09，攻击者针对同一款生产力知识库软件 Obsidian 并行开展双版本投放：一边投放贴近真实版本的 `Obsidian_v.1.7.malware.dmg`（4.27 MB），另一边投放虚构超前大版本号的 `Obsidian_v.2.10.dmg`（5.03 MB），吸引老用户抢先下载升级。
  2. 受害者下载并挂载 DMG 后，镜像内置 `.background` 引导背景图（静态实测 `has_bg_image=true`），引导用户将伪造的 Obsidian 应用拖入 `Applications` 目录。
  3. 由于内层载荷仅为 Ad-Hoc 签名且未包含受信任开发者证书（`certs=[]`），首次执行需诱导用户通过右键「打开 / 仍要打开」等方式绕过 Gatekeeper 校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载页或 DMG 背景图内的完整文字。

#### 阶段 2：无主界面启动与 `osascript` 前置模态索密

* **行为序列与强迫交互**：
  1. 受害者启动伪造 App 后，内层 Mach-O 可执行文件并不呈现正常的笔记软件界面，而是直接通过 `_system` 与 `_popen` 管道外调 macOS 原生 `osascript` 执行 `display dialog` 脚本。
  2. 屏幕前置弹出系统样式密码输入框，利用安装初始化或组件授权语境诱导用户输入系统登录密码，并将输入结果通过管道回读至恶意进程。
* **真实诱骗原话 / 界面文案**：

> **【样本静态提取片段（部分截断）】**
> * `"Please enter ..."`（静态字节提取到 `"Please enter\b"` 前缀及 `osascript -e 'di...` 调用片段，后半句在提取时被截断）

![阶段 2 实景（同序列界面参照）：启动后前置弹出的 macOS 原生样式模态密码框，显示橙色挂锁图标及提示 "System Preferences wants to make changes. Type your password to allow this."，下方附密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串、Safari 容器与加密钱包数据收割

* **行为序列与强迫交互**：
  1. 在获取用户输入密码并完成进程调度后，载荷在后台对敏感目录展开批量遍历与采集，覆盖系统 `keychain` 钥匙串与 Safari 浏览器容器路径 `group.com.apple...`。
  2. 静态行为特征同时覆盖 `MetaMask`/`Metamask`、`Exodus`、`TronLink`、`Wasabi`、`iWallet` 等浏览器加密货币钱包扩展数据，以及 `txt`、`doccx`/`docx`、`rtf` 等本地文档扩展名文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假「兼容性缺失」报错退场掩护

* **行为序列与强迫交互**：
  1. 在后台完成钥匙串与钱包数据采集外传后，同序列 macOS 伪装应用通常会在前台抛出伪造的「版本不兼容 / 缺少组件或扩展」提示界面，将软件无法正常打开归咎于本地环境缺少组件，从而打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态报错页文本；同序列退场掩护页面常见样式见下方参照截图。

![阶段 4 实景（同序列界面参照）：窃密后弹出的假兼容性错误提示页，提示点击顶部按钮继续，并称文件因兼容性问题无法打开、缺少组件或扩展，需运行 "Compatibility Wizard" 修复](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **UDIF/zlib 压缩镜像与内层多切片载荷**：磁盘样本大小 5,032,880 字节，文件头呈 `78da...` zlib 流压缩特征；完整解包后文件系统体积为 3,602,432 字节，包含内层 3 个 Mach-O 二进制（2 个 `x86_64` 副本与 1 个 `arm64` 副本）及带背景图的 DMG 布局（`has_bg_image=true`）。
* **Ad-Hoc 身份标识与空证书链**：3 个内层 Mach-O 均使用同一 Ad-Hoc 签名配置：`adhoc=true`、`signing_id="setup-55554944906ab095050839c585d128ec81692f81"`、`entitlements=["com.apple.application-identifier"]`，且内嵌证书 `certs=[]`。
* **脚本弹窗与进程管道控制**：
  * 提取的 `osascript` 脚本片段：`osascript -e 'di...`（对应 `display dialog` 调用，尾部截断）
  * 命中高价值字符串：`osascript`、`Please enter\b`、`display dialog`
  * Mach-O 导入符号：`_system`、`_popen`（通过管道调用 `osascript` 并回读受害者输入的明文口令）
* **窃密目标特征命中**：静态扫描直接命中 `keychain`、`group.com.apple...`（Safari 容器路径）、文档扩展名（`txt`、`doccx`、`rtf`），以及 `MetaMask`/`Metamask`、`Exodus`、`TronLink`、`Wasabi`、`iWallet`（另有 `CoinWallet`/`BlockWallet` 片段）等钱包扩展标识符；静态阶段未提取到硬编码 C2 URL（`urls=[]`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包`；来源池：`MalwareBazaar_MacLocal`（情报标签：`dmg, macos, obsidian_phishing`）
* **真实下载样本**：
  * 实样 SHA-256：`46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670`（归档 SHA-256：`b14adcaf275b2298ff27c1db1cb8884744d3a560b7018b52a39847b27b79cbad`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Obsidian-Phishing-DMG_46ed397a3907_46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Obsidian-Phishing-DMG_46ed397a3907971f.dmg`
  * 本地语料解包路径：`corpus/samples/unpacked/46ed397a3907971f/46ed397a3907971ffdf3111ec78c23022e5f6037b409404af30acd5865a02670.dmg`
