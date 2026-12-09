# [APT] DarkHydrus投递带密归档与伪装方案表格诱导启用内容部署RogueRobin案

* **攻击类型**：鱼叉式网络钓鱼 / 恶意文档与加密归档投递 / 社交工程诱导启用外部连接与宏内容
* **活跃时间与地区**：2016 年初起持续活跃；已知关键波次为 2018 年 7 月 15–16 日（`.iqy` 投递波次）及 2018 年 12 月–2019 年 1 月（`.xlsm` 投递波次） · 中东地区（至少针对 1 家中东政府机构）
* **涉事软件与样本**：
  * **伪装载体**：加密归档 `credential.rar`（密码 `123456`）；Excel Web Query 文件 `credential.iqy`（SHA-256: `cc1966eff7bed11c1faada0bb0ed0c8715404abd936cfa816cef61863a0c1dd6`）；远程载荷清单 `releasenotes.txt`（SHA-256: `bf925f340920111b385078f3785f486fff1096fd0847b993892ff1ee3580fa9d`）；带宏 Excel 文档 `.xlsm`（SHA-256: `e068c6536bf353abe249ad0464c58fb85d7de25223442dd220d64116dbf1e022`、`4e40f80114e5bd44a762f6066a3e56ccdc0d01ab2a18397ea12e0bc5508215b8`、`513813af1590bc9edeb91845b454d42bbce6a5e2d43a9b0afa7692e4e500b4c8`）
  * **恶意家族**：`RogueRobin`（PowerShell 版 `winupdate.ps1`，SHA-256: `36862f654c3356d2177b5d35a410c78ff9803d1d7d20da0b82e3d69d640e856e`；C#/.NET 移植版 `WindowsTemplate.exe`，SHA-256: `eb33a96726a34dd60b053d3d1048137dffb1bba68a1ad6f56d33f5d6efb12b97`、`f1b2bc0831445903c0d51b390b1987597009cc0fade009e07d792e8d455f6db0`、`5cc62ad6baf572dbae925f701526310778f032bb4a54b205bada78b1eb8c479c`）
  * **仿冒域名与 C2 基础设施**：载荷投递域名 `micrrosoft[.]net`；DNS 隧道 C2 域名包括 `Anyconnect[.]stream`、`Bigip[.]stream`、`Fortiweb[.]download`、`Kaspersky[.]science`、`microtik[.]stream`、`owa365[.]bid`、`symanteclive[.]download`、`windowsdefender[.]win`、`akdns[.]live`、`akamaiedge[.]live`、`edgekey[.]live`、`akamaized[.]live`、`0ffice365[.]agency`、`0ffice365[.]life`、`0ffice365[.]services`、`0nedrive[.]agency`、`corewindows[.]agency`、`microsoftonline[.]agency`、`onedrive[.]agency`、`sharepoint[.]agency`、`skydrive[.]agency`、`skydrive[.]services`；关联名称服务器 `ns102/ns103.kaspersky[.]host`、`tbs1/tbs2.microsoftonline[.]services`、`tvs1/tvs2.trafficmanager[.]live`；2019 年 C# 变体新增基于 Google Drive API 的 `x_mode` 备选 C2 通道

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件投递与带密归档诱骗

* **行为序列与强迫交互**：
  1. **2018 年 7 月波次**：攻击者于 2018 年 7 月 15 日至 16 日向中东目标政府机构发送阿拉伯语鱼叉邮件，附件为受密码保护的 RAR 归档 `credential.rar`。邮件正文要求收件人审阅附件中的文档，并直接给出解压密码 `123456`，以加密压缩包规避网关静态查杀。
  2. **2018 年 12 月–2019 年 1 月波次**：攻击者投放带宏 Excel 文档（`.xlsm`），文档本身未包含任何诱饵图片或内置提示文本；Unit 42 分析指出，诱导用户启用宏的指令很可能是通过鱼叉邮件正文随附传递的。
* **真实诱骗原话 / 界面文案**：

> **【鱼叉邮件正文原话（Unit 42 公布的阿拉伯语正文机翻英文）】**
> * `"Hi / Please review and review the attached file / Gratefully / Password: 123456"`（直译：“您好，请审阅并核查随附文件，感谢，密码：123456”）
>
> **【原文转述话术】**
> * 2018 年 7 月邮件正文以阿拉伯语撰写，要求收件人审阅归档内的文档，并附带开启 `credential.rar` 所需的密码 `123456`。
> * 2018 年底至 2019 年初的 `.xlsm` 投递文档内不含诱饵图像或说明文字，诱导点击 `"Enable Content"`（启用内容）的提示预期随投递邮件正文提供。

#### 阶段 2：本地解压提取与打开伪装表格载体

* **行为序列与强迫交互**：
  1. 受害者使用邮件提供的密码 `123456` 解压 `credential.rar`，释放出名为 `credential.iqy` 的 Excel Web Query 文本文件（内容仅包含指向 `hxxp://micrrosoft[.]net/releasenotes.txt` 的 URL）；或在 2018–2019 年波次中直接打开 `.xlsm` 工作簿文件。
  2. 受害者双击文件后，操作系统默认调用 Microsoft Excel 打开上述载体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内安全警示栏交互与二次确认授权

* **行为序列与强迫交互**：
  1. **`.iqy` 外部数据连接与命令启动交互**：Excel 默认禁止从远程服务器下载数据，并弹出安全通知对话框请求用户允许数据连接；用户点击启用后，Excel 从 `micrrosoft[.]net/releasenotes.txt` 拉取文本公式并写入工作表 `A0` 单元格，随即再次弹出确认访问远程数据/启动命令提示符的对话框，诱导用户点击同意执行。
  2. **`.xlsm` 宏启用交互**：打开 `.xlsm` 后，Excel 顶部显示禁用宏安全警告条，诱导用户点击 `"Enable Content"`（启用内容），随即自动触发 `Workbook_Open` 事件调用 `New_Macro` 子程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助 Excel 原生数据连接安全通知框与远程数据访问确认框，以及办公软件顶部 `"Enable Content"`（启用内容）按钮，诱导目标主动放行外部数据拉取、命令启动与宏代码执行。

#### 阶段 4：静默驻留、环境探测与双通道 C2 潜伏

* **行为序列与强迫交互**：
  1. **2018 年波次**：`releasenotes.txt` 中的表格公式通过命令提示符拉起 PowerShell，下载并执行伪装为系统更新脚本的 `winupdate.ps1`（RogueRobin PowerShell 版）。脚本检查未处于虚拟化/分析环境后，在 `%APPDATA%` 下释放持久化批处理与脚本并在 Windows 启动目录写入 `OneDrive.lnk` 快捷方式。
  2. **2019 年波次**：`New_Macro` 拼接字符串在 `%TEMP%` 写入 `WINDOWSTEMP.ps1` 与脚本组件 `12-B-366.txt`（`.sct`），调用 `regsvr32.exe`（`scrobj.dll`）绕过应用控制策略运行脚本；随后 `WINDOWSTEMP.ps1` 解码内置载荷并释放 C# 版 `WindowsTemplate.exe` 至模板目录，同时在启动目录创建 `OneDrive.lnk` 实现开机自启。
  3. 驻留后，RogueRobin 通过内置 `nslookup.exe` 发起定制 DNS 隧道通信（支持 `A`、`AAAA`、`AC`、`CNAME`、`MX`、`TXT`、`SRV`、`SOA` 等记录），回传主机信息并接收文件上传下载、PowerShell 执行及截屏等远控指令；2019 年 C# 变体还支持通过 DNS 下发 `x_mode` 指令切换至 Google Drive API 通道收发任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载体机制与签名伪装**：早期使用极少见的 `.iqy` 纯文本 Web Query 格式规避传统宏文件扫描；后期改用 `.xlsm` 并将文档创建时间篡改为常见伪造时间戳 `2006-09-16 00:00:00Z`（Last Modified 仍保留 2018-12 至 2019-01 真实记录）。所有 C2 域名均批量仿冒主流安全与云办公厂商（如 `micrrosoft[.]net`、`kaspersky[.]science`、`windowsdefender[.]win`、`0ffice365[.]agency`）。
* **混淆与执行链路**：PowerShell 版 `winupdate.ps1` 使用开源 `Invoke-Obfuscation` 的 `COMPRESS` 模式混淆；`.xlsm` 版利用 `Workbook_Open` -> `New_Macro` 拼接生成 `.sct` 组件与 PowerShell 释放器，通过合法系统组件 `regsvr32.exe` 加载 `scrobj.dll` 执行脚本组件以规避应用白名单限制，并使用 Base64 配合 `System.IO.Compression.GzipStream` 解压释放 `WindowsTemplate.exe`。
* **沙箱与调试对抗**：在执行远控前，PowerShell 与 C# 变体均通过 WMI（`win32_BIOS`、`Win32_ComputerSystem`、`win32_Processor`）校验 BIOS 版本/厂商特征（排查 `VBOX`、`bochs`、`qemu`、`VirtualBox`、`VM`、`XEN`、`VMware`）、物理内存是否低于 `2,900,000,000` 字节及 CPU 核心数是否小于等于 1，并枚举进程排查 `Wireshark` 与 `Sysinternals` 工具。C# 变体在每次发起 DNS 请求前均检测调试器附加状态，若检测到调试器则向合法域名 `676f6f646c75636b.gogle[.]co`（十六进制解码为 `goodluck`）发出探测解析后终止/干扰分析。
* **多协议 DNS 隧道与云盘 C2**：借助系统自带 `nslookup.exe` 轮询探测可用 DNS 记录类型，C# 变体采用字母-数字替换表（`h`–`q` 对应 `0`–`9`）混淆子域名中的进程 PID 与任务编号；当接收 `x_mode` 指令后，利用攻击者提供的 OAuth 凭据（`client_id`、`client_secret`、`refresh_token`）换取 Google Drive `access_token`，以 `<PID>.txt` 与 `<PID>-U.txt` 的文件修改时间（`modifiedTime`）变化轮询读取加密指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Threat Actor Group DarkHydrus Targets Middle East Government - Unit 42](https://unit42.paloaltonetworks.com/unit42-new-threat-actor-group-darkhydrus-targets-middle-east-government)
  * [DarkHydrus delivers new Trojan that can use Google Drive for C2 communications - Unit 42](https://unit42.paloaltonetworks.com/darkhydrus-delivers-new-trojan-that-can-use-google-drive-for-c2-communications)
