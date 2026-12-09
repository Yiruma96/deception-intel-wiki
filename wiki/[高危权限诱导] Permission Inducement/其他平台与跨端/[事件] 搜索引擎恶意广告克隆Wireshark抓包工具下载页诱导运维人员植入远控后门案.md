# [事件] 搜索引擎恶意广告克隆Wireshark抓包工具下载页诱导运维人员植入远控后门案

* **攻击类型**：搜索引擎恶意广告诱骗（Malvertising） · 伪装正版软件下载与执行诱导 · 初始访问代理与勒索软件前置入侵
* **活跃时间与地区**：2023 年 6 月（Sophos 首次发现 Nitrogen 活动）至 2023 年 10 月（Darktrace 捕获美国企业 Wireshark 仿冒入侵案例），相关报告发布于 2023 年 7 月与 2024 年 2 月 · 北美地区（美国企业、科技及非营利机构） · 关联勒索软件 ALPHV（BlackCat）截至 2023 年 9 月据 FBI 披露累计勒索额近 3 亿美元；Darktrace 案例从初始植入到加密虚拟化环境历时约 24 小时
* **涉事软件与样本**：仿冒运维工具 Wireshark（`wireshhark[.]com`，经跳转站 `allpcsoftware[.]com` 导流）、WinSCP（`winsccp[.]com`、`wìnscp[.]net`、`softwareinteractivo[.]com`）、AnyDesk、Cisco AnyConnect VPN（被入侵站 `mypondsoftware[.]com`）及 TreeSize Free（`tresize[.]com`）；恶意家族为 `Nitrogen`（`NitrogenInstaller`、`NitrogenStager`），后续部署 Meterpreter、Cobalt Strike / Sliver 远控信标并衔接 ALPHV（BlackCat）勒索软件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告引流与来源校验分流

* **行为序列与强迫交互**：
  1. **Wireshark 案例（Darktrace，2023 年 10 月）**：美国某企业 IT 运维人员在桌面端安装 Wireshark 时，触发 Google 赞助广告并经 `allpcsoftware[.]com` 重定向至拼写仿冒域 `wireshhark[.]com`；若直接访问该域名而非经搜索广告进入，站点会跳转至 YouTube 音乐视频（Rickroll）以规避核查。
  2. **WinSCP / Cisco AnyConnect / TreeSize 案例（Sophos，2023 年 6–7 月）**：攻击者投放 Google 与 Bing 竞价广告，将检索 IT 运维工具的用户经伪装指南博客（`softwareinteractivo[.]com`）或被入侵 WordPress 站点导向高仿下载页，同样校验引荐来源与地理条件以过滤研究者。
* **真实诱骗原话 / 界面文案**：

> **【搜索广告标题文案】**
> * `"Secure File Transfer – For Windows"`（中文直译：“安全文件传输——适用于 Windows”，用于 WinSCP 仿冒广告引流）
>
> **【原文转述话术】**
> * 仿冒站点模仿正版软件官网界面诱导运维人员下载工具；在 Cisco AnyConnect 仿冒页中，除目标安装器下载链接外其余链接均指向正版 `cisco.com`，借此降低受害者警觉。

#### 阶段 2：高仿下载页下发与挂载 ISO 映像

* **行为序列与强迫交互**：
  1. 受害者在仿冒下载页点击安装入口后，页面下发以常见工具命名的木马化 `.iso` 磁盘映像（如 `WinSCP-6.1-Setup.iso`、`TreeSizeFreeSetup.iso`、`AnyDesk.iso` 等）。
  2. 双击挂载 `.iso` 后，Windows 资源管理器将其映射为虚拟驱动器，内部呈现伪装成常规安装入口的可执行文件（如 `install.exe` 或 `setup.exe`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：正版安装掩护与后台提权驻留

* **行为序列与强迫交互**：
  1. 运维人员运行挂载盘中的伪装安装程序后，前台正常弹出并执行正版软件安装向导作为诱饵，使用户误以为工具已顺利部署。
  2. 与此同时，恶意安装组件在后台静默释放捆绑环境，尝试绕过系统权限提示并建立开机自启与定时驻留机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远控回连、内网横向扩散与勒索加密

* **行为序列与强迫交互**：
  1. 隐蔽驻留的加载器连接远端控制服务器拉取多阶段远控信标，向攻击者提供交互式控制能力。
  2. 在 Darktrace 披露的 Wireshark 案例中，攻击者借受控 IT 运维主机的特权身份，经 SMB 与 WMI 等日常运维通道向数据库服务器与域控制器横向扩散载荷，完成内网侦察与数据窃取后，在约 24 小时内加密目标 VMware vCenter 及虚拟机环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DLL 侧加载与导出转发掩护**：ISO 映像内将合法系统安装工具重命名并与恶意 `msi.dll`（`NitrogenInstaller`）并置以触发侧加载；该恶意库将非核心导出函数转发至系统原生库，在维持前台正常安装的同时隐藏恶意逻辑。
* **双 Python 运行环境与预加载机制**：安装器同时释放两套 Python 环境——一套经篡改入口函数并借助 DLL 预加载执行 `NitrogenStager` 负责建立初始远控回连，另一套为完整干净环境用于支撑后续远控信标运行。
* **权限绕过与持久化设计**：样本利用系统提权机制绕过常规权限确认，并结合自启动项与伪装为系统安全服务的计划任务维持驻留，随后按需拉取 Meterpreter 与 Cobalt Strike 载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Darktrace - Protecting Against ALPHV BlackCat Ransomware](https://www.darktrace.com/blog/no-bad-luck-for-darktrace-combatting-alphv-blackcat-ransomware)
  * [Sophos X-Ops - Into the tank with Nitrogen](https://news.sophos.com/en-us/2023/07/26/into-the-tank-with-nitrogen)
