# [事件] Infosecurity Magazine披露Huntress Go语言macOS窃密木马（2026-08）：假CAPTCHA ClickFix与DRAIN加密钱包抽干链

* **攻击类型**：高危权限诱导 / ClickFix 社会工程诱导终端粘贴命令投递跨架构 Go 语言 macOS 窃密与加密钱包抽干木马
* **活跃时间与地区**：2026 年 6 月由托管检测与响应（MDR）厂商 Huntress 首次发现，2026 年 8 月公开披露并经 Infosecurity Magazine 报道（旧档案收录日期为 2026-08-10） · 针对 macOS 终端用户（原文未限定具体国家或地区，未公布受害者数量或涉案总金额）
* **涉事软件与样本**：Go 语言编写的 Mac 原生 `Mach-O` 窃密木马（内置 `DRAIN` 加密资产转移函数）；前端诱骗载体为虚假 `CAPTCHA` 验证弹窗（ClickFix 攻击）；第一阶段下载器为 `Bash` 环境探测加载器（Bash profiler/loader）；滥用系统组件为 macOS 原生 `Terminal`（终端）应用程序；涉案基础设施（加载器、载荷托管服务器及 C2）均关联至受制裁的俄罗斯防弹主机商 `Aeza Group`；原文未公开具体样本文件名、C2 域名/IP 或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 CAPTCHA 弹窗式 ClickFix 诱导终端粘贴执行命令

* **行为序列与强迫交互**：
  1. 受害者在浏览网页时遭遇伪装为人类图灵测试（CAPTCHA）验证界面的恶意弹窗。
  2. 弹窗利用 ClickFix 社会工程手法，指示目标用户复制网页给出的一长串命令文本，自行打开 macOS 上的 `Terminal`（终端）应用程序并粘贴运行，以执行攻击链第一阶段的下载与启动逻辑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页弹出的伪装 `CAPTCHA` 验证窗口要求用户复制一长串命令字符串并粘贴至计算机的 `Terminal` 应用中执行（Huntress 原文转述为 `"appears to be a form of CAPTCHA prompt"` 与 `"instructs the target to copy the text of a long command string and to paste it into the Terminal application on the computer"`，未披露页面内具体的逐字诱导文案）。

#### 阶段 2：Bash 探测脚本收集环境并拉取架构适配的 Go Mach-O 载荷

* **行为序列与强迫交互**：
  1. 受害者粘贴运行的终端命令首先从关联 `Aeza Group` 的服务器拉取并执行一个 `Bash` 环境探测加载器（Bash profiler/loader），用于收集受感染 Mac 的系统详细信息与处理器架构。
  2. 随后，加载器依据受害者设备的处理器架构，从同一关联基础设施精准下载并运行对应版本的 Go 语言编写的 Mac 原生 `Mach-O` 窃密可执行文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全量刮取浏览器密码库、Apple 钥匙串与系统缓存凭据

* **行为序列与强迫交互**：
  1. Go 语言 `Mach-O` 载荷在目标 macOS 上运行后，集中刮取受感染系统中的主流浏览器密码库（browser password stores）、`Apple Keychain`（苹果钥匙串）数据以及各类本地缓存凭据（cached credentials），并与关联 `Aeza Group` 的 C2 基础设施通信。
  2. Huntress 指出，该木马不一定会在受害主机上建立持久化驻留机制，且一旦删除设备上残留的二进制文件副本，恶意程序不会自行重建恢复。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：触发 `DRAIN` 模块核查加密钱包余额并立即转移资产

* **行为序列与强迫交互**：
  1. 除静态凭据窃密外，该 Go 语言木马还内置了专门的 `DRAIN` 功能函数，用于自动检测受害者本地加密货币钱包中是否存有资金。
  2. 一旦确认钱包存在余额，`DRAIN` 模块即将全部或部分数字资产直接重定向转移至攻击者控制的外部钱包地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Go-Based macOS Malware Steals Crypto and Secrets - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/gobased-macos-malware-crypto-and)
