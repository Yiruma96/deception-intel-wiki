# [APT] APT34以版本不兼容提示诱导点击Excel启用宏横幅植入Clayslide后门

* **攻击类型**：APT 鱼叉式网络钓鱼 / 恶意宏文档与伪装弹窗诱骗（Clayslide 宏投递器、.NET / bat2exe 载荷伪装、DNS 隧道后门）
* **活跃时间与地区**：2016 年 5 月起持续活跃，本案核心波次覆盖 2017 年 11 月至 2018 年 6 月（2018 年 1 月曾针对中东政府机构投放早期 QUADAGENT 样本；2018 年 5 月 30 日、6 月 3 日及 6 月 26 日连续发动三波攻击） · 中东地区（针对中东公用事业公司、同国别技术服务提供商及政府部门） · Unit 42 追踪显示 QUADAGENT 为该组织公开披露的第 12 款自研定制工具，CLAYSLIDE 投放样本附带 758,272 字节 Mimikatz 凭据窃取工具，三波攻击中两波针对技术服务提供商、一波针对政府实体
* **涉事软件与样本**：
  * **威胁组织**：APT34（又名 OilRig、Helix Kitten）
  * **恶意家族与组件**：Clayslide（Excel 恶意宏投递文档）、ALMA Communicator（`SystemSyncs.exe`，定制 DNS 隧道后门）、Mimikatz 变种（`m6.e`）、QUADAGENT（PowerShell 下载器/后门）、ThreeDollars（关联 Word 宏投递文档，投放 ISMAgent）
  * **诱饵/落地文件名**：`<redacted> Technical Services.exe`（bat2exe 打包）、`tafahom.exe` / `Sales Modification.exe`（.NET 打包）、`Office365DCOMCheck.ps1` / `Office365DCOMCheck.vbs`、`SystemDiskClean.ps1` / `SystemDiskClean.vbs`、`AdobeAcrobatLicenseVerify.ps1`、`Out.jpg`、`%PUBLIC%\tmp.hta`、`_DnsInit.bat`
  * **C2 域名与基础设施**：`prosalar[.]com`（ALMA Communicator）、`rdppath[.]com`、`cpuproc[.]com`、`acrobatverify[.]com`（子域名 `www`、`resolve`、`dns`，解析至 `185.162.235[.]121`）、`msoffice-cdn[.]com`（`ns1`、`ns2`、`www`）
  * **SHA-256 哈希**：
    * `f37b1bbf5a07759f10e0298b861b354cee13f325bc76fbddfaacd1ea7505e111`（Clayslide 投递文档）
    * `2fc7810a316863a5a5076bf3078ac6fad246bc8773a5fb835e0993609e5bb62e`（ALMA Communicator / `SystemSyncs.exe`）
    * `2d6f06d8ee0da16d2335f26eb18cd1f620c4db3e880efa6a5999eff53b12415c`（Mimikatz 变种 `m6.e`）
    * `5f001f3387ddfc0314446d0c950da2cec4c786e2374d42beb3acce6883bb4e63`（QUADAGENT bat2exe PE，`Office365DCOMCheck.ps1`）
    * `d948d5b3702e140ef5b9247d26797b6dcdfe4fdb6f367bb217bc6b5fc79df520`（QUADAGENT .NET PE，`tafahom.exe` / `SystemDiskClean.ps1`）
    * `d7130e42663e95d23c547d57e55099c239fa249ce3f6537b7f2a8033f3aa73de`（QUADAGENT Word 宏文档，ClearSky 披露样本）
    * `1f6369b42a76d02f32558912b57ede4f5ff0a90b18d3b96a4fe24120fa2c300c`（早期 QUADAGENT 投递文档，`AdobeAcrobatLicenseVerify.ps1`）
    * `119c64a8b35bd626b3ea5f630d533b2e0e7852a4c59694125ff08f9965b5f9cc`（ThreeDollars 投递文档，投放 ISMAgent）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借失陷政务邮箱发动鱼叉钓鱼投递

* **行为序列与强迫交互**：
  1. **ALMA Communicator 波次（2017 年 11 月披露）**：APT34（OilRig）向中东地区某公用事业公司目标人员发送带有 Clayslide Excel 宏文档附件的鱼叉式网络钓鱼邮件。
  2. **QUADAGENT 三波攻击（2018 年 5 月—6 月）**：攻击者事先通过凭据窃取控制中东某政府机构的合法邮箱账号，将其作为跳板向同国别目标发送伪装成该国机构内部往来的鱼叉邮件，以隐藏境外真实攻击源：
     * 5 月 30 日与 6 月 3 日两波针对一家技术服务提供商（收件人邮箱无法通过常规搜索引擎检索到，表明来自预收集名单或失陷账号联系人），投递伪装为 `<redacted> Technical Services.exe` 的 bat2exe 可执行附件；
     * 6 月 26 日针对另一家政府实体，投递伪装为 `tafahom.exe`（及变体 `Sales Modification.exe`）的 .NET 可执行附件；
     * 同源关联波次中还使用内嵌诱饵图像的 Word 恶意宏文档（`d7130e42663e95d23c547d57e55099c239fa249ce3f6537b7f2a8033f3aa73de`）作为投递载体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段鱼叉邮件正文与标题具体话术。

#### 阶段 2：伪造「版本不兼容」工作表与「启用内容」诱导交互

* **行为序列与强迫交互**：
  1. **Clayslide Excel 诱饵路径**：受害者打开 Clayslide Excel 文档后，默认界面仅显示名为 `Incompatible` 的工作表，以“文档由新版 Excel 创建”为由阻止正常浏览，诱导用户点击 Office 顶部黄色安全警示栏中的 `Enable Content`（启用内容）按钮。
  2. **Word 宏诱饵路径（QUADAGENT 关联样本）**：受害者打开恶意 Word 文档后，页面展示诱导启用宏的诱饵提示图，催促用户点击 `Enable Content`；与传统 Clayslide 不同，该样本在启用宏后不再切换显示额外诱饵正文。
  3. **.NET PE 伪装报错路径（`tafahom.exe`）**：针对政府机构的 6 月 26 日攻击波中，受害者双击 `.exe` 附件后，为消除无响应引起的怀疑，程序立即弹出一个带有严重错误图标（`MsgBoxStyle.Critical`）的伪造报错对话框，让受害者误以为程序打开异常，同时在后台静默释放载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Clayslide Excel「Incompatible」工作表提示）】**
> * 初始展示名为 `"Incompatible"` 的工作表，声称该 Excel 文件由较新版本的 Excel 创建，用户需要点击 `"Enable Content"`（启用内容）才能查看文档。
>
> **【原文转述话术（QUADAGENT Word 恶意宏诱饵图提示）】**
> * 文档内置同类恶意宏文档常用的诱饵图片，要求用户点击 `“Enable Content”`（启用内容）。
>
> **【.NET Dropper 伪造系统报错弹窗原话】**
> * `"An error occurred while processing your request. code(2343)"`（处理您的请求时发生错误。代码(2343)）

#### 阶段 3：宏脚本拼接 HTA / 隐蔽提取载荷与计划任务持久化

* **行为序列与强迫交互**：
  1. **Clayslide Excel 宏执行链**：用户点击「启用内容」后，恶意宏首先取消隐藏并展示包含正常伪装内容的工作表麻痹受害者；同时读取 `Incompatible` 工作表特定单元格中的数据并拼接生成 `.HTA` 文件，保存至 `%PUBLIC%\tmp.hta` 并调用 `mshta.exe` 执行。
  2. **HTA 落地三件套与 Mimikatz 预置**：`tmp.hta` 中的 VBScript 创建目录 `%PUBLIC%\{5468973-4973-50726F6A656374-414C4D412E-2}`，解码并写入 3 个文件：`SystemSyncs.exe`（ALMA Communicator 主后门）、`m6.e`（758,272 字节的 Mimikatz 变种）以及 Base64 解码后的 `cfg` 配置文件（内含 C2 域名 `prosalar[.]com`）。VBScript 直接启动 `SystemSyncs.exe`，并通过 `Schedule.Service` COM 对象编程创建每 2 分钟以命令行参数 `"Lock"` 运行一次的计划任务。
  3. **QUADAGENT 多形态投递与持久化链**：
     * **bat2exe 变体**：从资源段用 RC4（多种 MD5 密钥）解密并经 ZLIB 解压出 PowerShell 脚本，先伪装为 `C:\Users\<username>\AppData\Roaming\Out.jpg`，再由批处理重命名为 `Office365DCOMCheck.ps1` 执行；
     * **.NET 变体**：弹窗同时将明文资源释放至 `%TEMP%\SystemDiskClean.ps1` 并通过 `cmd.exe /c powershell -exec bypass -file ...` 运行；
     * **Word 宏变体**：从页眉提取以 2 号白色字体视觉隐藏的 PowerShell 脚本，写入 `C:\programdata\Office365DCOMCheck.ps1`；
     * 落地后的 PowerShell 脚本经 `Invoke-Obfuscation` 混淆，在 `%TEMP%` 创建同名 `.vbs` 辅助脚本（如 `Office365DCOMCheck.vbs` / `SystemDiskClean.vbs`），并注册每 5 分钟运行一次的隐藏窗口计划任务实现持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（仅包含阶段 2 的伪造报错弹窗与伪装正常表格展示）。

#### 阶段 4：DNS 隧道指令交互、多协议回退 C2 与凭据窃取

* **行为序列与强迫交互**：
  1. **ALMA Communicator DNS 隧道通信与命令执行**：
     * 读取 `cfg` 配置后创建 `Download` 与 `Upload` 两个暂存目录；
     * 读取注册表 `SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProductId`（缺失则用 `00000-00000-00000-00000`），拼接 `<username>_<ProductId>` 计算 MD5，并按步长提取第 1、5、9、13、17、21、25、29 位字符构成 8 位主机唯一标识（如 `3d7f11b4`）；
     * 构造格式为 `[4位随机数]ID[8位主机ID]-0-2D-2D.prosalar[.]com` 的 DNS 查询向 C2 拉取任务，C2 通过 A 记录返回 IPv4 地址流（以 `36.37.94.33` 即 `$%^!` 标志开始，以 `33.33.94.94` 即 `!!^^` 标志结束），解码后生成 `_DnsInit.bat` 存入 `Download` 目录并通过 `cmd.exe` 执行，执行后自动拼接 `\r\nDEL /f /q "%~0"|exit` 自删除并将输出写入 `Upload\*.txt.Prc`；
     * 回传数据时每条 DNS 查询仅携带 10 字节十六进制数据（如 289 字节输出需 29 次查询）；鉴于下行通道每次查询仅传输 4 字节（传送 758,272 字节 Mimikatz 需 189,568 次查询），攻击者在投递阶段即随 Clayslide 直接预置 `m6.e`（Mimikatz）以就地窃取系统账号凭据。
  2. **QUADAGENT 三级回退 C2 与二阶段载荷更新**：
     * 检查注册表键 `HKCU\<任务名>`（如 `HKCU\Office365DCOMCheck`）中的 `<session id>_<pre-shared key>`，首次运行则依次尝试 HTTPS GET、HTTP GET（通过故意触发 `1/0` 除零异常跳转至异常处理块发起）与 DNS 隧道握手（`mail.<6位随机数>.<c2>`）；
     * 通过 `PHPSESSID` Cookie 维持会话或经 IPv6 AAAA 记录分片接收 AES 加密的 `hello<35位uuid>x<data>` 指令，覆盖原 `.ps1` 文件为二阶段载荷、清除旧注册表与计划任务并启动新脚本，随后回传 `bye<35位uuid>d` 确认回执。

![阶段 4 实景（报告原图）：ALMA Communicator 用于向 C2 拉取指令的 DNS 隧道子域名结构示意图（4995ID3d7f11b4-0-2D-2D.prosalar.com）](../assets/report_screenshots/p5_apt/unit42-paloaltonetworks--a4bcafba97_98eb4926.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段涉诈界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Clayslide HTA 释放与 COM 计划任务持久化特征**：
  * 从隐藏/伪装表 `Incompatible` 单元格拼接出 `%PUBLIC%\tmp.hta` 并调用 `mshta.exe` 解析内部 VBScript；放弃传统命令行 `schtasks.exe`，改用 `Schedule.Service` COM 对象编程注册每 2 分钟触发参数 `"Lock"` 的计划任务。
* **ALMA Communicator DNS 隧道编码与命令回传**：
  * C2 下发起始/结束 IPv4 标记：`36.37.94.33`（ASCII `$%^!`）与 `33.33.94.94`（ASCII `!!^^`）；
  * C2 下发的初始侦察批处理 `_DnsInit.bat` 片段：
    ```bat
    @echo off & chcp 65001
    echo %userdomain%\\%username% 2>&1 & echo %computername% 2>&1
    schtasks /query /FO List /TN "Google_{50726F6A656374-414C4D41-48747470}" /V | findstr /b /n /c:"Repeat: Every:" 2>&1
    schtasks /query /FO List /TN "Micro_{50726F6A656374-414C4D41-446E73-2}" /V | findstr /b /n /c:"Repeat: Every:" 2>&1
    ```
  * 外发数据 DNS 子域结构：
    `[random 4 digits]ID[unique identifier]-[number of DNS queries needed]-[string of hexadecimal bytes for sent data]-[string of hexadecimal bytes for filename being sent].prosalar[.]com`
* **QUADAGENT 多形态投递器与反分析对抗代码**：
  * **bat2exe 变体**：将载荷以 RC4+ZLIB 压缩隐藏为 `Out.jpg` 后重命名执行：
    ```bat
    @shift /0
    rename Out.jpg Office365DCOMCheck.ps1
    PowerShell -exec bypass -File .\Office365DCOMCheck.ps1
    ```
  * **.NET 变体**：先弹出伪造严重错误弹窗再执行临时目录脚本：
    ```csharp
    Interaction.MsgBox("An error occurred while processing your request. code(2343)", MsgBoxStyle.Critical, null);
    ```
    ```cmd
    cmd.exe /c powershell -exec bypass -file "C:\Users\Administrator\AppData\Local\Temp\SystemDiskClean.ps1"
    ```
  * **Word 宏页眉藏匿**：将 PowerShell 脚本设置为 **2 号白色字体** 藏匿于文档页眉中，宏通过遍历节页眉提取落地：
    ```vb
    Set rng = ActiveDocument.Sections(intSection).Headers(1).Range
    ```
  * **VBScript 无窗口计划任务持久化**：在 `%TEMP%` 写入单行 VBS 包装器并每 5 分钟静默调用：
    ```vbscript
    CreateObject("WScript.Shell").Run "" & WScript.Arguments(0) & "", 0, False
    ```
    ```cmd
    wscript.exe "Office365DCOMCheck.vbs" \"PowerShell.exe  -ExecutionPolicy bypass -WindowStyle hidden -NoProfile '<current PowerShell script>'  \"
    ```
  * **PowerShell 混淆与异常流控制**：利用开源工具 `Invoke-Obfuscation` 的 `Random Case + {} + Ticks`（随机大小写、花括号与反引号 `` ` ``）及 `Reorder`（如 `"{1}{0}" -f 'bar','foo'`）混淆变量与字符串；通过故意执行 `1/0` 除零异常触发 HTTP 回退通信分支；DNS 隧道自定义 Base64 映射将 `=`、`/`、`+` 分别替换为域名安全字符 `01`、`02`、`03`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: OilRig Deploys ALMA Communicator – DNS Tunneling Trojan](https://unit42.paloaltonetworks.com/unit42-oilrig-deploys-alma-communicator-dns-tunneling-trojan)
  * [Unit 42: OilRig Targets Technology Service Provider and Government Agency with QUADAGENT](https://unit42.paloaltonetworks.com/unit42-oilrig-targets-technology-service-provider-government-agency-quadagent)
