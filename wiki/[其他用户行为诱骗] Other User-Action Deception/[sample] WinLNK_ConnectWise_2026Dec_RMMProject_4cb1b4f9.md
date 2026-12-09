# [sample] WinLNK_ConnectWise_2026Dec_RMMProject_4cb1b4f9（2026-12-05 项目概览诱饵 gaskiprojectoverview.lnk：滥用 GitHub Raw 与合法远控生态投递实样）

* **攻击类型**：其他用户行为诱骗（项目文档快捷方式伪装与托管脚本加载 · Initial Access / Execution） · 借项目概览文件命名与系统图标诱骗点击，通过 Base64 编码指令从 GitHub 原始内容域拉取二阶段远控部署脚本
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档） · 面向企业项目协作与桌面终端用户；具体受害地域、感染规模与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与 ShellLink 结构**：原始交付文件名 `gaskiprojectoverview.lnk`（Windows 快捷方式，体积 `2,428` 字节；`ShowCommand=7` 即最小化非激活窗口、`IconIndex=0`、`IconLocation=%SystemRoot%\System32\SHELL32.dll`、`TargetFileSize=495,616`）
  * **恶意家族与归类**：`ConnectWise-RMMAbuse`（MalwareBazaar 情报归因指向远端部署合法签名的 ConnectWise ScreenConnect 远控客户端；本地 `.lnk` 本身仅含 PowerShell 远程脚本拉取指令，不含 ScreenConnect 安装包明文）
  * **远端托管脚本端点（已去活）**：`hxxps://raw.githubusercontent[.]com/fcidney-bit/3uggyi7gyutfugky/refs/heads/main/sucessoujdusnsh3`
  * **构建机环境痕迹**：ShellLink 记录本地构建工作目录 `G:\xampp\apache` 及机器标识 `liveislimited`
  * **SHA-256**：`4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ConnectWise-RMMAbuse_4cb1b4f922d3_4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ConnectWise-RMMAbuse_4cb1b4f922d39ee2.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：项目概览快捷方式与系统图标伪装投递

* **行为序列与强迫交互**：
  1. 攻击者将快捷方式命名为贴近企业日常项目沟通的 `gaskiprojectoverview.lnk`，图标指向系统通用资源库 `SHELL32.dll`，诱导目标用户将其误判为项目概览文件而双击打开。
  2. `ShowCommand=7` 属性使后续启动的终端窗口保持最小化非激活状态，减少视觉干扰。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件或聊天框内的诱导话术（本地 `.lnk` 文件无自定义对话框或登录界面文本）。

#### 阶段 2：编码 PowerShell 指令解码拉取 GitHub 远端脚本

* **行为序列与强迫交互**：
  1. 快捷方式通过相对路径拉起系统 `powershell.exe`，以无配置文件与 Base64 编码命令行参数模式规避明文命令扫描。
  2. 解码后的指令直接向 GitHub 原始内容托管域 `raw.githubusercontent[.]com` 下特定仓库路径发起 HTTPS 请求，并在内存中即时执行拉取到的二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：合法商业 RMM 客户端静默纳管边界

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 关联情报，远端二阶段脚本用于在受感染终端静默安装并连接合法数字签名的 ConnectWise ScreenConnect 远控客户端，借合规软件签名绕过常规静态拦截以获取交互式桌面控制权。
  2. 静态分析边界说明：当前 `2,428` 字节 `.lnk` 实体仅直接证实“快捷方式编码指令拉取 GitHub Raw 远端脚本”行为，ConnectWise RMM 安装参数位于远端托管脚本中，未随本单文件落盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 结构与 Base64 远端拉取端点锚点**：
  * 样本为 `2,428` 字节标准 `.lnk` 文件，经 UTF-16LE Base64 解码即可直接提取外部代码托管拉取目标与构建者机器残留字符串：
```text
ShellLink 头部指标: Magic=4c00000001140200 | ShowCommand=7 | IconLocation=%SystemRoot%\System32\SHELL32.dll
构建环境痕迹: WorkingDir=G:\xampp\apache | MachineID=liveislimited
解码拉取端点 (已去活): hxxps://raw.githubusercontent[.]com/fcidney-bit/3uggyi7gyutfugky/refs/heads/main/sucessoujdusnsh3
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：借助可信开源代码托管域名（`raw.githubusercontent[.]com`）与编码命令行隐蔽拉取控制脚本，配合合法签名远控工具（LOTL / RMM 滥用）绕过针对未签名木马的常规终端防护。
  * **防御缓解措施**：针对从用户下载或解压路径启动的 `.lnk -> powershell.exe` 编码指令与直连外部脚本托管域的行为实施阻断；对非 IT 运维审批场景下由脚本静默安装的商业 RMM 客户端建立安装基线告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325`）：[https://bazaar.abuse.ch/sample/4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325/](https://bazaar.abuse.ch/sample/4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ConnectWise-RMMAbuse_4cb1b4f922d3_4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ConnectWise-RMMAbuse_4cb1b4f922d39ee2.lnk`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb1b4f922d39ee2\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.lnk`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip`（解压密码 `infected`）
