# [事件] MITRE ATT&CK安装包事件触发执行规范（v1.2，2026-11更新）：伪造安装器与包脚本继承高权限执行及驻留链

* **攻击类型**：Privilege Escalation（权限提升）/ Persistence（持久化）｜父类：Event Triggered Execution（事件触发执行）—— 安装包前后置脚本高权限触发执行
* **活跃时间与地区**：2022-09-27 创建、2026-11-04 更新（v1.2） · 全球跨平台（Linux、Windows、macOS，MITRE ATT&CK Enterprise） · 原文未披露统一量化涉案金额或感染总数
* **涉事软件与样本**：覆盖 macOS 安装包（`postinstall` 脚本、`.dmg`、Launch Daemon）、Linux 软件包维护脚本（`preinst`/`postinst`/`prerm`/`postrm`）、Windows `.msi` 安装包与 npm 生命周期钩子（`package.json` 中的 `preinstall`/`postinstall`）；原文披露案例及家族包括 3CX 供应链攻击、AppleJeus（Lazarus 针对加密货币交易所的伪造安装器行动）、APT38（投毒 Axios 与 Mastra npm 包）、Shai-Hulud / Shai-Hulud 2.0 及 TeamPCP / TeamPCP Cloud Stealer；无关联本地下载样本与哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：篡改合法安装器或投毒软件供应链包

* **行为序列与强迫交互**：
  1. 攻击者通过修改合法应用的安装脚本、向软件供应链包（如 npm 包的 `package.json` 生命周期钩子）植入恶意指令，或直接投递伪造安装程序（如 Operation AppleJeus 针对加密货币交易所的假安装器及 3CX 供应链事件中向 `.dmg` 植入恶意动态库）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户常规安装并授予管理员权限

* **行为序列与强迫交互**：
  1. 当受害者安装上述看似正常的应用程序或软件依赖包时，按操作系统安装流程被要求授予管理员（或 Linux 下的 root）权限以完成部署，安装过程随即进入高权限上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：安装脚本自动触发并继承高权限运行

* **行为序列与强迫交互**：
  1. 在安装前或合法主程序安装完成后，安装服务自动触发内嵌脚本——例如 macOS 安装器执行 `postinstall` 脚本、Linux 执行包维护脚本、Windows `msiexec.exe` 执行 `.msi` 内置附加指令或包管理器执行 `preinstall`/`postinstall` 钩子。
  2. 上述脚本直接继承安装过程获得的管理员权限，释放或拉取恶意可执行载荷（如 AppleJeus 通过 `postinstall` 从应用 `/Resources` 目录提取隐藏 `plist` 并以高权限 Launch Daemon 方式运行）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统级持久驻留与检测要点

* **行为序列与强迫交互**：
  1. 恶意载荷依托高权限守护进程或系统组件形成持久驻留，同时合法软件往往仍可正常使用以降低受害者疑心。
  2. 由于该机制直接利用操作系统或包管理器的常规功能，难以仅靠单一事前规则完全阻断，防御重点在于关联监控安装器进程（如 macOS `/usr/sbin/installer`、Linux `dpkg`/`rpm`、Windows `msiexec.exe`）派生的异常子进程、未知二进制及越界写入行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Event Triggered Execution: Installer Packages - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1546/016)
