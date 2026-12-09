# [APT] Sandworm APT44 投毒KMS激活工具与假Windows更新定向投放

* **攻击类型**：国家级 APT 组织软件供应链/盗版软件投毒与系统更新伪装（利用盗版 Microsoft KMS 激活工具、仿冒 Windows 更新站点与多阶段加载器投递远控木马及定制后门）
* **活跃时间与地区**：2023 年末至 2025 年 1 月持续活跃（Mandiant 于 2024 年 4 月 18 日正式将 Sandworm 升级命名为 APT44；EclecticIQ 追踪到至少自 2023 年末起的 7 个关联分发活动，最近一次活跃观测为 2025 年 1 月 12 日） · 主要针对乌克兰 Windows 用户、企业及关键基础设施（CERT-UA 2023 年 4 月 3 日通报一起乌克兰公用事业公司员工安装盗版 Microsoft Office 导致工业控制系统 ICS 设备暴露风险的案例；宏观背景下，微软估算乌克兰公共部门约 70% 软件未获授权，2018 年 BSA 报告显示乌克兰软件盗版率约 80%）
* **涉事软件与样本**：
  * **归因组织**：Sandworm（又名 APT44、FROZENBARENTS、UAC-0145 / G0034，隶属俄罗斯总参谋部情报总局 GRU；同类手法亦曾由 GRU 关联集群 UNC4166 用于针对乌克兰政府的木马化 Windows 10 安装包投放）
  * **伪装诱饵与投放载体**：密码保护压缩包 `KMSAuto++x64_v1.8.4.zip`（BT 种子链接 `btdig[.]com/172d3750e3617526563dd0b24c4ba88f907622b9`）、仿冒微软激活程序、2024 年 11 月 25 日自乌克兰上传至 VirusTotal 的 PyInstaller 64 位 Python 3.13 伪装激活器（内含 `main.py`、`Functions.py`、`Functions_2.py`）以及 `kalambur[.]net` 伪装 Windows 更新压缩包 `WindowsUpdate.zip`
  * **恶意载荷家族**：`BACKORDER`（Go 语言编写的加载器，含新版 Go DLL `Runtime Broker.dll` 与 `stream.x86.x.dll`）、`Dark Crystal RAT`（`DcRAT`，含 `kms2023.exe` / `staticfile.exe`）及 `Kalambur`（C# 编写的 RDP/SSH 后门 `kalambur2021_v39.exe`）
  * **C2 IP 与域名集群**：IPv4 `5.255.122[.]118`；域名包括 `Activationsmicrosoft[.]com`、`kmsupdate2023[.]com`、`kms-win11-update[.]net`、`Windowsupdatesystem[.]org`、`ratiborus2023[.]com`、`Onedrivestandaloneupdater[.]com`、`Kalambur[.]net`、`Windowsdrivepack[.]com`、`akamaitechcdns.com`、`onedrivepack[.]com`，以及 Tor 隐匿服务域名 `2zilmiystfbjib2k4hvhpnv2uhni4ax5ce4xlpb7swkjimfnszxbkaid[.]onion`（WHOIS 注册邮箱含 `inekawaki@proton[.]me`、`asmohamed2030@protonmail[.]com`、`repgoti@proton[.]me`，集中使用 PDR Ltd. 与 GMO Internet, Inc. 注册商及 Cloudflare 域名解析）
  * **核心样本 SHA-256 哈希**：
    * 伪装微软激活程序（3 个）：`afc6131b17138a6132685617aa60293a40f2462dc3a810a4cf745977498e0255`、`ed5735449a245355706fc58f4b744251f6e499833f02a972f9bd448c28467194`、`fdc3f0516e1558cc4c9105ac23716f39a6708b8facada3a48609073a16a63c83`
    * `BACKORDER` 加载器（9 个）：`48450c0a00b9d1ecce930eadbac27c3c80db73360bc099d3098c08567a59cdd3`、`22c79153e0519f13b575f4bfc65a5280ff93e054099f9356a842ce3266e40c3d`、`a42de97a466868efbfc4aa1ef08bfdb3cc5916d1accd59cfffff1a896d569412`、`8cfa4f10944fc575420533b6b9bbcabbf3ae57fe60c6622883439dbb1aa60369`、`8a4df53283a363c4dd67e2bda7a430af2766a59f8a2faf341da98987fe8d7cbd`、`70c91ffdc866920a634b31bf4a070fb3c3f947fc9de22b783d6f47a097fec2d8`、`0e58d38fd2df86eeb4a556030a0996c04bd63e09e669b34d3bbc10558edf31a6`、`5bff08a6aa7a7541c0b7b1660fd944cec55fa82df6285166f4da7a48b81f776e`、`4b9e32327067a84d356acb8494dc05851dbf06ade961789a982a5505b9e061e3`
    * `Dark Crystal RAT (DcRAT)`（14 个）：`039c8dd066efa3dd7ac653689bfa07b2089ce4d8473c907547231c6dd2b136ec`、`0e58d38fd2df86eeb4a556030a0996c04bd63e09e669b34d3bbc10558edf31a6`、`1a1ffcbab9bff4a033a26e8b9a08039955ac14ac5ce1f8fb22ff481109d781a7`、`2de08a0924e3091b51b4451c694570c11969fb694a493e7f4d89290ae5600c2c`、`4b0038de82868c7196969e91a4f7e94d0fa2b5efa7a905463afc01bfca4b8221`、`7c0da4e314a550a66182f13832309f7732f93be4a31d97faa6b9a0b311b463ff`、`a00beaa5228a153810b65151785596bebe2f09f77851c92989f620e37c60c935`、`b45712acbadcd17cb35b8f8540ecc468b73cac9e31b91c8d6a84af90f10f29f8`、`cd7c36a2f4797b9ca6e87ab44cb6c8b4da496cff29ed5bf727f0699917bae69a`、`4b2e4466d1becfa40a3c65de41e5b4d2aa23324e321f727f3ba20943fd6de9e5`、`553f7f32c40626cbddd6435994aff8fc46862ef2ed8f705f2ad92f76e8a3af12`、`d774b1d0f5bdb26e68e63dc93ba81a1cdf076524e29b4260b67542c06fbfe55c`、`70cad07a082780caa130290fcbb1fd049d207777b587db6a5ee9ecf15659419f`、`c5853083d4788a967548bee6cc81d998b0d709a240090cfed4ab530ece8b436e`
    * `Kalambur` 后门（4 个）：`aadd85e88c0ebb0a3af63d241648c0670599c3365ff7e5620eb8d06902fdde83`、`7d92b10859cd9897d59247eb2ca6fb8ec52d8ce23a43ef99ff9d9de4605ca12b`、`d13f0641fd98df4edcf839f0d498b6b6b29fbb8f0134a6dae3d9eb577d771589`、`dd7a9d8d8f550a8091c79f2fb6a7b558062e66af852a612a1885c3d122f2591b`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：战略情报背景与盗版/更新诱饵投毒

* **行为序列与强迫交互**：
  1. 俄罗斯军事情报机构支撑的 APT44（Sandworm）长期执行涵盖情报刺探、网络破坏与信息心理影响的全谱系作战，自俄乌战争爆发第二年起逐步将行动重心从纯破坏转向支撑前线作战的情报收集（Mandiant 统计其 2014–2019 年及 2022–2023 年多阶段行动覆盖政府、电信、金融、媒体、能源与交通等关键部门）。
  2. 利用战时经济压力下乌克兰企业、个人乃至公共机构高度依赖未授权盗版软件的薄弱面，攻击者在乌克兰语论坛、盗版资源站（warez sites）及 BT 种子平台发布带毒破解工具，如名为 `KMSAuto++x64_v1.8.4.zip` 的加密压缩包，瞄准试图绕过 Windows 授权校验的用户。
  3. 同时，攻击者批量注册仿冒微软激活与系统更新主题的域名（如 `kms-win11-update[.]net`、`windowsupdatesystem[.]org`、`ratiborus2023[.]com`、`kalambur[.]net` 等），并在 2025 年 1 月 12 日的最新一波行动中继续使用近似拼写域名（typosquatted domain）投放木马。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以 Windows KMS 激活工具（`KMSAuto++x64_v1.8.4.zip`）、Office 激活脚本及 Windows 系统更新包（`WindowsUpdate.zip`）作为下载与运行诱饵，迎合用户激活操作系统或更新系统的日常需求。

![阶段 1 实景（报告原图）：Mandiant 绘制的 APT44（Sandworm）情报窃密、网络攻击与信息影响三线全谱系作战框架图](../../assets/report_screenshots/p1_perm/cloud-google-com-cc62051367_3a4bcbf3.png)

![阶段 1 实景（报告原图）：Mandiant 梳理的 APT44 战前（2014–2019）重大网络破坏与干扰行动时间线](../../assets/report_screenshots/p1_perm/cloud-google-com-cc62051367_a3cae7f3.png)

#### 阶段 2：诱导下载运行伪装程序并呈现假激活界面

* **行为序列与强迫交互**：
  1. **分支 A（BT 种子 `KMSAuto++` 变种）**：受害者下载密码保护压缩包 `KMSAuto++x64_v1.8.4.zip` 并解压执行伪装激活程序；程序在前台立即展示一个逼真的假 Windows 激活界面以稳住用户，掩护后台同步初始化 Go 语言编写的 `BACKORDER` 加载器。
  2. **分支 B（2024 年 11 月 Python 打包激活器变种）**：受害者运行由 PyInstaller 编译的 64 位 Python 3.13 可执行文件后，内嵌的 `Functions.py` 从 GitHub 仓库下载真实可用的 Windows/Office 激活脚本压缩包并解压至 `%LOCALAPPDATA%\Microsoft-Activation-Scripts`，同时向受害者展示操作界面，令用户误以为正在正常使用开源激活工具。
  3. **分支 C（`kalambur[.]net` 假更新变种）**：受害者从仿冒更新站点获取并执行伪装为 Windows 更新组件的 C# 程序 `kalambur2021_v39.exe`（或下载 `WindowsUpdate.zip`）。
  4. **历史实际受损案例（CERT-UA 2023 年 4 月 3 日通报）**：乌克兰一家公用事业公司员工安装盗版 Microsoft Office，无意间执行了捆绑的 `DarkCrystal RAT` 与 `DWAgent` 远程监控管理（RMM）软件，致使攻击者获得了该公司信息与通信系统（ICS）设备的未授权访问权限，直接威胁运营技术（OT）环境安全。
* **真实诱骗原话 / 界面文案**：原文未披露伪装激活器与更新界面内的逐字文案，仅记录其向前台展示假 Windows 激活窗口或激活脚本用户界面。

#### 阶段 3：后台关闭 Windows Defender、停用更新与建立持久化

* **行为序列与强迫交互**：
  1. **破坏系统防御（Defender 排除与停用）**：
     * `BACKORDER` 加载器在后台调用 `powershell.exe -Command Add-MpPreference –ExclusionPath <Folder-Path>` 将恶意目录加入 Windows Defender 排除列表，并结合 `WMIC.exe`、`reg.exe`、`sc.exe` 等系统自带工具查询并削弱 Defender 防护状态。
     * PyInstaller 变种的 `Functions_2.py` 进一步关闭 Defender 扫描并停止 Windows Update 服务，随后将恶意 DLL（`Runtime Broker.dll`、`stream.x86.x.dll`）释放至 `%LOCALAPPDATA%\Microsoft-Activation-Scripts` 目录。
  2. **拉取二阶段载荷与多路径持久化**：
     * 早期 `BACKORDER` 变种通过函数 `main_convert_B64_to_Str()` 解码得到 `kmsupdate2023[.]com/kms2023.zip`，再由 `main_get_zip()` 下载高度混淆的 `DcRAT` 落地到 `\AppData\Roaming\kms2023\kms2023.exe` 与 `\AppData\Local\staticfile.exe`，并调用 `schtasks.exe` 注册 `staticfiles` 与 `staticfile` 两个计划任务以高权限持续运行。
     * PyInstaller 变种注册名为 `OneDrive Reporting Task-S-1-6-91-2656291417-2341898128-2085478365-1000` 的计划任务，在每次用户登录时执行 `rundll32.exe %LOCALAPPDATA%\Microsoft-Activation-Scripts\stream.x86.x.dll,ExportedFunction`，并由 Go 语言新版 `BACKORDER` DLL `Runtime Broker.dll` 尝试从 `https://activationsmicrosoft[.]com/activationsmicrosoft.php` 下载二阶段载荷。
     * `Kalambur` 变种释放内置 PowerShell 脚本，创建每 60 分钟以 `SYSTEM` 身份运行 `rata.vbs` 的计划任务 `WindowsUpdateCheck`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：DcRAT 全量窃密与 Kalambur Tor/RDP/OpenSSH 多通道后门接管

* **行为序列与强迫交互**：
  1. **`DcRAT` 情报窃密（`kms2023.exe`）**：连回 C2 `onedrivepack[.]com/pipe_RequestPollUpdateProcessAuthwordpress.php`，持续回传受害终端的桌面截图、键盘记录、浏览器 Cookie/浏览历史/保存的凭据、主流 FTP 客户端凭据、系统主机名/用户名/语言设置/已安装软件列表以及保存的信用卡信息。
  2. **`Kalambur` 隐蔽多通道控制（`kalambur2021_v39.exe`）**：
     * 终止既有 Tor 服务后安装自有 Tor 服务并配置 `127.0.0.1:9050` SOCKS5 代理，使用 `curl.exe` 通过 SOCKS5 隧道连接暗网 `.onion` C2（`2zilmiystfbjib2k4hvhpnv2uhni4ax5ce4xlpb7swkjimfnszxbkaid[.]onion`）；
     * 通过 `ident.me` 获取公网 IP 并查询 `Win32_ComputerSystemProduct` 的 UUID，暂存于本地（`ip0`、`uuid0`、`cn0`）后外传；
     * 从 `kalambur[.]net` 下载 `WindowsUpdate.zip`（含 `searchindex.exe`）与用于 DLL 注入及 Tor 浏览器部署的 `hid.dll`（存放于 `CommonProgramFiles\Microsoft Shared\ink\`）；
     * 静默安装 `Win32-OpenSSH` 并在防火墙放行 TCP 22 端口；
     * 修改注册表与防火墙以启用 3389 端口的 RDP 服务、降低安全层要求，并创建或重新启用隐藏管理员账户（如 `Admin` 或 `WGUtilityOperator`，预设口令 `1qaz@WSX`），同时在登录界面中隐藏该账户；
     * 最后清理 OpenSSH MSI 安装包、下载的 ZIP 压缩包与辅助 `.vbs` 脚本等落地痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Mandiant 统计的 APT44 2022–2023 年在乌克兰战时行动六阶段演进与重心向间谍窃密转移图](../../assets/report_screenshots/p1_perm/cloud-google-com-cc62051367_4c2fdfe3.png)

---

### 真实样本静态逆向与代码对抗特征

* **`BACKORDER` 加载器（Go 语言）静态与防御规避特征**：
  * **PE 节区与关键函数**：`.data` 节区以明文形式保留载荷名称 `kms2023`；反汇编显示由 `main_convert_B64_to_Str()` 还原 Base64 编码 URL `kmsupdate2023[.]com/kms2023.zip`，并由 `main_get_zip()` 拉取执行。
  * **残留调试符号与俄语构建线索**：新版 Go DLL `Runtime Broker.dll` 未剥离调试路径，暴露原始构建路径与用户名 `New_dropper.go`、`C:/updatescheck/main.go`、`C:/Users/IEUser/Desktop/Majestic/14.11/New_droper.go`、`C:/Users/IEUser/Desktop/Majestic/14.11/Droper.go`（`IEUser` 对应微软官方测试虚拟机默认账户）；PyInstaller 变种 `Functions.py` 与 `Functions_2.py` 亦残留俄语注释与报错输出（如 `"Permission error while creating file: {target_file_path}"` 对应俄语输出及切换工作目录的俄语注释）。
  * **LOLBAS / LOLBIN 命令特征**：
    * `powershell.exe -Command Add-MpPreference –ExclusionPath <Folder-Path>`
    * `WMIC.exe`（查询 `Win32_NetworkAdapter` 或调用 `/NAMESPACE:\root\Microsoft\Windows\Defender` 下 `MSFT_MpPreference` 添加 `ExclusionPath=`）
    * `reg.exe`（查询 `Windows Defender` `DisableAntiSpyware`）
    * `sc.exe`（`query WinDefend` / `query SecurityHealthService`）
    * `schtasks.exe`（注册持久化计划任务）
* **`Kalambur` 后门（C# + 内嵌 PowerShell 资源脚本）对抗特征**：
  * 进程及网络侧关键行为：`curl.exe` 命令行携带 `socks5h://127.0.0.1:9050` 或 `.onion/` 访问隐匿 C2；`WindowsUpdateCheck` 计划任务每 60 分钟以 `SYSTEM` 执行 `rata.vbs`；开放防火墙 TCP 22（`Win32-OpenSSH`）与 TCP 3389（RDP），通过注册表隐藏新建管理员账户并删除安装残留文件。
* **公开检测规则摘要（EclecticIQ 发布）**：
  * **YARA 规则 `MAL_BACKORDER_LOADER_WIN_Go_Jan23`**：匹配小于 10MB 的 PE 文件、Go Build ID、字符串 `"powershell Add-MpPreference -ExclusionPath"`、上述 `Droper.go` 调试路径或 `main.getUpdates.func` / `main.obt_zip` / `main.obtener_zip` / `main.get_zip` / `main.show_pr0gressbar` / `main.pr0cess` 等函数名模式。
  * **Sigma 检测规则**：`Kalambur Backdoor TOR/SOCKS5 Detection`（基于 `curl.exe` 进程创建命令行中的 `socks5h://127.0.0.1:9050` 与 `.onion/`）以及 `Suspicious Windows Defender Exclusion in BACKORDER Loader`（覆盖 `WMIC.exe`、`reg.exe`、`sc.exe`、`powershell.exe` 针对 Defender 的查询与排除命令）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mandiant: APT44 Unearthing Sandworm](https://cloud.google.com/blog/topics/threat-intelligence/apt44-unearthing-sandworm)
  * [EclecticIQ: Sandworm Trojanized KMS Activation Tools](https://blog.eclecticiq.com/sandworm-apt-targets-ukrainian-users-with-trojanized-microsoft-kms-activation-tools-in-cyber-espionage-campaigns)
