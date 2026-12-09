# [APT] Volt Typhoon 边缘设备代理与系统自带工具离地潜伏行动

* **攻击类型**：网络边界设备入侵与“离地攻击”（Living-off-the-Land / LOLBins）结合合法凭据长期潜伏（无前端社工诱骗，聚焦边缘设备代理隐匿、系统原生工具窃密与持久化）
* **活跃时间与地区**：自 2021 年年中起持续活跃（2023 年 5 月 24 日 Microsoft 与 CISA/NSA/FBI 等联合发布 AA23-144A 披露） · 美国（含关岛）关键基础设施 · 波及行业：通信、制造、公用事业、交通、建筑、海事、政府、信息技术及教育部门
* **涉事软件与样本**：
  * 滥用边缘与网络设备：暴露公网管理接口的 Fortinet FortiGuard/FortiGate、ManageEngine ADSelfService Plus（CVE-2021-40539）、FatPipe WARP/IPVPN/MPVPN（CVE-2021-27860），以及用作流量跳板的 SOHO 路由器与防火墙（ASUS、Cisco RV、D-Link、Draytek Vigor、NETGEAR Prosafe、Zyxel USG 等）
  * 滥用系统自带工具与开源工具：`wmic`、`ntdsutil`、`vssadmin`、`netsh`、`PowerShell`、`ldifde`、`makecab`、`wevtutil`、`certutil`、`dnscmd` 等系统管理工具，以及 Webshell（衍生自 *Awen* 等 JSP Webshell）、Impacket（`wmiexec` / `secretsdump`）、Earthworm、定制 Fast Reverse Proxy（FRP）客户端与 Mimikatz
  * 常见伪装文件名与部分定制 FRP SHA-256 哈希：常伪装为 `cisco_up.exe`、`vm3dservice.exe`、`WmiPrvSE.exe`、`WmiPreSV.exe`、`watchdogd.exe`、`SMSvcService.exe`、`cl64.exe`、`Win.exe` 等；定制 FRP 样本哈希包括 `baeffeb5fdef2f42a752c65c2d2a52e84fb57efc906d981f89dd518c314e231c`、`472ccfb865c81704562ea95870f60c08ef00bcd2ca1d7f09352398c05be5d05d`、`f4dd44bc19c19056794d29151a5b1bb76afd502388622e24c863a8494af147dd` 等（详见来源报告 IOC 列表）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：边缘设备入侵与 SOHO 代理基础设施构建（初始访问与跳板）

* **行为序列与强迫交互**：
  1. 攻击者利用面向公网的网络边缘设备与管理软件漏洞（如 Fortinet 设备、ManageEngine ADSelfService Plus、FatPipe 产品等）获取初始访问权限，并部署 Webshell 维持边缘节点访问。
  2. 为隐匿真实来源 IP 并融入目标所在地区的正常 ISP 流量，Volt Typhoon 控制暴露了 HTTP/SSH 管理界面的小型办公/家庭办公（SOHO）路由器及边缘设备作为中间代理转发全部交互流量，部分情况下配合定制 FRP 或 Earthworm 建立加密代理隧道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社工诱骗话术（本行动主要依托公网边界设备漏洞利用与合法凭据/离地工具潜伏，无前端社工话术）。

![阶段 1 实景（报告原图）：Volt Typhoon 攻击链路全景架构图](../assets/report_screenshots/p5_apt/www-microsoft-com-7bd9e3bd80_ee45cbd4.png)

#### 阶段 2：离地命令行侦察与活跃账号排查（环境发现）

* **行为序列与强迫交互**：
  1. 入侵内网后，操作员极少投放传统恶意软件，而是通过交互式命令行调用 Windows 原生工具（WMIC、PowerShell、网络与目录查询工具）枚举本地磁盘、系统配置、开放端口、域控拓扑及安全日志中的成功登录记录，并在部分场景下检测是否处于虚拟化环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统工具提取域控凭据与浏览器信息（凭据访问与收集）

* **行为序列与强迫交互**：
  1. 攻击者利用从边界设备提取的高权限 Active Directory 账号进行身份认证，并借助系统内置的卷影副本机制（`vssadmin`）或域控安装介质创建工具（`ntdsutil`）导出 `ntds.dit` 数据库与 `SYSTEM`/`SECURITY` 注册表配置单元，以及转储 LSASS 进程内存或读取本地浏览器、SSH/VNC/PuTTY 会话配置以获取离线破解所需的域内账号哈希。
  2. 收集的敏感数据经压缩工具加密归档暂存（如临时目录或公共目录），准备外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：合法账号潜伏、内网端口代理与日志清理（持久化与规避）

* **行为序列与强迫交互**：
  1. 获取有效域凭据后，Volt Typhoon 主要像正常管理员一样通过合法账号直接登录目标系统，或在受控主机上利用系统内置网络配置工具建立端口代理转发或调用 Impacket 执行远程操作。
  2. 操作完成后删除临时端口转发规则与暂存文件，并选择性清除 Windows 安全与系统日志痕迹以延长潜伏周期。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无文件与系统工具滥用架构**：在凭据获取、网络发现与内网转发阶段全面依赖操作系统自带二进制程序（LOLBins），并借助合法系统管理员账号与常规登录通道行动，显著降低传统基于恶意文件落盘特征的终端防病毒告警概率。
* **隐蔽代理与工具特征**：定制 FRP 客户端及派生 JSP Webshell（含 AES 加密通信逻辑）用于少数难以直接登录的场景；部分侦察活动曾观测到包含特定多余制表符与空格的异常 Firefox `User-Agent` 指纹，定制 FRP 样本包含特定编译路径与标识字符串。
* **高层次检测与缓解要点**：在策略层面需聚焦初始访问、凭据访问与防御规避三大核心方向——收紧边缘与 SOHO 设备公网管理面暴露、强制实施防钓鱼多因素认证与 LSASS 保护（PPL/Credential Guard）、开启命令行进程审计并集中转发日志以防本地清除。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CISA Advisory AA23-144A: Volt Typhoon](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-144a)
  * [Microsoft: Volt Typhoon Living-off-the-Land Techniques](https://www.microsoft.com/en-us/security/blog/2023/05/24/volt-typhoon-targets-us-critical-infrastructure-with-living-off-the-land-techniques)
