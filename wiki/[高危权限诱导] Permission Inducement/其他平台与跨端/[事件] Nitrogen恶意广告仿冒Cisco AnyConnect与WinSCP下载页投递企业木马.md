# [事件] Nitrogen恶意广告仿冒Cisco AnyConnect与WinSCP下载页投递企业木马

* **攻击类型**：搜索引擎恶意竞价广告（Malvertising）与企业初始访问木马投递（涵盖初始访问、防御绕过与持久化/命令控制三类高阶战术：Google/Bing 赞助广告仿冒 IT 工具下载页 + ISO 挂载与双层 DLL 侧加载/导出转发掩护 + Meterpreter 与 Cobalt Strike 企业内网渗透）
* **活跃时间与地区**：2023 年 6 月中旬由 Sophos X-Ops 首次发现，2023 年 7 月 26 日发布分析报告 · 北美地区多家科技与非营利行业机构（部分搜索重定向存在地域限制；Trend Micro 同期观察到类似恶意广告链曾导向 `BlackCat / ALPHV` 勒索软件入侵；Sophos MDR 案例中均于攻击者展开进一步人工破坏前完成处置）
* **涉事软件与样本**：
  * **恶意家族与多阶段载荷**：`Nitrogen`（开发别名 `Nitronet`，核心类含 `NitrogenStager`、`MsfPythonStager`、`NitronetNativeStager`、`NitroInstaller`），协同合法 `BeaconPack` Python 包（基于 `COFFLoader`）、定制 `Meterpreter` 与 `Cobalt Strike Beacons`
  * **仿冒工具与恶意 ISO 名称**：`AnyDesk`（`AnyDesk.iso`、`AnyDesk_v7.1.11.iso`、`AnyDesk_v7.1.iso`）、`Cisco AnyConnect VPN`（`cisco-anyconnect-4.iso`）、`WinSCP`（`winscp.iso`、`WinSCP_setup.iso`、`WinSCP-5.21.8-Setup.iso`、`WinSCP-6.1-Setup.iso`）、`TreeSize Free`（`TreeSizeFreeSetup.iso`）
  * **恶意广告引导站与仿冒域名**：`softwareinteractivo[.]com`、`winsccp[.]com`、`protemaq[.]com`（WinSCP 链路）；被入侵 WordPress 站点 `mypondsoftware[.]com/cisco`（Cisco AnyConnect 链路）；`tresize[.]com`（TreeSize Free 链路）
  * **C2 与阶段分发节点**：Meterpreter C2 `104.234.119[.]16`（8880/4425 端口）；二阶段脚本分发节点 `172.86.123[.]127`；Cobalt Strike Beacon C2 服务器群（包括 `45.81.39[.]177`、`45.81.39[.]175`、`167.88.164[.]141`、`45.66.230[.]215`、`45.66.230[.]216`、`23.227.196[.]140`、`85.217.144[.]164`）（完整文件哈希归档于 SophosLabs GitHub IoC 清单，报告正文未直接刊载哈希值）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google / Bing 搜索竞价投毒与 Referrer 校验反制

* **行为序列与强迫交互**：
  1. 攻击者购买 Google 与 Bing 按点击付费（PPC）搜索广告位，定向针对搜索 `WinSCP`、`Cisco AnyConnect VPN`、`AnyDesk` 与 `TreeSize Free` 的企业 IT 运维人员。
  2. **多目标案例还原**：在 `WinSCP` 案例中，点击 Google 赞助广告后先进入冒充管理员博客的 `softwareinteractivo[.]com`（原样透传 `gclid` 参数），点击其引导广告后再跳转至高仿正版页面的 `winsccp[.]com`；在 `Cisco AnyConnect` 案例中，被入侵的 WordPress 站 `mypondsoftware[.]com/cisco` 盗用 Cisco 品牌视觉且除该客户端下载外所有链接均指向正版 `cisco.com`；在 `TreeSize Free` 案例中，受害者在 Bing 先点击正版官网广告后折返点击第二条赞助广告，被导流至 `tresize[.]com`。
  3. **反排查机制**：若分析人员直接输入 `winsccp[.]com` 或 `tresize[.]com` 访问而未携带搜索广告 Referrer 头，站点会立即将其重定向至 YouTube 恶搞音乐视频以规避检测。
* **真实诱骗原话 / 界面文案**：

> **【搜索广告与仿冒引导页原文】**
> * `"Secure File Transfer – For Windows"`（Windows 安全文件传输 —— 冒充 WinSCP 的 Google 搜索赞助广告文案）
> * 引导路径标题词：`"streamlining-team-collaboration-the-power-of-for-seamless-file-sharing"`（冒充系统管理员技术指南的引导页路径）
>
> **【原文转述话术】**
> * 仿冒站点盗用正版品牌徽标与页面排版，并在页面中混入大量合法官网链接，诱导搜寻运维或 VPN 工具的企业人员点击下载。

![阶段 1 实景（报告原图）：Sophos X-Ops 绘制的 Nitrogen 恶意广告引流与企业内网渗透全链概览图](../../assets/report_screenshots/p1_perm/www-sophos-com-2a0ad5e299_179aeecc.png)

#### 阶段 2：下载并挂载恶意 ISO 磁盘映像

* **行为序列与强迫交互**：
  1. 受害者在仿冒页点击下载后，浏览器从攻击者控制的 WordPress 站点（如 `protemaq[.]com`）或恶意域名拉取伪装成对应软件安装器的 `.iso` 磁盘映像。
  2. Windows 资源管理器将 `.iso` 文件挂载为虚拟光驱以弱化传统网络下载安全标记拦截；光驱中仅暴露伪装为 `install.exe` 或 `setup.exe` 的系统合法工具 `msiexec.exe` 及同目录恶意 `msi.dll`。
* **真实诱骗原话 / 界面文案**：

> **【伪装磁盘映像与诱导执行文件名】**
> * 磁盘映像名：`WinSCP-6.1-Setup.iso`、`cisco-anyconnect-4.iso`、`TreeSizeFreeSetup.iso`、`AnyDesk_v7.1.11.iso` 等
> * 映像内诱导执行文件：`install.exe` / `setup.exe`

#### 阶段 3：前台正版安装掩护后台 DLL 侧加载与持久化驻留

* **行为序列与强迫交互**：
  1. 双击运行重命名的 `msiexec.exe` 后，同目录的 `msi.dll`（`NitrogenInstaller`）被优先侧加载，并利用导出转发技术将非恶意函数调用转发至系统正版 `msi.dll`，避免崩溃或报错提示。
  2. `NitrogenInstaller` 随后在屏幕前台拉起**正版软件安装向导**（如干净的 WinSCP Inno 安装程序），让受害员工顺利完成正常软件安装以消除疑虑。
  3. 后台同步利用硬编码 AES-CBC 密钥解密投递双套 Python 环境：一套为合法 `BeaconPack`（基于 `COFFLoader` 用于支撑后续脚本加载），另一套为嵌入篡改版 DLL 的恶意 `NitrogenStager`（通过预加载与导出转发劫持启动入口）。
  4. 恶意安装器随后借助 `CMSTPLUA` COM 组件绕过 UAC 提权，并结合注册表自启键值与伪装名为 `"OneDrive Security"` 的定时计划任务实现持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 木马在后台解密释放双 Python 环境并建立持久化驻留的同时，在前台正常展示 WinSCP 等目标工具的官方安装界面，使受害用户确信软件已正常部署；持久化计划任务则伪装命名为 `"OneDrive Security"`。

![阶段 3 实景（报告原图）：Nitrogen 经由 msi.dll 侧加载、导出转发与双 Python 环境预加载推进至 Cobalt Strike 的详细链条图](../../assets/report_screenshots/p1_perm/www-sophos-com-2a0ad5e299_a2245927.png)

#### 阶段 4：Meterpreter 回连、人工操作与 Cobalt Strike 内网渗透

* **行为序列与强迫交互**：
  1. 持久化触发 `pythonw.exe` 后，`NitrogenStager` 经篡改的入口函数激活并支持多种传输协议回连 C2，解压运行定制化 Python `Meterpreter` 反向 Shell。
  2. 攻击者随即切入人工交互操作，从二阶段服务器拉取压缩载荷及第三套 Python 环境与加载脚本，在内存中部署 `Cobalt Strike Beacon`（其通信 URI 伪装为前端 jQuery 库或远程事件接口）。
  3. 取得企业内网立足点后，攻击者执行域管理员组枚举与 SYSVOL 组策略 XML 遗留凭据排查，以铺垫后续横向移动或勒索投递；Sophos 在观测事件中均于进一步破坏前完成拦截清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层 DLL 导出转发与双 Python 架构**：`msi.dll` 仅保留恶意入口 `MsiLoadStringW`，其余导出全部转发至系统正版 `msi.dll`；`NitrogenStager` 则以同名替换 `python310.dll`（或新版 `python311.dll`），并将原版改名为 `python311.dll` / `python311x.dll` 承接其余导出函数。因篡改 `Py_Main` 后该恶意包丧失常规脚本解析能力，故攻击者必须同时释放合法 `BeaconPack` 环境用于支撑二阶段负载执行。
* **工程调试与网络伪装特征**：部分样本遗留 `Nitrogen.pdb` 路径及 `NitrogenStager`、`MsfPythonStager`、`NitronetNativeStager`、`NitroInstaller` 类名，印证其结合 Metasploit 工具生成多协议 Stager；外连流量分别伪装 iPad Safari User-Agent 与常见前端资源路径。
* **高阶行为归类**：恶意竞价广告与仿冒下载页分发（Initial Access）、ISO 挂载与双层 DLL 侧加载/导出转发（Defense Evasion）、UAC 绕过与计划任务驻留及多阶段 C2 渗透（Persistence & Command and Control）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sophos: Into the Tank with Nitrogen Malvertising Campaign](https://www.sophos.com/en-us/blog/into-the-tank-with-nitrogen)
