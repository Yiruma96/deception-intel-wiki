# [事件] 假冒企业IT服务台借Teams外部通话与Quick Assist诱导执行脚本投毒

* **攻击类型**：跨通信渠道语音社工（Vishing）与远程协助命令诱导（假冒内部 IT 服务台发起外部 Microsoft Teams 通话，诱导开启 Windows Quick Assist 并手动执行单行 PowerShell，借 Notepad++ 更新器侧加载植入 Matanbuchus 3.0 加载器）
* **活跃时间与地区**：2025 年 7 月在 Morphisec 客户企业环境中拦截（早于 2025 年 7 月 7 日 Matanbuchus 3.0 HTTP 变体在俄语黑产论坛以 10,000 美元公开发售，DNS 变体售价 15,000 美元；关联域名与早期 MSI 投递链条自 2024 年 9 月起持续活跃约 9 个月，多起关联入侵曾进一步发展为勒索软件攻击） · 高定向企业 Windows 终端（Morphisec 客户环境）
* **涉事软件与样本**：
  * **诱骗与远程通道**：Microsoft Teams（外部租户来电）、Windows 内置远程协助工具 Quick Assist
  * **白利用与伪装组件**：`GUP.zip` / `UP.zip`、合法 Notepad++ 更新器 `GUP.exe`（压缩包内重命名为 `GenericUpdater.exe`）、篡改配置 `gup.xml`（更新地址抢注为 `notepad-plus-plu[.]org`）、恶意侧加载动态库 `libcurl.dll`
  * **恶意家族**：**Matanbuchus 3.0**（自 2021 年起运营的 MaaS 加载器）
  * **关联基础设施**：`94.159.113[.]33` – `fixuplink[.]com`（[RU]，托管 `GUP.zip`）、`bretux[.]com`、`nicewk[.]com`（载荷下载兼 Salsa20 解密后的 C2 域）、`emorista[.]org`（`UP.zip`）、`notepad-plus-plu[.]org`
  * **驻留与伪装特征**：计划任务名 `EventLogBackupTask`、注册表键 `HKCU\SOFTWARE\<NewSerialID>`、互斥体 `sync<NewID>`、C2 通信 User-Agent 伪装为 `Skype/8.69.0.77`（443 端口 HTTPS）
  * **披露 `libcurl.dll` SHA-256**：
    * `da9585d578f367cd6cd4b0e6821e67ff02eab731ae78593ab69674f649514872`
    * `2ee3a202233625cdcdec9f687d74271ac0f9cb5877c96cf08cf1ae88087bec2e`
    * `19fb41244558f3a7d469b79b9d91cd7d321b6c82d1660738256ecf39fe3c8421`
    * `211cea7a5fe12205fee4e72837279409ace663567c5b8c36828a3818aabef456`
    * `0f41536cd9982a5c1d6993fac8cd5eb4e7f8304627f2019a17e1aa283ac3f47c`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Teams 外部租户来电冒充内部 IT 服务台

* **行为序列与强迫交互**：
  1. 攻击者经前期信息收集锁定目标企业员工，利用外部 Microsoft Teams 账号发起跨租户语音通话，将自身伪装为企业内部 IT 服务台（IT Helpdesk）支持人员。
  2. 在实时通话互动中，攻击者利用员工对内部运维支持的信任感与问题紧迫感，说服目标配合开展在线排查。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者通过外部 Microsoft Teams 通话冒充企业 IT 服务台人员，以协助处理系统问题为由联系员工并引导其接受远程技术支持。

#### 阶段 2：诱导启动 Windows Quick Assist 建立实时控制与指导

* **行为序列与强迫交互**：
  1. 在假冒 IT 人员的引导下，员工打开系统内置的 Windows Quick Assist（快速助手）建立远程协助会话，使攻击者获得实时屏幕可视化与指令协同条件（报告亦提及 2024 年 9 月以来的早期关联战役曾通过直接下载 MSI 安装包实现相似后段加载）。
  2. 攻击者随后在通话与远程协助过程中直接指示受害员工动手执行排查脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 通话与远程协助期间，假冒 IT 支持人员明确指示受害员工激活 Windows Quick Assist，并要求员工在本地执行指定脚本命令以完成处理。

#### 阶段 3：单行 PowerShell 拉取 Notepad++ 更新器并侧加载 Matanbuchus 3.0

* **行为序列与强迫交互**：
  1. 员工按对方指引在本地终端运行单行 PowerShell 命令。
  2. 该命令在本地临时目录生成随机子文件夹，从远端下载压缩包 `GUP.zip` 并解压出 3 个文件：合法但被更名的 Notepad++ 更新器 `GenericUpdater.exe`（原 `GUP.exe`）、篡改了更新域名的配置文件 `gup.xml`（将官方 `notepad-plus-plus.org` 拼写抢注为缺失字母 `s` 的 `notepad-plus-plu[.]org`），以及恶意动态链接库 `libcurl.dll`。
  3. 命令随即启动 `GenericUpdater.exe`，利用合法签名的更新程序自动侧加载同目录下的恶意 `libcurl.dll` 并从其新增导出函数 `DllInstall` 进入加载器主流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：EDR 栈探测、COM 持久化驻留与 C2 定制二阶段载荷

* **行为序列与强迫交互**：
  1. `libcurl.dll` 初始化后先校验 `IsWow64Process` 与系统首选语言（命中特定语言则主动退出），随后以卷序列号派生唯一标识 `<NewSerialID>` 创建互斥体 `sync<NewID>` 与注册表标记 `HKCU\SOFTWARE\<NewSerialID>`，并采集用户名、主机名、AD 域名、从 `ntdll` 版本资源读取系统版本、令牌提权状态（`GetTokenInformation`）及正在运行的 9 类主流终端安全产品进程（Windows Defender、CrowdStrike Falcon、SentinelOne、Sophos EDR、Trellix、Cortex XDR、BitDefender、ESET、Symantec）。
  2. 采集数据经 Salsa20 加密后伪装成 `Skype/8.69.0.77` 客户端经 443 端口回传 C2（`nicewk[.]com`），由控制端依据受害主机安全栈定制下一阶段指令。
  3. 首次运行阶段，加载器将自身 DLL 复制到 `%APPDATA%\<NewSerialID>\` 下的随机文件名，并在内存申请可执行区运行解密后的 Shellcode，通过 `ITaskService` COM 接口注册名为 `EventLogBackupTask` 的计划任务（每 5 分钟触发 `regsvr32` 静默参数调用 `DllInstall` 而不写入 COM 注册表），后续支持接收 C2 指令执行进程镂空注入 `msiexec`、MSI 安装、CMD/PowerShell 反向 Shell 及 WQL 资产/补丁枚举，常作为勒索软件前置入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽导出表与无注册表持久化**：恶意 `libcurl.dll` 在保留正常导出符号的基础上仅新增 `DllInstall` 导出入口，配合计划任务以静默且免注册表写入的参数组合调用 `regsvr32`，绕过针对常见 `DllRegisterServer` 及常规任务创建命令行的监控规则。
* **动态 API 解析与间接系统调用（Indirect Syscall）**：由早期 `fnv1a` 升级为带动态种子的 `MurmurHash3` 遍历导出表解析 DLL/API；并在高危载荷执行分支中通过检查函数首字节 `MOV` 指令（`0xb8`）定位系统调用号指针，借助 Shellcode 跳板触发间接 `syscall` 规避用户态 Hook。
* **Salsa20 全链路加密与内存清零**：采用 256 位密钥的 Salsa20 替代旧版 RC4，对 C2 域名、伪装 User-Agent 及回传主机画像加密；在通过 `CoCreateGuid` 生成持久化标识符等敏感操作后立即对输出缓冲区清零。
* **环境与安全栈感知能力**：利用 `IsWow64Process` 排除 32 位沙箱，借 `ntdll` 资源节提取系统版本，并通过进程快照及 WQL 查询精确识别企业部署的 EDR 产品列表（涵盖 Defender、Falcon、SentinelOne、Cortex XDR 等）与权限级别，决定采用静默内存注入（进程镂空）或直接安装 MSI 的二阶段策略。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Morphisec: From a Teams Call to Matanbuchus 3.0 MaaS](https://www.morphisec.com/blog/ransomware-threat-matanbuchus-3-0-maas-levels-up)
