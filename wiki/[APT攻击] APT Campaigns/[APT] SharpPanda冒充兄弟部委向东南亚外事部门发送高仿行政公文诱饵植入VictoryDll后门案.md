# [APT] SharpPanda冒充兄弟部委向东南亚外事部门发送高仿行政公文诱饵植入VictoryDll后门案

* **攻击类型**：APT 鱼叉式网络钓鱼（Spearphishing Attachment）· 远程模板注入（Remote Template Injection）· Microsoft Word 公式编辑器漏洞利用（RoyalRoad RTF）· 内存多层加载器与定制远控后门
* **活跃时间与地区**：2017 年 7 月 – 2021 年 6 月（先驱测试版本 `MClient` / `SharpM` 编译时间为 2017 年 7 月 – 2018 年 6 月，本次完整监控行动于 2021 年 6 月 3 日由 Check Point Research 披露；C2 仅在工作日 `01:00 – 08:00 UTC` 下发载荷，且在 2021 年 5 月 1 日至 5 日休眠未下发任何载荷） · 东南亚某国政府及外事机构 · 披露 6 个文档样本 SHA-1、3 个 `5.t` 下载器样本、1 个 Loader 样本、1 个 `ServExe (x64)` 样本、1 个 `VictoryDll` 后门样本、8 个早期 `MClient` 样本、4 个 `Autostart_DLL` 样本及 3 个 C2 IP 地址
* **涉事软件与样本**：
  * **伪装身份与诱饵载体**：冒充目标国其他政府关联机构/兄弟部委发件人；高仿真实官方行政公文的武器化 DOCX 文档（通过远程模板连接至各受害者专属工作目录，目录名采用品牌词如 `ipad`、`surface`、`apple` 等以区分目标）
  * **恶意载荷与工具链**：`RoyalRoad` 变种生成的远程 RTF 漏洞模板（利用 Microsoft Word 公式编辑器历史漏洞）；下载器 `5.t`（原始名称 `Download.dll`，导出函数 `StartW`）；内存加载器（Loader，内置未使用的 `TXT` 资源 `SurvExe` / 内部名 `svchost.exe`）；最终定制后门 `VictoryDll_x86.dll`（导出函数 `MainThread`）；早期原型项目 `SharpM`（`MClient`、`AutoStartup_DLL`）
  * **持久化伪装名称**：计划任务 `Windows Update`（通过 `rundll32.exe` 每日调用 `%Temp%\5.t` 的 `StartW`）；早期 `MClient` 版本还曾在低权限、Windows 10 或存在卡巴斯基环境下写入注册表 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 键 `Intel USB3 Driver`
  * **C2 基础设施与通信路径**：`45.91.225[.]139`、`107.148.165[.]151`（托管于美国 Zenlayer）、`45.121.146[.]88`（第一阶段 C2 托管于中国香港及马来西亚的两家云服务商）；HTTP 路径 `http://<C&C IP>/<working_folder>/Main.php?Data=<encrypted_data>`（`User-Agent: Microsoft Internet Explorer`）及 `http://<C&C IP>/<working_folder>/buy/<hostname>.html`
  * **IOC 哈希列表（SHA-1）**：
    * 诱饵文档：`278c4fc89f8e921bc6c7d015e3445a1cc6319a66`、`42be0232970d5274c5278de77d172b7594ff6755`、`f9d958c537b097d45b4fca83048567a52bb597bf`、`fefec06620f2ef48f24b2106a246813c1b5258f4`、`548bbf4b79eb5a173741e43aa4ba17b92be8ed3a`、`417e4274771a9614d49493157761c12e54060588`
    * 可执行组件：`03a57262a2f3563cf0faef5cde5656da437d58ce` (`5.t`)、`388b7130700dcc45a052b8cd447d1eb76c9c2c54` (`5.t`)、`176a0468dd70abe199483f1af287e5c5e2179b8c` (`5.t`)、`01e1913b1471e7a1d332bfc8b1e54b88350cb8ad` (`loader`)、`8bad3d47b2fc53dc6f9e48debac9533937c32609` (`ServExe (x64)`)、`0a588f02e60de547969d000968a458dcdc341312` (`VictoryDll`)
    * 早期 `MClient`：`aa5458bdfefe2a97611bb0fd9cf155a06f88ef5d`、`4da26e656ef5554fac83d1e02105fad0d1bd7979`、`f8088c15f9ea2a1e167d5fa24b65ec356939ba91`、`0726e56885478357de3dce13efff40bfba53ddc2`、`7855a30e933e2b5c3db3661075c065af2e40b94e`、`696a4df81337e7ecd0ea01ae92d8af3d13855c12`、`abaaab07985add1771da0c086553fef3974cf742`、`7a38ae6df845def6f28a4826290f1726772b247e`
    * 早期 `Autostart_DLL`：`e16b08947cc772edf36d97403276b14a5ac966d0`、`c81ba6c37bc5c9b2cacf0dc53b3105329e6c2ecc`、`a96dfbad7d02b7c0e4a0244df30e11f6f6370dde`、`6f5315f9dd0db860c18018a961f7929bec642918`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒关联部委投递高仿公文鱼叉邮件

* **行为序列与强迫交互**：
  1. 攻击者面向东南亚某国政府机构的不同工作人员发起定向鱼叉式钓鱼，在部分案件中将邮件发件人伪造为该国其他政府关联机构，以降低收件人的安全戒心。
  2. 邮件附件为高度仿冒合法官方行政公文版式的武器化 `.docx` 文档，诱使目标政府雇员出于日常公务审阅需要双击打开附件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者将钓鱼邮件伪造为来自其他政府关联机构的公务来信，并附上外观逼真的官方行政公文高仿文档（"In some cases, the emails are spoofed to look like they were from other government-related entities. The attachments to these emails are weaponized copies of legitimate looking official documents"）。

#### 阶段 2：文档打开触发专属目录远程模板注入与公式编辑器漏洞利用

* **行为序列与强迫交互**：
  1. 受害者打开武器化 `.docx` 文档后，文档内部配置的外链模板机制自动向攻击者服务器发起 HTTP 请求，拉取下一阶段的远程 RTF 文件。
  2. 每一份诱饵文档对应的模板 URL 均遵循固定模式，但在工作目录名上使用品牌名称（如 `ipad`、`surface`、`apple` 等）对不同受害者进行隔离标识与追踪。
  3. 远程拉取的 RTF 模板由 `RoyalRoad` 武器化工具变种生成，内嵌恶意 OLE 对象并利用 Microsoft Word 公式编辑器（Equation Editor）历史漏洞执行内嵌 Shellcode，同时通过 RC4 算法（密钥 `123456`）解密包内载荷并释放为 `%Temp%\5.t`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪装系统更新建立持久化并按工作时段筛选目标下发内存加载器

* **行为序列与强迫交互**：
  1. RTF 漏洞释放的 Shellcode 创建名为 `Windows Update` 的系统计划任务，配置为每日通过 `rundll32.exe` 调用 `%Temp%\5.t` 的导出函数 `StartW` 以维持持久化。
  2. `%Temp%\5.t`（原名 `Download.dll`）启动后先进行 `Sleep` 前后本地时间差检测以规避沙箱时间加速，随后收集主机名、操作系统名称与版本、系统位数（32/64 位）、用户名、网卡 MAC 地址并通过 WMI 查询杀毒软件信息。
  3. 收集到的主机画像使用 RC4（密钥 `123456`）加密并 Base64 编码，伪装 `User-Agent: Microsoft Internet Explorer` 通过 HTTP GET 发送至 `http://<C&C IP>/<working_folder>/Main.php?Data=<encrypted_data>`，再从 `http://<C&C IP>/<working_folder>/buy/<hostname>.html` 轮询响应。
  4. 攻击者仅在工作日 `01:00 – 08:00 UTC` 人工评估受害者价值并开放载荷返回；若判定目标有价值，才返回经同样方式加密的下一阶段 Loader DLL。`5.t` 使用 FNV-1A64 校验解密消息前缀是否为 `A257` 并核对消息起始 MD5 后，直接将该 Loader DLL 加载进内存执行其 `StartW` 导出函数并回传执行结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内存加载器自解密通信并植入 VictoryDll 全功能窃密后门

* **行为序列与强迫交互**：
  1. 内存中的 Loader 首先创建互斥事件 `9DJ8;;L;'4299FDS12JS` 确保单实例运行，随后使用硬编码的 32 字节 XOR 密钥解密内嵌 Shellcode 并动态解析所需系统 API 哈希，从中读取 C2 IP、端口与标识符（如 `admin`）。
  2. Shellcode 向配置中的 C2 IP:端口发送 `CONNECT HTTP/1.1`，并紧随发送经 48 字节硬编码密钥 XOR 加密的标识符 `admin`；收到响应后以相同密钥解密并校验魔数 `0x11d4` 及 PE 头合法性，随后在内存中加载最终后门 `VictoryDll_x86.dll` 并执行其导出函数 `MainThread`。
  3. `VictoryDll` 使用同一套 C2 配置发起 `0x540`（Start conversation）握手请求，服务器返回 `0x541`（Get Victim Information）及一条新的 256 字节会话 XOR 密钥；此后双向全部指令与窃密数据均按 `[Size]` + 256 字节 XOR 加密的 `[TypeID]` 与 `[Data]` 格式传输，可执行文件读写增删改、进程/服务枚举、窗口标题枚举、TCP/UDP 连接表获取、注册表查询、`cmd.exe` 管道交互命令执行、屏幕截图及远程关机等全面间谍控制操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **RoyalRoad RTF 与 `5.t` 下载器特征**：
  * RTF 内嵌 OLE 包使用 RC4（密钥 `123456`）解密释放 `%Temp%\5.t`（原名 `Download.dll`），持久化计划任务名称为 `Windows Update`，命令行调用 `rundll32.exe %Temp%\5.t,StartW`（导出名与常见 Cobalt Strike DLL 相同）。
  * `5.t` 回传请求先经过 `Sleep` 前后时间差反沙箱检查，再通过 `Main.php?Data=...` 上报、从 `/buy/<hostname>.html` 拉取载荷；解密响应头部以 FNV-1A64 校验前缀 `A257` 并与载荷开头附加的 MD5 值比对。
  * 研究人员发现其中一台托管 Loader 的服务端曾短暂开启目录浏览且未解析 `Main.php`，暴露出服务端 PHP 片段：其功能为记录来访请求日期、IP 地址及解密后的数据至 `log.txt`。
* **内存 Loader 与未清理残留资源**：
  * 单实例事件名：`9DJ8;;L;'4299FDS12JS`。
  * 32 字节 Shellcode XOR 解密密钥：`[0x8a, 0x4e, 0xd1, 0xbb, 0xc4, 0xcc, 0x75, 0x3a, 0x4b, 0x5f, 0xe1, 0x99, 0x3a, 0x4b, 0x5f, 0x61, 0xd1, 0xbb, 0xc4, 0x50, 0xe4, 0x99, 0x3a, 0x4b, 0xe4, 0x99, 0xcc, 0x75, 0x3a, 0xe4, 0x90, 0x8a]`，并通过哈希动态解析 API 函数，规避静态导入表检测。
  * Loader 资源节 `TXT` 中残留未使用的 PE 文件 `SurvExe`（内部伪装名 `svchost.exe`，PDB 路径 `C:\Users\user\Desktop\0814-surexe\x64\SurvExe\x64\Release\SurvExe.pdb`），原设计用于将传入文件复制到 `%TEMP%\OEJFISDOFJDLK`。
* **`VictoryDll` 与早期 `MClient` / `SharpM` 的演化对比**：
  * **导出函数与配置混淆**：早期 `MClient`（属内部项目 `SharpM`）导出函数为 `GetCPUID`，配置以单字节 `0x56` XOR 或明文硬编码在后门内；2021 年 `VictoryDll` 改为由 Loader 加密 Shellcode 携带配置，后门导出函数更名为 `MainThread`，并将 `MClient` 原有的连接 XOR 密钥扩展为 256 字节作为 `VictoryDll` 初始密钥。
  * **持久化与提权演变**：早期 `MClient` 自带 `AutoStartup_DLL` 创建 `Windows Update` 计划任务，并在低权限/Windows 10/存在卡巴斯基时写入 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 键值 `Intel USB3 Driver`，且 2018 年版本含 `wusa.exe` UAC 绕过与键盘记录（`aa5458bdfefe2a97611bb0fd9cf155a06f88ef5d`）；`VictoryDll` 将持久化前移至 RTF 漏洞阶段，移除 UAC 绕过与键盘记录，仅通过尝试打开 `C:\Windows\l` 探测当前权限等级。
  * **连通性探测与归因线索**：部分测试版本使用 `www.baidu.com` 检测网络连通性，2018 年测试样本自中国上传至 VirusTotal；结合 `RoyalRoad` 工具链、工作日 `01:00 – 08:00 UTC` 运维时段及 2021 年 5 月 1 日至 5 日休眠停服特征，报告以中高置信度将其归因于某长期演进的中国关联威胁组织。
* **`VictoryDll` 核心 C2 指令消息表（Type ID）**：
  * `0x540` (Start Connection)、`0x541` (Get victim's info / Update XOR key)、`0x129D3` (Ack, 携带标识如 `admin`)、`0x120E` (None)、`0x2` (Send victim's information)、`0x4` (CDROM drives data)、`0x5`/`0x6` (Get Files data)、`0x7` (Create Process)、`0x8` (Rename File)、`0x9` (Delete File)、`0xa` (Read File)、`0x4C7` (Write to file)、`0xb`/`0xc`/`0xd` (Exit/Create/Write To Pipe)、`0xe` (Get Uninstalled software data)、`0xf` (Get windows text)、`0x10` (Get active processes data)、`0x11` (Terminate Process)、`0x12`/`0x13` (Get screenshot)、`0x14` (Get services data)、`0x15` (Get TCP/UDP tables)、`0x16` (Get registry key data)、`0x17` (Shutdown)、`0x18` (Exit process)、`0x19` (Restart current process)。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SharpPanda: Chinese APT Group Targets Southeast Asian Government With Previously Unknown Backdoor - Check Point Research](https://research.checkpoint.com/2021/chinese-apt-group-targets-southeast-asian-government-with-previously-unknown-backdoor)
