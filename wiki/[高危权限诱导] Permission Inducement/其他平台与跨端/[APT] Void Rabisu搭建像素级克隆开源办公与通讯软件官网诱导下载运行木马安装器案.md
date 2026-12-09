# [APT] Void Rabisu搭建像素级克隆开源办公与通讯软件官网诱导下载运行木马安装器案

* **攻击类型**：像素级克隆知名软件官网（Counterfeit Websites）＋Google 搜索恶意广告投毒（Malvertising）与定向鱼叉邮件（Spear Phishing）＋冒用空壳/停业公司代码签名证书＋MSI 安装包正常软件掩护与 COM 劫持植入 `RomCom` 远控后门（并关联 Cuba 勒索软件双重勒索）
* **活跃时间与地区**：
  * **时间线**：2022 年春季（CISA / Unit 42 观测到 Cuba 勒索团伙启用 `RomCom` RAT 实施 C2 控制）→ 2022 年 3 月（对欧洲议会成员发起鱼叉邮件攻击）→ 2022 年 7 月起（Trend Micro 陆续监测到 `advanced-ip-scanners.com` [07-20]、`npm-solar.com` [07-31]、`veeame.com` [09-09]、`pdffreader.com` [10-12]、`pass-shield.com` [10-15] 等克隆诱饵站密集上线）→ 2022 年 10 月（通过 Google Ads 经中转域 `kagomadb[.]com` 定向攻击欧洲防务企业，同时被 CERT-UA 披露针对乌克兰军政部门）→ 2022 年 11–12 月（出现乌克兰语诱饵站 `lnfo-messengers.com` [11-03]、假冒乌克兰军队 DELTA 态势感知官网、CISA 于 12 月 1 日发布联合公告 AA22-335A 并于 12 月 12 日更新）→ 2023 年 1–4 月（密集克隆 `singularlabs.org`、`chatgpt4beta.com`、`astrachats.com`、`devolutionrdp.com`、`cozy-sofware.com`、`vectordmanagesoft.com`、`devolrdm.com`、`dirwinstat.com`，并针对 DIGITALEUROPE Masters of Digital 会议及慕尼黑安全会议参会者）→ 2023 年 5 月 30 日（Trend Micro 发布专题分析报告）。
  * **地区与定量指标**：重点打击**乌克兰**（政府、军方、水务、能源、金融及 IT 企业）及**欧洲、美国、南美、亚洲**的援乌机构与政要（含救助乌克兰难民的地方政府、欧洲议会成员、欧洲防务企业、欧美 IT 服务商、南美银行）。自 2022 年 7 月起共发现 **数十个** 仿冒诱饵网站（Trend Micro 表 1 详列 **16 个** 代表性站点）；通过网络基础设施反查出 **80 余家**（主要位于加拿大的）空壳/停业签名公司，其中约二十余家证书还曾签署过 Emotet、Matanbuchus、BatLoader、SolarMarker 与挖矿木马；`RomCom 3.0` 支持 **42 条** 远程控制指令，通过零字节填充可使载荷膨胀至 **1.7 GB** 绕过沙箱扫描限制；关联的 Cuba 勒索软件（截至 2022 年 8 月 FBI 统计）已攻陷 **101 家** 实体（美国 65 家、境外 36 家），勒索总额 **1.45 亿美元**、实际收款 **6,000 万美元**。
* **涉事软件与样本**：
  * **威胁组织与家族**：`Void Rabisu`（又称 `Tropical Scorpius`），主力后门 `RomCom` / `RomCom 3.0` RAT；伴随窃密器 `TrojanSpy.Win64.STEALDEAL`（又称 `SneakyStealer`）；关联勒索生态 `Cuba Ransomware`、`Industrial Spy` 勒索与赃物交易市场。
  * **被仿冒正版软件与像素级克隆诱饵域名（Trend Micro & CISA 披露）**：
    * 系统与运维工具：`WinDirStat`（`dirwinstat.com`）、`SolarWinds NPM`（`npm-solar.com`）、`Advanced IP Scanner`（`advanced-ip-scanners.com`）、`Veeam`（`veeame.com`）、`Devolutions Remote Desktop Manager / RDP`（`devolrdm.com`、`devolutionrdp.com`、`vectordmanagesoft.com`）、`GoToMeeting`（`gotomeet.us`）
    * 即时通讯与军政系统：`AstraChat`（`astrachats.com`，木马包 `astrachat.msi`）、`Signal` 等通讯工具（乌克兰语诱饵站 `lnfo-messengers.com`）、乌克兰军队 `DELTA` 态势感知系统官网仿冒站
    * 办公、密码与 AI 工具：`KeePass`（`pass-shield.com`）、`PDF Reader Pro`（`pdffreader.com`，仿冒 PDF Technologies, Inc. 产品）、`GIMP`（`gllmp.com`）、`ChatGPT4 Beta`（`chatgpt4beta.com`）、`cozy-sofware.com`、`singularlabs.org`；恶意广告中转站 `kagomadb[.]com`（曾同用于 Qakbot/Gozi）。
  * **代码签名证书与空壳公司伪装**：使用加拿大安大略省已更名/停业公司的代码签名证书（如 `Noray Consulting Ltd.`，其关联站 `firstbyteconsulting[.]com` 盗用已过期域名并保留俄语地图界面、网络图库/AI 伪造团队头像，另有诱饵站把商场地址和杂货店电话拼凑成“公司联系方式”）；CISA 另披露 Cuba 关联清除驱动 `ApcHelper.sys` 使用了 LAPSUS 泄露的 NVIDIA 证书签名。
  * **RomCom 3.0 释放模块与基础设施**：`astrachat.msi` → `InstallA.dll` → `%PUBLIC%\Libraries\prxyms<number>.dll`（COM 劫持加载器，CLSID `{C90250F3-4D7D-4991-9B69-A5C5BC1C2AE6}`）、`winipfile<number>.dll0`（Worker，本地回环端口 `5554-5600`）、`netid<number>.dll0`（Network C2）；按需下发组件 `PhotoDirector.dll`（截屏压缩 `PhotoDirector.zip`）、`procsys.dll`（`STEALDEAL`，数据写至 `%PUBLIC%\Libraries\BrowserData\Result`）、`wallet.exe`（加密货币钱包窃取）、`msg.dll`（即时通讯抓取）、`FileInfo.dll`（FTP 凭据窃取/上传）、`dsk.exe`（隐藏窗口便携版 `AnyDesk`）、`3proxy` / `plink` / `freeSSHd`（反向代理连接 `51.195.49.215`，硬编码账户 `john` / 密码 `eK6czNHWCT569L1xK9ZH`）、`7z.exe` / `7za.exe`；远端载荷解密密钥服务器 `94.142.138.244`（与 Vidar/StealC 共用第三方基础设施）。
  * **Cuba 关联核心哈希与勒索基础设施（CISA AA22-335A）**：含 `komar64.dll`（SHA-256: `8E64BACAF40110547B334EADCB0792BDC891D7AE298FBFFF1367125797B6036B`）、`netping.dll`（`f1103e627311e73d5f29e877243e7ca203292f9419303c661aec57745eb4f26c`）、`Psexesvc.exe`（`141b2190f51397dbd0dfde0e3904b264c91b6f81febc823ff0c33da980b69944`）、`zero.exe`（`3a8b7c1fe9bd9451c0a51e4122605efc98e7e4e13ed117139a13e4749e211ed0`）、`veeamp.exe`（`9aa1f37517458d635eae4f9b43cb4770880ea0ee171e7e4ad155bbdee0cbe732`）等 40 余项样本哈希，以及勒索通信邮箱 `inbox@mail.supports24[.]net`、`admin@cuba-supp[.]com`、`admin@encryption-support[.]com`、ToxID 与收款比特币钱包。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索窄域广告投毒与会议/政务主题鱼叉邮件引流

* **行为序列与强迫交互**：
  1. **恶意搜索广告（Malvertising）**：Void Rabisu 利用 Google Ads 提供的高精度广告主定向功能，仅向欧洲防务企业、系统管理员或援乌机构等特定高价值目标投放搜索推广链接。受害者搜索安装常用开源运维或通讯软件时点击推广广告，先落入中转域名（如 `kagomadb[.]com`），随后被重定向至对应软件的仿冒官网。
  2. **定向鱼叉邮件（Spear Phishing）**：针对政要与国际会议人群（如欧洲议会成员、DIGITALEUROPE Masters of Digital 会议与慕尼黑安全会议参会者），攻击者直接发送高度定制化的鱼叉链接邮件，诱导目标访问仿冒网站。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体邮件正文或广告文案原话。

#### 阶段 2：像素级克隆正版官网诱导下载木马化安装程序

* **行为序列与强迫交互**：
  1. 受害者进入像素级复制正版官网 HTML 代码与视觉排版的仿冒网站（如 `dirwinstat.com` 复刻 WinDirStat 导航栏与目录树截图、`devolrdm.com` 复刻 Devolutions 卡通搬运工下载倒计时页面、`vectordmanagesoft.com` 伪装远程桌面科普博客并展示 `MyRemotePC - Remote Desktop` 窗口）。
  2. 克隆站点提供与正版高度一致的版本说明（如 `"Latest version: 1.1.2"`）、本地化语言内容（部分面向乌克兰目标的站点 `lnfo-messengers.com` 直接采用乌克兰语）及“自动开始下载 / 点击手动下载”按钮，诱导管理员或普通用户下载木马化的 `.msi` 或可执行安装器（如 `astrachat.msi`）。
* **真实诱骗原话 / 界面文案**：

> **【像素级克隆官网下载页界面文案（`dirwinstat.com` / `devolrdm.com` / `vectordmanagesoft.com`）】**
> * `dirwinstat.com`：`"Latest version: 1.1.2"`（最新版本：1.1.2） / `"Windows Directory Statistics"`（Windows 目录统计） / `"WinDirStat is a disk usage statistics viewer and cleanup tool..."`（WinDirStat 是一款磁盘使用统计查看与清理工具……）
> * `devolrdm.com`：`"Thank you for your download..."`（感谢您的下载……） / `"Your download will start automatically. If not, please click..."`（您的下载将自动开始。若未开始，请点击……）
> * `vectordmanagesoft.com`：`"Software Synthetic"` / `"Benefits of Remote Desktop Software"`（远程桌面软件的优势）

![阶段 2 实景（报告原图）：像素级克隆 WinDirStat 官网的诱饵站点 dirwinstat.com 页面截图](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8f2e88260_d523e23c.png)

![阶段 2 实景（报告原图）：仿冒 Devolutions 远程桌面管理器的下载倒计时诱饵页面 devolrdm.com 截图](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8f2e88260_9c19351d.png)

![阶段 2 实景（报告原图）：伪装远程桌面介绍站点的诱饵页面 vectordmanagesoft.com 截图](../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8f2e88260_ebe7bdec.png)

#### 阶段 3：第三方合法公司数字签名掩护与本地安装向导执行

* **行为序列与强迫交互**：
  1. 受害者双击运行下载得到的安装包（例如 `astrachat.msi`）。由于攻击者采购了通过第三方服务商以加拿大空壳或停业公司名义（如 `Noray Consulting Ltd.`）签发的有效代码签名证书，Windows 系统与用户均不易察觉异常。
  2. 在安装过程中，安装包一方面在前端正常释放并安装合法的 `AstraChat` 即时通讯软件文件作为视觉掩护，另一方面静默通过 MSI `CustomAction` 表触发恶意 `InstallA.dll` 的 `Main()` 导出函数。
  3. **反分析前置门控**：样本普遍使用 `VMProtect` 加壳并开启默认反虚拟机检测，若检测到运行在未加固的虚拟机/沙箱环境中，会直接弹出错误提示框并中止退出；部分新变体还采用载荷加密，必须先连接第三方密钥服务器 `94.142.138.244` 拉取解密密钥才能激活二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导额外弹窗文字；反虚拟机命中时由 VMProtect 触发默认错误提示框中止运行。

#### 阶段 4：COM 劫持持久化、全能窃密与 Cuba/Industrial Spy 勒索联动

* **行为序列与强迫交互**：
  1. **COM 劫持与 `explorer.exe` 自重启激活**：`InstallA.dll` 在 `%PUBLIC%\Libraries\` 下释放 `prxyms<number>.dll`、`winipfile<number>.dll0` 与 `netid<number>.dll0`（编号取自注册表 `MachineGuid`），将 `HKCU\SOFTWARE\Classes\CLSID\{C90250F3-4D7D-4991-9B69-A5C5BC1C2AE6}\InProcServer32` 指向 `prxyms<number>.dll` 以覆盖 `HKLM` 默认项，随后重启 `explorer.exe` 强制加载恶意 Loader。
  2. **自动化域控侦察与多路窃密**：`netid` 通过本地回环端口（`5554–5600`）向 `winipfile` 派发 C2 指令。上线后服务端自动连续下发指令：运行 `nltest /domain_trusts` 探测域信任关系；下载并执行窃密器 `STEALDEAL`（`procsys.dll`）窃取 Chrome、Edge、Firefox、Chromium、Chrome Beta、Yandex 浏览器存储凭据、Cookie、浏览历史及已安装邮件客户端信息；调用指令 `32` 扫描 `%USERPROFILE%` 下桌面、文档、下载目录的 `.txt/.rtf/.xls/.xlsx/.pdf/.doc/.eml/.kdb/.ps1` 等 18 类敏感文件回传；按需下发 `PhotoDirector.dll` 截屏、`wallet.exe` 窃取钱包、`msg.dll` 抓取聊天消息、`FileInfo.dll` 窃取 FTP 凭据，以及通过指令 `34` 静默在隐藏窗口中启动便携版 `AnyDesk`（`dsk.exe`）回传连接 ID 接管桌面。
  3. **横向渗透与双重勒索收割（Cuba / Industrial Spy 关联链路）**：在关联企业入侵案件中，攻击者利用 RomCom RAT 与 Meterpreter HTTP/HTTPS 代理作为 C2 通道，配合 `Impacket`、Kerberoasting、LSASS 凭据转储（KerberCache）、ZeroLogon（CVE-2020-1472）及 CLFS 提权（CVE-2022-24521）取得域管权限，释放 `ApcHelper.sys` 终止安全工具，最终加密全网文件并留置勒索信实施“加密+数据公开”双重勒索（并将窃取数据上架至 Industrial Spy 暗网市场售卖）。
* **真实诱骗原话 / 界面文案**：

> **【Cuba 勒索信原文（CISA AA22-335A 披露 Sample Cuba Ransom Note 2）】**
> * `"Greetings! Unfortunately we have to report that your company were compromised. All your files were encrypted and you can’t restore them without our private key. Trying to restore it without our help may cause complete loss of your data. Also we researched whole your corporate network and downloaded all your sensitive data to our servers. If we will not get any contact from you in the next 3 days we will public it in our news site. You can find it there ( https[:]//cuba4ikm4jakjgmkeztyawtdgr2xymvy6nvgw5cglswg3si76icnqd.onion/ ) Tor Browser is needed ( https[:]//www.torproject.org/download/ ) ... Feel free to contact us with quTox ( https[:]//tox.chat/download.html ) Our ToxID: 37790E2D198DFD20C9D2887D4EF7C3E295188842480192689864DCCA3C8BD808A18956768271 Alternative method is email: inbox@mail.supports24[.]net"`（您好！遗憾地通知贵公司已遭入侵。贵方所有文件已被加密，没有我们的私钥无法恢复；在没有我们协助的情况下尝试恢复可能导致数据彻底丢失。同时我们已排查贵方整个企业内网并将全部敏感数据下载至我方服务器。若在未来 3 天内未收到贵方联系，我们将在新闻站点公开这些数据……可通过 quTox 或邮箱 `inbox@mail.supports24[.]net` 联系我们。）

---

### 真实样本静态逆向与代码对抗特征

* **MSI 释毒与基于 MachineGuid 的动态文件名生成**：
  * 诱饵包 `astrachat.msi` 的 `CustomAction` 表在正常安装 AstraChat 软件的同时执行 `InstallA.dll::Main()`，读取 `HKLM\SOFTWARE\Microsoft\Cryptography\MachineGuid` 生成整型后缀，在 `%PUBLIC%\Libraries\` 释放：
    * `prxyms<number>.dll`（Loader）
    * `winipfile<number>.dll0`（Worker，新版部分已改为由网络组件从 C2 动态拉取）
    * `netid<number>.dll0`（Network C2 组件）
* **COM 劫持持久化与导出函数转发（Forwarded Exports）**：
  * `InstallA.dll` 写入注册表键值劫持系统常用 COM 对象，使重启后的 `explorer.exe` 自动加载恶意 Loader；同时 `prxyms<number>.dll` 将自身导出函数全部转发至合法系统 DLL `actxprxy.dll` 以维持正常系统功能不崩溃，但在 DLL 入口点先通过 `rundll32.exe` 执行 `winipfile<number>.dll0` 与 `netid<number>.dll0` 的 `Main()` 导出函数：

```reg
[HKEY_CURRENT_USER\SOFTWARE\Classes\CLSID\{C90250F3-4D7D-4991-9B69-A5C5BC1C2AE6}\InProcServer32]
@="%PUBLIC%\\Libraries\\prxyms<number>.dll"
```

* **双组件本地回环架构与 42 条 Bot 指令协议**：
  * 网络组件（`netid`）与工作组件（`winipfile`）通过 `localhost` 环回套接字通信（优先尝试 `5554–5600` 端口范围，端口冲突时自动轮询可用组合）。
  * HTTP POST 通信包头部包含 4 字节递增 Session ID（每下发一条指令首字节加 1），载荷第 5 字节起标识方向（`0x01` 回传数据、`0x00` 接收指令）。
  * Trend Micro 共逆向枚举出 **42 条** 有效控制指令，关键指令包括：指令 `3`（`cmd.exe` 执行程序，如 `nltest /domain_trusts`）、指令 `5`（下载文件至受害机，支持按 4KB 块追加 **零字节填充** 如将目标文件膨胀至 3,846,144 字节以规避安全扫描限制）、指令 `8`（带 PID 欺骗创建进程）、指令 `12–14/18`（释放并运行 `PhotoDirector.dll::startWorker()` 截屏）、指令 `19/24`（下载并运行 `STEALDEAL` `procsys.dll::stub()` 窃取浏览器数据）、指令 `20–21/29–30`（部署 `3proxy`、`plink`、`freeSSHd` 建立反向 SSH 代理隧道）、指令 `32`（窃取 18 种文档与邮件文件）、指令 `34–36`（部署并以隐藏窗口启动便携版 AnyDesk `dsk.exe`）、指令 `45–48`（加载 `msg.dll::stW()` 与 `FileInfo.dll::fSt()`）。
* **二进制膨胀与多维免杀对抗**：
  * 载荷普遍采用 `VMProtect` 保护（内置反虚拟机弹窗阻断）及超大规模二进制 Overlay 填充（Binary Padding，观测到单个诱饵载荷通过附加无效字节膨胀至 **1.7 GB**，旨在突破自动化沙箱与终端杀毒引擎的文件体积上限）。
  * 后期样本对载荷体进行整包加密，必须联网请求 `94.142.138.244` 下载解密密钥后方可解密执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Void Rabisu's Use of RomCom Backdoor Shows a Growing Shift in Threat Actors' Goals | Trend Micro](https://www.trendmicro.com/en_us/research/23/e/void-rabisu-s-use-of-romcom-backdoor-shows-a-growing-shift-in-th.html)
  * [#StopRansomware: Cuba Ransomware (RomCom RAT Counterfeit Applications) | CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-335a)
