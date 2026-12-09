# [APT] ToddyCat投递伪装政务公文加密压缩包诱导双击触发白利用侧加载CurKeep与LoFiSe案

* **攻击类型**：国家级网络间谍 APT 攻击（政务公文加密归档鱼叉投递 + 重命名合法签名程序 DLL 侧加载白利用 + 多阶段加载器 `Update`/`VLC`/`Tailored` + 远控木马 `Ninja` 与机密文档定时收集外传组件 `LoFiSe` / `Pcexter` / `DropBox uploader`）
* **活跃时间与地区**：2020 年 12 月起持续活跃，2023 年 10 月披露最新工具链演进（Kaspersky Securelist 于 2023 年 10 月发表深度技术分析；Check Point Research 于 2023 年同步披露关联 `Stayin' Alive` 行动，注：Check Point 原始网页在本地抓取时返回 HTTP 403，本档案主体技术细节依据 Securelist 全文及既有归档核验记录） · 欧洲、中亚与东南亚高价值政务与电信机构（重点针对亚欧多国政府部委与电信运营商桌面终端及内网服务器）
* **涉事软件与样本**：
  * **威胁组织**：`ToddyCat`（早期常利用 Microsoft Exchange 暴露面漏洞入侵服务器，并向桌面终端投递恶意加载器与 `Ninja` / `Samurai` 后门；与 Check Point 追踪的 `Stayin' Alive` 行动共享基础设施）
  * **合法白利用宿主程序**：`rundll32.exe`（Windows 系统组件）、`vlc.exe`（VLC 媒体播放器，亦被重命名为 `VLCMediaUP.exe`、`vlcmediastatus.exe`）、`wusa.exe`（Windows Update 独立安装程序，用于进程注入）、`svchost.exe`（配置 `FontCacheSvc` 服务持久化）、`nclauncher.exe`（Pulse Secure Network Connect 8.3 带数字签名原程序，落地伪装为 `C:\Program Files\Windows Mail\AcroRd64.exe` 或 `C:\Program Files\Common Files\VLCMedia\VLCMediaUP.exe`）、`VSPerfCmd`（Visual Studio 性能采集工具，落地伪装为 `c:\windows\temp\googledrivefs.exe`、`c:\program files\windows mail\securityhealthsystray64.exe`、`c:\program files\common files\vlcmedia\vlcmediastatus.exe`）
  * **恶意模块与家族**：`CurKeep`（Check Point 归档命名）、标准加载器（`Update` 变体 `up.dll`/`x64.dll`/`1.dll` + `update.bin`；`VLC A`/`VLC B` 变体 `libvlc.dll` + `playlist.dat`）、定制机器绑定加载器 `Tailored loader`（`apibridge.dll` + `%CommonApplicationData%\Local\user.key`）、`Ninja` C++ 后门代理、`LoFiSe` 文件监控收集器（`DsNcDiag.dll`，互斥体 `MicrosoftLocalFileService`）、`Pcexter` OneDrive 外传器（`vspmsg.dll`，事件 `Global\SystemLocalPcexter`）、`DropBox uploader`（`db_org.exe` / `DB_SIMPLE.exe`）、被动 UDP 后门（`aspnet.exe` / `svl.exe`，防火墙放行规则 `SGAccessInboundRule` 监听 UDP 49683）、`CobaltStrike` C++ 加载器（`C:\ProgramData\Microsoft\mf\windef.dll`）、PowerShell 脚本释放器（`C:\users\public\mfc.exe`，参数 `letgo 3`，释放 `pro.ps1`）
  * **C2 与相关基础设施**：
    * `Ninja` C2：`solitary-dawn-61af.mfeagents.workers[.]dev`（`hxxps://solitary-dawn-61af.mfeagents.workers[.]dev/collector/3.0/`）
    * `CobaltStrike` C2：`www.githubdd.workers[.]dev`（`hxxps://www.githubdd.workers[.]dev/fam/mfe?restart=false`）
    * 持久化注册表项：`$HKLM\System\ControlSet\Services\FontCacheSvc`、`HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\SvcHost`（`fontcsvc` -> `FontCacheSvc`）
  * **样本 MD5 哈希（Securelist 披露）**：
    * 标准加载器 `Update` 变体：`97D0A47B595A20A3944919863A8163D1`
    * 标准加载器 `VLC A` 变体：`828F8B599A1CC4A02A2C3928EC3F5F8B`
    * 标准加载器 `VLC B` 变体：`90B14807734045F1E0A47C40DF949AC4`
    * 定制加载器 `Tailored loader`：`0F7002AACA8C1E71959C3EE635A85F14`、`D3050B3C7EE8A80D8D6700624626266D`、`D4D8131ED03B71D58B1BA348F9606DF7`
    * 被动 UDP 后门：`65AF75986577FCC14FBC5F98EFB3B47E`
    * `DropBox uploader`：`BEBBEBA37667453003D2372103C45BBF`
    * `LoFiSe`：`14FF83A500D403A5ED990ED86296CCC7`、`4AD609DDDF2C39CDA7BDBE2F9DC279FD`
    * `Pcexter`：`D0CD88352638F1AE101C2A13356AB6B7`、`318C16195F62094DADCC602B547BBE66`
    * Dropper（`mfc.exe`）：`C170F05333041C56BCC39056FECB808F`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递伪装政务公文主题的加密压缩包或桌面初始加载器

* **行为序列与强迫交互**：
  1. 针对政府部委与电信机构的桌面终端，ToddyCat（及关联 `Stayin' Alive` 行动）通过鱼叉钓鱼邮件向目标人员发送带有密码保护的归档压缩包或恶意加载器组件；同时在部分入侵路径中结合公开暴露的 Microsoft Exchange 服务器漏洞获取初始立足点。
  2. 归档包内将带有合法数字签名的可执行白程序重命名为与政务、行政命令或国际峰会通知高度贴合的文件名，并将同目录配套的恶意动态链接库（DLL）与加密载荷文件打包在同一文件夹下。
  3. 受害者依据邮件说明输入解压密码释放归档内容后，看到伪装成公文的可执行文件并双击打开，在无明显异常感知的情况下启动合法签名程序。
* **真实诱骗原话 / 界面文案**：原文（Securelist 全文）聚焦于后渗透与加载器工具链技术剖析，未披露具体钓鱼邮件正文原话；Check Point 关联报告原始页面在本地抓取时返回 HTTP 403，既有归档摘要记录该行动将载荷伪装为行政命令或国际峰会通知主题的加密压缩包诱导人员解压双击，并在既有档案中保留了如下关联归因原话：

> **【原文披露归因陈述（Check Point 既有归档摘录）】**
> * `"The threat actors behind the Stayin' Alive campaign utilize multiple unique loaders and downloaders, all connected to the same set of infrastructure, linked to ToddyCat."`（“Stayin' Alive 行动背后的威胁行为体使用了多种独特的加载器与下载器，它们均连接至同一套基础设施，并与 ToddyCat 存在关联。”）

#### 阶段 2：合法签名程序启动并侧加载同目录恶意 DLL 触发多级内存解密

* **行为序列与强迫交互**：
  1. 受害者双击启动伪装白程序（或由初始脚本调用 `rundll32.exe` / `vlc.exe`），合法进程按 DLL 搜索顺序优先加载同目录下的恶意 64 位动态链接库：
     - **`Update A` 变体**：由 `rundll32.exe` 加载 `update.dll` / `x64.dll` / `1.dll`，在 `DllMain` 中读取同目录加密载荷 `update.bin`，解密后调用导出函数 `Start` 在当前进程内存加载下一阶段。
     - **`VLC A` 变体**：由合法签名程序 `vlc.exe` 侧加载恶意 `libvlc.dll`（恶意逻辑位于 `libvlc_new` 导出函数），读取同目录 `playlist.dat` 解密并在当前进程内存加载下一阶段（导出函数 `_`）。
     - **`VLC B` 变体**：同样借 `vlc.exe` 侧加载 `libvlc.dll` 解密 `playlist.dat`，随后启动系统合法程序 `C:\Windows\System32\wusa.exe` 并通过 `CreateRemoteThread` 将解密后的 Shellcode 注入远程进程执行。
  2. 攻击者在部分先导渗透中也曾通过 `C:\ProgramData\Microsoft\mf\windef.dll` 解密内置 `"BIN"` 资源（XOR 密钥 `B0 9A E4 EA F7 BE B7 B0`）拉起 `CobaltStrike` Beacon 回连 `www.githubdd.workers[.]dev`，约 10 分钟后即跟进部署 `Ninja` 代理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段由合法签名白程序自动触发 DLL 侧加载与内存解密）。

![阶段 2 实景（报告原图）：ToddyCat 标准加载器基于 16 字节 XOR SEED 与 64 字节 IDX 缓冲区置乱生成 256 字节密钥的解密流程](../assets/report_screenshots/p5_apt/securelist-com-16533a48ef_f995c947.png)

#### 阶段 3：定制机器绑定加载器 `Tailored loader` 与 `Svchost` 服务持久化驻留

* **行为序列与强迫交互**：
  1. 进入核心主机后，ToddyCat 将通用加载器替换为针对单台受害主机定制的 `Tailored loader`（`apibridge.dll`，存放于 `%ProgramFiles%\Common Files\System\apibridge.dll` 或 `C:\System\apibridge.dll`），加密载荷保存于 `%CommonApplicationData%\Local\user.key`。
  2. `Tailored loader` 运行时通过 `CreateFileW` 打开 `\\.\PhysicalDrive0` 并调用 `DeviceIoControl` 获取物理磁盘型号，同时调用 `GetVolumeNameForVolumeMountPointA` 读取 `C:\` 卷 GUID，将两者依次作为 XOR 密钥修改 64 字节 `IDX` 索引块来解密 `user.key`，确保载荷仅能在目标机器上成功解密运行。
  3. 为实现长期持久化，攻击者修改注册表 `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\SvcHost` 添加 `fontcsvc = FontCacheSvc`，并创建服务 `$HKLM\System\ControlSet\Services\FontCacheSvc\Parameters`（`ServiceDll = %ProgramFiles%\Common Files\System\apibridge.dll`，`ServiceMain = Start`），迫使系统启动时由合法进程 `C:\Windows\system32\svchost.exe -k fontcsvc -s FontCacheSvc` 拉起加载器并最终在 `svchost.exe` 内存空间运行 `Ninja` 后门。
  4. 此外，攻击者还会通过 `netsh advfirewall firewall add rule name="SGAccessInboundRule" dir=in protocol=udp action=allow localport=49683` 放行防火墙，部署被动 UDP 后门 `c:\programdata\microsoft\network\aspnet.exe 49683` 作为备用持久化通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为系统服务注册与硬件绑定持久化阶段）。

![阶段 3 实景（报告原图）：Tailored loader 调用 CreateFileW 与 DeviceIoControl 查询 PhysicalDrive0 存储属性以生成主机绑定密钥的反汇编代码](../assets/report_screenshots/p5_apt/securelist-com-16533a48ef_fdfa13b1.png)

#### 阶段 4：内网横向探测、`LoFiSe` 涉密文档全盘搜集与云盘周期外传

* **行为序列与强迫交互**：
  1. 驻留后的 `Ninja` 代理（C++ 编写，新版改用按位 `NOT` 运算混淆配置并将互斥体移至 HTTP 头之后）为攻击者提供进程管理、文件系统操作、多路反向 Shell、任意进程注入、动态插件加载及 TCP 代理转发能力，回连 `solitary-dawn-61af.mfeagents.workers[.]dev`。
  2. 攻击者利用 `net group "domain admins" /dom`、`net group "domain computers" /dom | findstr %VALUABLE_USER%` 定位高价值目标主机，轮换盗用的域管凭据通过 `net use \\%REMOTE_HOST%\c$` 挂载共享目录，并循环创建、立即运行并随即删除远程 `schtasks` 计划任务（任务名伪装为 `"one"`、`"tpcd"` 等），配合 `impacket wmiexec` 与 PowerShell/BAT 采集脚本执行主机侦察与卡巴斯基进程（`avp.exe`）检测，将输出汇入 `c:\users\public\d` 并清除临时 `.ps1` 脚本。
  3. 针对高价值桌面与文件主机，攻击者再次利用白利用侧加载部署 `LoFiSe` 文档搜集器（将带签名的 Pulse Secure `nclauncher.exe` 重命名为 `AcroRd64.exe` 或 `VLCMediaUP.exe`，侧加载同目录 `DsNcDiag.dll`）：
     - 持续监控全盘所有驱动器的文件创建与修改事件，过滤大于 `6,400,000` 字节（约 6 MB）及路径含 `ProgramData` 或工作目录内的文件；
     - 匹配 `*.doc, *.docx, *.xls, *.xlsx, *.ppt, *.pptx, *.pdf, *.rtf, *.tif, *.odt, *.ods, *.odp, *.eml, *.msg` 等办公文档与邮件格式，计算 MD5 存入工作目录（`C:\Programdata\Microsofts\` 或 `C:\windows\temp\`）的 `Date.db` 数据库去重；
     - 每 3 小时将工作目录内新搜集的文件打包为带密码的 ZIP 归档，并触发全局事件 `Global\SystemLocalPcexter`。
  4. 最后，攻击者侧加载 `Pcexter`（以 Visual Studio `VSPerfCmd` 重命名为 `googledrivefs.exe` / `securityhealthsystray64.exe` / `vlcmediastatus.exe` 侧加载 `vspmsg.dll`），监听 `Global\SystemLocalPcexter` 事件并通过 OAuth 2.0 `refresh_token` 授权接口将打包文档上传至 Microsoft OneDrive；或使用 `DropBox uploader`（`db_org.exe %Dropbox Auth Bearer%`）上传 WinRAR/7z 分卷归档（`.z;.001;...;.015`）完成机密数据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为后渗透横向移动与后台静默文档外传）。

---

### 真实样本静态逆向与代码对抗特征

* **多层混淆与主机指纹绑定解密（`Standard` & `Tailored` Loader）**：加载器使用 16 字节静态 `XOR_SEED` 经洗牌与加法生成 256 字节 `XOR_KEY`，再结合内嵌 64 字节 `IDX` 缓冲区二次置乱后解密同目录 `.bin`/`.dat` 载荷；定制版 `Tailored loader` 进一步采集 `\\.\PhysicalDrive0` 磁盘型号与 `C:\` 卷 GUID（`GetVolumeNameForVolumeMountPointA`）异或修正 `IDX` 表，使加密载荷 `user.key` 无法脱离原始受害主机离线解密。
* **双重合法签名白利用与进程内/外注入**：`LoFiSe`（`DsNcDiag.dll`）与 `Pcexter`（`vspmsg.dll`）均采用独立第三方合法签名程序（Pulse Secure `nclauncher.exe`、Visual Studio `VSPerfCmd`）并重命名为系统常见组件（如 `AcroRd64.exe`、`googledrivefs.exe`、`securityhealthsystray64.exe`、`vlcmediastatus.exe`）完成侧加载；`VLC B` 变体则结合 `wusa.exe` 远程线程注入、`Tailored loader` 借 `svchost.exe` 服务组加载以隐匿执行上下文。
* **PE `.text` 段藏匿脚本与定时差异化采集脚本**：针对脚本类收集工具，攻击者将 PowerShell 代码直接嵌入专用释放器（`mfc.exe`）的 PE `.text` 代码段中，需传入正确口令参数（如 `letgo 3`）才释放并隐藏执行 `pro.ps1`；同时区分系统盘（仅遍历 `C:\Users` 最近 4 天内修改文档）与外接/辅助磁盘（遍历根目录最近 20 天内修改文档），再由 `rar.exe a -v200m` 分卷压缩并删除临时目录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stayin' Alive - Targeted Attacks Against Telecoms and Government Ministries in Asia - Check Point Research](https://research.checkpoint.com/2023/stayin-alive-targeted-attacks-against-telecoms-and-government-ministries-in-asia)
  * [ToddyCat: Keep calm and check logs | Kaspersky Securelist](https://securelist.com/toddycat-keep-calm-and-check-logs/110696)
