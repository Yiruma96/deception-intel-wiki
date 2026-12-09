# [APT] TA453冒充智库播客邀约先发良性带密链接脱敏再诱点加密ZIP内伪装LNK

* **攻击类型**：APT 鱼叉式网络钓鱼（Spearphishing Link）· 多轮对话心理脱敏（良性带密文档先行建立习惯）· 伪装 LNK 快捷方式遮挡 PDF 载荷释放 · 图像隐写与 AMSI/ETW 绕过植入 `BlackSmith` 工具集及 `AnvilEcho` PowerShell 远控木马
* **活跃时间与地区**：2024 年 1 月下旬 – 2024 年 8 月（仿冒域名 `understandingthewar[.]org` 于 2024 年 1 月下旬注册、2 月 1 日首次被观察到并自 2 月起开展仿冒活动；本案载荷组件于 2024 年 5 月 8 日首次被观察到、`mary.dll` 最早样本见于 2022 年 2 月 18 日；针对目标人物的播客邀约始于 2024 年 7 月 22 日，Proofpoint 于 2024 年 8 月 20 日披露） · 面向欧美政策及知名犹太宗教界人士（同时投递至目标机构工作邮箱与个人邮箱） · 披露 8 份载荷组件 SHA-256 哈希、3 个关联域名及 2 个 C2 服务器 IP
* **涉事软件与样本**：
  * **假冒身份与诱饵载体**：冒充美国战争研究所（Institute for the Study of War, ISW）研究主管；仿冒域名 `understandingthewar[.]org`（并在邮件签名中附带攻击者控制的 Hotmail 账号）；第一轮良性带密 `DocSend` URL（内含指向真实合法 ISW 播客的文本链接）；第二轮 `Google Drive` URL 投递的压缩包 `Podcast Plan-2024.zip` / `Podcast Plan 2024.zip`（SHA-256 `5aee738121093866404827e1db43c8e1a7882291afedfe90314ec90b198afb36`）、恶意快捷方式 `Podcast Plan 2024.lnk`（SHA-256 `5dca88f08b586a51677ff6d900234a1568f4474bbbfef258d59d73ca4532dcaf`）及掩护诱饵 PDF（SHA-256 `dc5c963f1428db051ff7aa4d43967a4087f9540a9d331dea616ca5013c6d67ce`）
  * **恶意工具集与核心组件（`BlackSmith` & `AnvilEcho` v3.2.3）**：C++ 多组件工具集 `BlackSmith`（PDB 路径 `E:\FinalStealer\blacksmith\blacksmith\`，集成类似此前 `POWERLESS` 的浏览器窃密能力），包含安装器 `soshi.dll`（SHA-256 `d033db88065bd4f548ed13287021ac899d8c3215ebc46fdd33f46a671bba731c`）、二阶段混淆加载器与持久化服务 `toni.dll`（SHA-256 `258d9d67e14506b70359daabebd41978c7699d6ce75533955736cdd2b8192c1a`）、辅助解密 DLL `mary.dll`（SHA-256 `574fc53ba2e9684938d87fc486392568f8db0b92fb15028e441ffe26c920b4c5`，导出函数 `exFunc`）、含隐写 Base64 加载器 `videogui.exe` 的伪装图像 `Beautifull.jpg`（实为 PNG，SHA-256 `dcb072061defd12f12deb659c66f40473a76d51c911040b8109ba32bb36504e3`），以及加密的集约化 PowerShell 木马 `qemus` / `AnvilEcho`（SHA-256 `8a47fd166059e7e3c0c1740ea8997205f9e12fc87b1ffe064d0ed4b0bf7c2ce1`）
  * **C2 与托管基础设施**：暂存/下载域名 `d75[.]site`（托管于 `54.39.143[.]117`，与疑似 TA453 控制的 `dropzilla.theworkpc[.]com` 同机托管，此前于 2024 年 5 月被 Google 威胁情报小组披露为 APT42 控制的短链域）；`AnvilEcho` C2 服务器 `deepspaceocean[.]info`（托管于 OVH `54.39.143[.]120`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充知名智库主管向目标多邮箱发送播客嘉宾邀约

* **行为序列与强迫交互**：
  1. 自 2024 年 7 月 22 日起，伊朗关联威胁组织 TA453（亦与 Mint Sandstorm / APT42 / Yellow Garuda / Charming Kitten 存在高度重叠）冒充美国战争研究所（Institute for the Study of War, ISW）研究主管，向一名知名犹太宗教界人物发起定向接触。
  2. 为提高触达率与真实感，攻击者同时向受害者的**机构工作邮箱**与**个人邮箱**双路投递邮件，发件域名使用其于 2024 年 1 月底抢注的仿冒域名 `understandingthewar[.]org`，并在邮件签名中附上由 TA453 控制的 Hotmail 联系账号，声称邀请受害者作为特邀嘉宾参加 ISW 主办的播客访谈节目。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充战争研究所（ISW）研究主管，使用 `understandingthewar[.]org` 域名同时向目标的组织邮箱与个人邮箱发信，邀请其作为嘉宾参加由 ISW 主持的播客节目，并在签名中附带可控 Hotmail 地址以增强专业可信度（"TA453 contacted multiple email addresses for a prominent Jewish figure while pretending to be the Research Director for the Institute for the Study of War (ISW). The lure purported to invite the target to be a guest on a podcast hosted by ISW."）。

#### 阶段 2：先发受密码保护的良性 DocSend 链接开展“输密打开”行为脱敏

* **行为序列与强迫交互**：
  1. 受害者首次回复表示沟通意愿后，TA453 并未在第二封邮件直接投递恶意文件，而是回复了一个**受密码保护的完全良性 `DocSend` 网页链接**。
  2. 目标点击该链接并输入访问密码后，看到的是一份正常纯文本文件，其中附带了被 TA453 冒充的**真实合法 ISW 官方播客页面链接**。
  3. 攻击者借此零风险互动建立双向信任并实施心理脱敏——让目标逐步习惯并认同“通过对方提供的外链 + 输入密码查看播客安排文档”这一交互流程，为下一轮投毒消除防备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * TA453 在目标回复后发来一个带访问密码的 DocSend 链接，内部纯文本仅指向真实合法的 ISW 播客页面，旨在让目标将“点击外链并输入密码”视为正常安全的沟通习惯（"The DocSend URL was password protected and led to a text file that contained a URL to the legitimate ISW Podcast being impersonated by TA453. It is likely that TA453 was attempting to normalize the target clicking a link and entering a password so the target would do the same when they delivered malware."）。

#### 阶段 3：借 Google Drive 投递 ZIP 压缩包，诱导双击 LNK 弹出掩护 PDF

* **行为序列与强迫交互**：
  1. 经过首轮良性互动获得受害者再次回复后，TA453 在后续邮件中发送一个指向 `Google Drive` 的链接，引导受害者下载名为 `Podcast Plan-2024.zip`（`Podcast Plan 2024.zip`）的压缩包。
  2. 受害者下载解压压缩包后，看到伪装成播客规划文档的快捷方式 `Podcast Plan 2024.lnk` 并双击打开。
  3. 恶意 `.lnk` 立即在前景弹出一份正常外观的诱饵 PDF 文档遮挡用户视线，同时在后台静默将压缩包内其余隐藏组件（`Beautifull.jpg`、`mary.dll`、`qemus`、`soshi.dll`、`toni.dll`）释放至 `%TEMP%` 目录并触发 `BlackSmith` 安装链。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在后续回复中，TA453 提供 Google Drive 下载链接诱导打开名为 `"Podcast Plan-2024.zip"` 的播客企划压缩包，其内包含 `"Podcast Plan 2024.lnk"` 及用于视觉遮掩的掩护 PDF 文档（"After another reply from the target, TA453 replied with a GoogleDrive URL leading to a ZIP archive named “Podcast Plan-2024.zip”. The ZIP contained an LNK titled “Podcast Plan 2024.lnk”... It hides behind a decoy PDF as an overlay"）。

#### 阶段 4：安装器服务持久化、AMSI/ETW 绕过与 `AnvilEcho` 全能间谍木马驻留窃密

* **行为序列与强迫交互**：
  1. 安装器 `soshi.dll` 在终端创建持久化工作目录 `C:\Users\Public\Public Library`，将 `mary.dll`、`qemus` 与 `toni.dll` 复制进入该目录（若本地缺失 `qemus`、`toni.dll` 或隐写载体 `Beautifull.jpg`，则自动从 TA453 控制的 `d75[.]site` 拉取补齐），随后从 `Beautifull.jpg`（实为 PNG 图片）中提取以 Base64 隐写隐藏的 PowerShell 加载器 `videogui.exe`，并将 `toni.dll` 注册为系统服务维持持久化。
  2. 二阶段 `toni.dll` 启动后探测系统中安装的杀毒软件；一旦发现杀软，即改写内存中 `amsi.AmsiScanBuffer` 与 `ntdll.EtwEventWrite` 的入口点，迫使其返回 `Invalid Argument` 错误以致盲安全扫描与事件日志。随后 `toni.dll` 对 `qemus` 进行 Base64 解码与 AES/ECB 解密，并拉起 `videogui.exe` 将约 2200 行的全功能 PowerShell 木马 `AnvilEcho` (v3.2.3) 注入内存运行。
  3. `AnvilEcho` 禁用系统 SSL/TLS 证书验证，在 `$env:PUBLIC\qwer.txt` 生成并持久化唯一 `MachineID`，通过主控循环 `Redo-It` 与任务分发函数 `Do-It` 向 `deepspaceocean[.]info` 持续回传 WMI 侦察信息（杀软、系统版本、公网 IP、安装路径、制造商、主机名、用户名）并执行屏幕截图、音频窃取、浏览器凭据采集及基于 FTP/Dropbox 的数据回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`BlackSmith` 释放路径、隐写与 AMSI/ETW 内存绕过**：
  * 开发者在二阶段套件中遗留 PDB 编译路径 `E:\FinalStealer\blacksmith\blacksmith\`（"BlackSmith" 曾用于 Volexity 披露的 TA453 `POWERLESS` 浏览器窃密模块）。
  * 持久化安装目录为 `C:\Users\Public\Public Library`；图片载体 `Beautifull.jpg` 实际文件格式为 PNG，内部隐写 Base64 编码的可执行加载器 `videogui.exe`；辅助模块 `mary.dll` 导出单函数 `exFunc`，用于以硬编码密钥执行 AES 解密并在内存中直接运行载荷。
  * 二阶段服务 `toni.dll` 经过重度混淆，检测到杀软后同时修补 `amsi.AmsiScanBuffer` 与 `ntdll.EtwEventWrite` 入口指令返回 `Invalid Argument` 错误，随后以 Base64 + AES/ECB 解密 `qemus` 交由 `videogui.exe` 加载。
* **`AnvilEcho` v3.2.3 集约化 PowerShell 架构与指令集**：
  * 与此前 TA453 分别下发独立 VBS/PowerShell 模块（如 `GorjolEcho/PowerStar`、`TAMECURL`、`MischiefTut`、`CharmPower`）的做法不同，`AnvilEcho` 将约 2200 行全部间谍功能整合为单个 PowerShell 脚本，并复用与 `NokNok` 相似的加解密及通信函数（`Send-ReqPacket`、`FromEncrypt`、`From-Save`、`Encode`、`ToEncrypt`、`Get-Rand`）。
  * 启动时通过 `System.Net.ServicePointManager` 写入 `TrustAllCertsPolicy` 强制信任所有未校验证书并延长超时；`MachineID` 存放于 `$env:PUBLIC\qwer.txt`（由两段 32 位随机字母数字串拼接后取 SHA-256 前 16 字符再拼接原始随机串生成）；命令缓冲路径 `$Global:sacpath` 指向 `\Temp\stc`。
  * 内置调试与容错机制：脚本中内含 IntelliSense 辅助代码片段以减少拼写错误触发检测；若超过 20 秒无法访问特定目录则下载 Sysinternals `handl64` 排查占用；脚本内还包含已注释掉的 WinRAR 与 7zip 下载逻辑。
  * `Do-It` 指令路由表：
    * `F_upload` -> `First-Check`（网络连通性检查）
    * `file_list` -> `File-Handle`（指定路径文件枚举）
    * `shot` -> `shotthis`（多显示器位图截屏转 PNG 并 Base64 编码）
    * `sound` -> `Get-Sound`（读取 `Applause.wav` 内容并 Base64 编码外传）
    * `Browser` -> `Get-WebInfo`（浏览器凭据与信息窃取）
    * `klg` -> `Get-Stream`（循环下载远程文件）
    * `Download` -> `Get-From-Net` / `Upload` -> `Send-to-Net`（支持密码、分块大小与令牌参数，含 FTP 与 Dropbox 外传能力）
    * `update` -> `Config-Update`（配置更新）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: TA453 Fake Podcast Invite Delivers BlackSmith & AnvilEcho](https://www.proofpoint.com/us/blog/threat-insight/best-laid-plans-ta453-targets-religious-figure-fake-podcast-invite-delivering)
