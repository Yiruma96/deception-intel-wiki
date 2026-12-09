# [APT] Earth Kasha针对日台印机构发送鱼叉诱饵文档与侧加载包植入LODEINFO及NOOPDOOR后门案

* **攻击类型**：鱼叉式网络钓鱼（第一阶段行动）/ 公网边界应用漏洞利用与 DLL 侧加载、可信系统工具代理执行（第二阶段行动）
* **活跃时间与地区**：2019 年起持续活跃（Campaign #1：2019–2023 年；Campaign #2：2023 年初–2024 年初持续） · 日本（主要目标）、中国台湾及印度（涵盖公共机构、国际事务人士、政界与学术研究人员，以及制造、航空、高科技企业和政府机关）
* **涉事软件与样本**：
  * **恶意家族与加载器**：`LODEINFO`（v0.6.9、v0.7.1、v0.7.2、v0.7.3）、`LODEINFOLDR Type 2`（又称 `FaceLoader`）、`NOOPDOOR`（又称 `HiddenFace`）、`NOOPLDR Type 1`（XML 内嵌 C#）与 `NOOPLDR Type 2`（DLL）、`GOSICLOADER`（Go 语言 Shellcode 加载器）、破解版 `Cobalt Strike`（疑似 `CSAgent`，水印含 `666666`）、`MirrorStealer`
  * **被滥用合法宿主与注入目标**：`jcef_helper.exe`（侧加载恶意 `libcef.dll`）、`SfsDllSample.exe`（侧加载恶意 `SfsDll32.dll`）、`symstore.exe`（侧加载并读取 `symstore.exe_config`）、`MSBuild.exe`（执行伪装为 `mssitlb.xml` / `UIAnimation.xml` 的 XML 工程）；内存注入目标合法系统进程 `rdrleakdiag.exe`、`tabcal.exe`、`wuauclt.exe`
  * **公网应用漏洞与内网工具**：Array AG（`CVE-2023-28461`）、Proself（`CVE-2023-45727`）、FortiOS/FortiProxy（`CVE-2023-27997`）；合法系统工具 `csvde.exe`、`nltest.exe`、`quser.exe`、`vssadmin`、`schtasks.exe`、`sc.exe`、`makecab`
  * **C2 模板与本地落盘特征**：DGA 模板 `http://$j[].srmbr[.]com/#180`、`hxxp://$earth[.]hopto[.]org:443/`；防火墙入站放行规则名 `"Cortana"`（TCP/47000）；`NOOPLDR` 注册表持久化路径 `(HKLM|HKCU)\Software\License\{HEX}` 与 `HKCU\SOFTWARE\Microsoft\COM3\<RANDOM_HEX_STRING>`；`MirrorStealer` 暂存输出 `%temp%\31558.TXT`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件投递与公网入口突破

* **行为序列与强迫交互**：
  1. **早期鱼叉行动（LODEINFO Campaign #1，2019–2023 年）**：Earth Kasha 长期向日本公共机构、国际事务相关人员、政要及高校学术研究者发送鱼叉式钓鱼邮件，通过业务或学术主题诱饵文档诱导收件人在终端打开并触发恶意加载链。
  2. **新波次转向（LODEINFO Campaign #2，2023 年初–2024 年初）**：攻击范围扩展至中国台湾及印度的高科技企业、制造航空私营机构与政府部门，除延续既有后门工具链外，初始接入方式转向利用公网暴露的企业应用漏洞（包括 Array AG SSL-VPN、Proself 文件存储服务以及 FortiOS/FortiProxy 0-day 漏洞），直接突破边界进入受害内网。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 趋势科技报告指出，Earth Kasha 自出现以来即以鱼叉式钓鱼邮件（spear-phishing emails）定向针对公共机构与学术研究人员（`"Earth Kasha has been known to have targeted public institutions and academics with spear-phishing emails since their emergence."`），并在 2023 年起结合公网应用漏洞拓展至高价值政企目标。原文未披露具体邮件正文或钓鱼页面截图文字。

#### 阶段 2：合法程序 DLL 侧加载与可信编译工具代理启动

* **行为序列与强迫交互**：
  1. 攻击者在目标主机部署成套“合法签名宿主程序 + 恶意同名 DLL / 配置数据”组合，或通过管理员共享（`c$\windows\temp\`、`C$\Windows\system32\`）分发组件并注册计划任务或 Windows 服务实现持久化。
  2. **GOSICLOADER 侧加载链**：利用合法宿主 `jcef_helper.exe` 通过 DLL 搜索顺序侧加载恶意 `libcef.dll`（GOSICLOADER），在内存中解密运行疑似 `CSAgent` 破解版 Cobalt Strike Beacon。
  3. **LODEINFO 侧加载链**：将合法应用 `SfsDllSample.exe` 注册为计划任务，启动时侧加载恶意 `SfsDll32.dll`（`LODEINFOLDR Type 2`），从宿主合法数字签名结构中提取并解密下一阶段载荷。
  4. **NOOPLDR 两条并行加载路径**：路径 A 将 `MSBuild.exe` 与内嵌 C# 的 XML 工程（如伪装为 `UIAnimation.xml`）注册为计划任务，运行时动态编译执行 `NOOPLDR Type 1`；路径 B 利用带 `-install` 参数的合法宿主（如 `symstore.exe`）侧加载 `NOOPLDR Type 2` DLL 自注册为 Windows 服务，并读取同目录下 `<宿主进程名>_config`（及伪装为 `ComputerToastIcon.contrast-white.dat` 的加密体）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内存注入合法系统进程与多通道后门驻留

* **行为序列与强迫交互**：
  1. **载荷解密与注册表隐匿**：`NOOPLDR Type 1` 与 `Type 2` 在首次运行时校验磁盘上的加密载荷头（SHA-256 校验或结构头验证），解密成功后立即删除磁盘加密文件，随后结合受害主机的 `MachineId`（`HKLM\Software\Microsoft\SQMClient\MachineId`）与主机名派生密钥重新加密，写入 `(HKLM|HKCU)\Software\License\{HEX}` 或 `HKCU\SOFTWARE\Microsoft\COM3\<RANDOM_HEX_STRING>`，实现“一机一密”的无文件化配置存储。
  2. **系统调用级进程注入**：加载器计算当前系统版本的原生系统调用号（`NtProtectVirtualMemory`、`NtWriteVirtualMemory`、`NtCreateThreadEx`），将解密后的 `NOOPDOOR` 等最终载荷注入 `rdrleakdiag.exe`、`tabcal.exe` 或 `wuauclt.exe` 等系统合法进程内存中执行。
  3. **双模式与自适应通信**：`LODEINFO`（v0.6.9–v0.7.3）支持直接内存加载 DLL/Shellcode 并新增进程管理、按键记录、自启及 `runas` 等指令；`NOOPDOOR` 在主动模式下按工作日时段（周一至周五 8:30–19:30）适配企业 HTTP 代理，通过每日变更的 DGA 域名在 TCP/443 端口采用 RSA-2048 协商对称密钥通信；在被动模式下则添加名为 `"Cortana"` 的 Windows 防火墙规则放行 TCP/47000 监听，并支持从 `%temp%\{HEX}.tmp` 按需加载扩展模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（被动模式防火墙规则及未支持指令仅存在系统侧标识 `"Cortana"` 及返回提示 `"This function is not supported by server!"`）。

![阶段 3 实景（报告原图）：GOSICLOADER 通过 jcef_helper.exe 侧加载 libcef.dll 在内存中运行 Cobalt Strike Beacon 流程](../assets/report_screenshots/p5_apt/www-trendmicro-com-831da726b2_3bca0d10.png)

#### 阶段 4：内网侦察、凭据收割与横向外传

* **行为序列与强迫交互**：
  1. **域环境与内网文档测绘**：操作员借助 `csvde.exe`、`nltest.exe`、`quser.exe` 收集 Active Directory 配置、域信任关系与在线用户，并递归检索文件服务器中的网络拓扑与资产清单文档（如 `All PC List.xlsx`、`All IP List.xlsx`、`Network Diagram.xlsx`）。
  2. **多维度凭据窃取**：在客户端主机运行定制窃密器 `MirrorStealer`，从 Chrome/Firefox/Edge/IE 浏览器、Outlook/Thunderbird/Becky/Live Mail 邮件客户端、组策略首选项及 SQL Server Management Studio 中导出凭据至 `%temp%\31558.TXT` 供人工查看并清理；在域控服务器上则滥用 `vssadmin` 卷影副本提取 `ntds.dit`、`SYSTEM` 与 `SAM` 凭据库获取域管理员权限。
  3. **横向扩散与隐蔽外传**：借助域管凭据通过 SMB 管理共享横向分发组件并配合 `schtasks.exe` / `sc.exe` 远端拉起；最后使用 `makecab` 打包敏感文件经由后门通道回传，或直接利用远程桌面（RDP）挂载的 `\\tsclient\C\` 通道外传敏感表格与库文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **数字签名附加数据篡改**：`LODEINFOLDR Type 2` 滥用 `MS13-098 / CVE-2013-3900` 机制，将经过 RC4 或 XOR 加密的二阶段载荷直接隐藏在宿主可执行文件的合法数字签名数据块内，使宿主文件在保留签名外貌的同时于加载期在内存中解密载荷。
* **控制流平坦化与反分析对抗**：`NOOPLDR Type 2` 广泛采用控制流混淆（Control Flow Obfuscation）、垃圾指令填充以及运行时 XOR 字符串解码；`NOOPDOOR` 为全位置无关代码（PIC），在运行期对特定函数实施动态加解密以规避内存扫描，并在初始化阶段枚举排查 20 余款调试与抓包工具（涵盖 `x32dbg`、`x64dbg`、`windbg`、`ida`、`ProcessHacker`、`Procmon`、`Wireshark`、`Fiddler` 等），命中即自毁退出。
* **多源算法与动态 Syscall**：`NOOPLDR` 均采用 `MachineId`（GUID）与主机名派生的 SHA-384 / SHA-1 密钥材料配合 AES-256-CBC 加密持久化注册表载荷，脱离原宿主机环境无法直接解密；`NOOPLDR Type 2` 运行时动态解析 Windows 版本对应的 Syscall ID 绕过用户态 API 钩子；`NOOPDOOR` 主动模式支持 RSA-2048 密钥协商与 8 种对称加密套件切换，并结合日期驱动的自定义 DGA 占位符模板（如 `$j` 或 `$earth`）实现每日自动轮换域名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Spot the Difference: Earth Kasha's New LODEINFO Campaign | Trend Micro](https://www.trendmicro.com/en/research/24/k/lodeinfo-campaign-of-earth-kasha.html)
