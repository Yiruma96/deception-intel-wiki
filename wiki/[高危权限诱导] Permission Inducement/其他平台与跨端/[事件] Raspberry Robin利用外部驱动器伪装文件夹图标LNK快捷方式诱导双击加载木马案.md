# [事件] Raspberry Robin 利用外部驱动器伪装文件夹图标 LNK 快捷方式诱导双击加载木马案

* **攻击类型**：高危权限与执行诱导 / 外部介质 LNK 图标伪装与多阶段木马分发
* **活跃时间与地区**：2021 年 9 月起持续活跃，2022 年 5–10 月演进为大型勒索前置分发平台 · 全球 · 微软 Defender 遥测显示近 30 天内波及近 1,000 家组织的近 3,000 台 Windows 设备
* **涉事软件与样本**：恶意家族 Raspberry Robin（亦称 Roshtyak）、前置封装载荷 Fauppod（多层嵌套归档内含约 700 MB 恶意 CPL 文件）、.NET 外部介质扩散模块，及后续投递的 FakeUpdates（SocGholish）、IcedID、Bumblebee、TrueBot、Cobalt Strike 与 LockBit / Clop 勒索软件；关联威胁活动集群包括 Storm-0856（原 DEV-0856）、Storm-0651（原 DEV-0651）、Mustard Tempest（原 DEV-0206）、Manatee Tempest（原 DEV-0243）及 Lace Tempest（原 DEV-0950）；代表性诱饵为伪装文件夹图标的 `recovery.lnk` 或常见 U 盘品牌名快捷方式；代表性分发与 C2 基础设施涉及滥用的 GitHub、Azure、Discord、SpiderOak 云存储、受损 QNAP NAS 及 Tor 节点（代表性样本 SHA-256：`a9d5ec72fad42a197cbadcb1edc6811e3a8dd8c674df473fd8fa952ba0a23c15`、`d1224c08da923517d65c164932ef8d931633e5376f74bf0655b72d559cc32fd2`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部介质植入与界面视觉伪装

* **行为序列与强迫交互**：
  1. 已感染主机上的高度混淆 .NET 扩散模块向接入的外部 USB 存储驱动器写入伪装快捷方式（LNK）与恶意载荷；早期感染中部分驱动器同时配置 `autorun.inf` 以利用遗留组策略实现插入自启，后期样本则转向纯粹依赖用户社工点击。
  2. 驱动器根目录中展示伪装为文件夹图标的 LNK 快捷方式，文件名由早期的通用词（如 `recovery.lnk`）逐步改为常见 U 盘品牌名称，借此贴合用户浏览移动存储的直觉预期。
  3. 除物理 U 盘传播外，关联集群 DEV-0651 还通过恶意广告引流，滥用 GitHub、Azure、Discord、SpiderOak 等合法云服务托管嵌套 ZIP 归档（内含约 700 MB 的 Fauppod 控制面板 CPL 文件），绕过 Windows 互联网来源标记（MOTW）拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文字话术，主要通过伪装文件夹图标及 `recovery.lnk` 或 U 盘品牌名文件实施视觉诱骗。

#### 阶段 2：诱导双击触发系统组件代理拉取载荷

* **行为序列与强迫交互**：
  1. 受害者插入 U 盘并打开 Windows 资源管理器，将伪装为文件夹图标的 LNK 文件误认为正常目录并双击浏览。
  2. 快捷方式在后台静默拉起系统命令解释器与 Windows Installer 服务（`cmd.exe` / `msiexec.exe`），携带受感染主机的用户名与设备名向受损 QNAP NAS 等外部节点发起请求，拉取并部署后续恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Microsoft 安全团队披露的早期 Raspberry Robin 经 USB 插入、LNK 触发命令行与系统安装器连接外部节点及 Tor C2 的核心攻击链示意图](../../assets/report_screenshots/p1_perm/www-microsoft-com-a7543a7f2e_277b859d.png)

#### 阶段 3：UAC 权限绕过与注册表持久化驻留

* **行为序列与强迫交互**：
  1. 载荷启动后利用多个 Windows 合法系统工具（LOLBins，包括 `rundll32.exe`、`odbcconf.exe`、`control.exe`、`regsvr32.exe`）代理执行恶意代码，并借助系统可选功能管理工具 `fodhelper.exe` 绕过用户账户控制（UAC）弹窗确认。
  2. 木马注入系统合法进程（如 `regsvr32.exe`、`rundll32.exe`、`dllhost.exe`）并与托管在 Tor 节点的 C2 服务器维持通信。
  3. 载荷以随机文件名与非常规扩展名（如 `.mh`、`.vdm`）落盘至 `AppData` 或 `ProgramData` 目录，通过写入当前用户 `RunOnce` 注册表项并在每次登录后重建与临时重命名注册表键来维持驻留并规避检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨介质横向传播与勒索软件前置收割

* **行为序列与强迫交互**：
  1. 驻留节点下发混淆 .NET 扩散 DLL，持续向新接入的外部驱动器生成伪装 LNK 文件，形成跨主机蠕虫传播闭环。
  2. 2022 年 7–10 月起，Raspberry Robin 演进为面向地下网络生态的商业化分发平台，向已控终端陆续投放 FakeUpdates（SocGholish）、IcedID、Bumblebee 与 TrueBot 等后续载荷。
  3. 下游勒索关联团伙（如 DEV-0243 / EvilCorp 与 DEV-0950 / FIN11 关联活动）借既有感染快速切入 Cobalt Strike 人工键盘交互入侵，最终推进至 LockBit 或 Clop 勒索软件部署。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **嵌套归档与体积膨胀规避检测**：DEV-0651 投递的 Fauppod 样本采用多层压缩包嵌套（ZIP 内嵌 ZIP）并包裹约 700 MB 畸大控制面板文件（CPL），借此削弱 Windows Mark of the Web（MOTW）安全传播标记并规避常规静态查杀的体积阈值。
* **系统工具链式代理与同源特征**：Raspberry Robin 与 Fauppod 均通过系统内置二进制（如 `msiexec.exe`、`odbcconf.exe`、`rundll32.exe` 间接调用 `shell32.dll` 及 `regsvr32.exe`）加载非常规后缀 PE 载荷；两类感染链在加载目标 DLL 路径末尾均稳定保留尾部句点字符，并复用相似的 `ProgramData` 随机目录结构与受损 QNAP 通信设施，证实其属于同一攻击生态。
* **混淆扩散模块与反分析环境规避**：负责向 USB 驱动器写入恶意 LNK 的 .NET DLL 采用高强度混淆，并以双词典组合动态生成落盘目录；Fauppod 样本在加载阶段调用系统模块检测接口核查自身是否以 `testapp.exe` 或 `self.exe` 等分析环境名称运行（与早期 Dridex 特征相似），命中时主动中止执行。
* **核心战术归类**：整体攻击链主要聚焦于**初始访问与用户执行（Initial Access / Execution）**、**权限提升与防御规避（Privilege Escalation / Defense Evasion）**以及**注册表持久化（Persistence）**层面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Raspberry Robin worm part of larger ecosystem facilitating pre-ransomware activity | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/10/27/raspberry-robin-worm-part-of-larger-ecosystem-facilitating-pre-ransomware-activity)
