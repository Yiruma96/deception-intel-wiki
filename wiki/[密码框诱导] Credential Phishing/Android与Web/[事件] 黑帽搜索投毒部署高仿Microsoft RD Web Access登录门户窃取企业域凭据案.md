# [事件] 黑帽搜索投毒部署高仿Microsoft RD Web Access登录门户窃取企业域凭据案

* **攻击类型**：密码框诱导（黑帽 SEO 投毒 + 搜索引擎/AI 助手来源隐蔽斗篷过滤 + 双轨攻击链：高仿网页端登录门户/弹窗覆盖层直接套取 RD Web Access 与 VPN 凭据、及 ICO/HTA 多态文件伪造本地 VPN 登录框窃密并投放 Bumblebee 加载器）
* **活跃时间与地区**：至少自 2025 年 5 月起持续活跃至 2026 年 8 月（WithSecure 于 2026 Q2 客户应急响应中发现新变体，2026 年 8 月 27 日披露） · 全球范围（无显式地理围栏；其中区域化 ccTLD 域名重点针对欧洲多国用户，如 `.fi` 芬兰语、`.fr` 法语站点） · 研判为服务于勒索软件即服务（RaaS）生态的初始访问代理（IAB），其投递的 Bumblebee 加载器历史活动曾关联 Akira 勒索软件入侵
* **涉事软件与样本**：
  * **网页端直接钓鱼仿冒目标**：Microsoft Remote Desktop Services Web Client（RDWeb / RD Web Access）、Getscreen.me（远程桌面软件），以及 NordLayer VPN、Fortinet FortiClient、BIG-IP Edge Client、SonicWall NetExtender、Ivanti Secure Access、WatchGuard VPN
  * **HTA 伪造本地登录框仿冒目标**：WatchGuard Mobile VPN / Firebox SSL、Fortinet FortiClient、Sophos Connect、Check Point VPN、Palo Alto GlobalProtect、SonicWall NetExtender、BIG-IP Edge Client、NetScaler/Citrix Gateway
  * **Bumblebee 加载器仿冒目标**：Azure CLI、PingPlotter、Nx Witness、Veeam Backup and Replication（2026 年 8 月发现修改版 ISO 镜像：篡改 `Setup.exe` 导入恶意 `veeamstat.dll`，再通过 `rundll32.exe` 调用 VMProtect 加壳的 `x64.dll` 即 Bumblebee 加载器，活动 ID 为 `"1000"`，历史活动 ID 为 `"grp0003"`、`"grp0004"`）
  * **仿冒与基础设施**：地理定向仿冒域名如 `netextender[.]fi`（针对芬兰搜索用户）；第三方斗篷服务 `cloaking[.]house`；恶意载荷托管服务如 Dropbox、GitHub 及攻击者控制跳转域名；恶意软件家族与检测名包括 Bumblebee loader、`Trojan:HTA/Hermes.A`、`Trojan.TR/W64.MalwareX`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑帽 SEO 投毒与区域化域名抢占搜索前列

* **行为序列与强迫交互**：
  1. 攻击者批量注册与主流企业 VPN、远程桌面及运维软件名称高度相似的仿冒域名，并注册对应国家顶级域名（ccTLD，主要集中在欧洲，如 `.fi`、`.fr`），使用当地语言编写站点元数据与页面标题，以推高在特定国家搜索引擎结果页（SERP）中的排名。
  2. 通过私人博客网络（PBN）向仿冒域名注入大量外部反向链接，并在其他站点侧边栏与页脚植入隐蔽外链，配合符合 SEO 规范的“非官方软件使用指南”白页（white page）提升搜索权重，使企业员工在搜索下载企业远程连接或 VPN 工具时，在搜索结果前列看到仿冒站点（例如芬兰用户搜索 `netextender download` 时，假域名 `netextender[.]fi` 紧邻官方 `sonicwall.com` 出现）。
* **真实诱骗原话 / 界面文案**：

> **【搜索结果页芬兰语仿冒摘要文案（报告截图实拍原文）】**
> * 页面标题：`"Download SonicWall NetExtender"`
> * 搜索摘要：`"SonicWall NetExtender tarjoaa turvallisen ja salatun etäyhteyden tietokoneellesi. Download NetExtender VPN client asiakasohjelma muodostaaksesi nopean, ..."`（SonicWall NetExtender 为您的计算机提供安全且加密的远程连接。下载 NetExtender VPN 客户端软件以快速建立连接……）

![阶段 1 实景（报告原图）：Google 搜索 netextender download 时恶意的 netextender[.]fi 仿冒域名排在官方结果下方](../../assets/report_screenshots/p2_cred/www-withsecure-com-614511f2c5_000a7055.png)

#### 阶段 2：基于来源头（Referer）与设备指纹的斗篷动态分流

* **行为序列与强迫交互**：
  1. 当搜索引擎爬虫或非搜索来源的直接访问者（含安全分析人员）打开仿冒域名时，服务器端的自定义斗篷脚本（或第三方斗篷服务 `cloaking[.]house`）会校验访客的浏览器、操作系统及 HTTP 请求中的 `Referer` 头。
  2. 若请求非来自受支持的搜索引擎或 AI 平台（WithSecure 注意到允许列表除传统搜索引擎外，还专门放行来自 `ChatGPT` 与 `Copilot` 的引荐流量），服务器仅返回良性的“非官方软件指南”白页（white page）以规避安全审查与人工排查。
  3. 当真实企业员工经由搜索引擎或 AI 助手跳转访问时，服务器动态切换并呈现完整抓取克隆自官方下载页的恶意“黑页/转化页（offer/black page）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿远程桌面/VPN 网页登录门户或 HTA 本地登录框诱输凭据

* **行为序列与强迫交互**：
  1. **分支 A —— 高仿远程桌面网页直接窃密（无文件落地）**：针对 Microsoft Remote Desktop Services Web Client（RDWeb / RD Web Access）与 Getscreen.me 等远程桌面门户，仿冒网站本身即伪装成企业远程登录门户，直接向访客呈现高仿的 RDWeb / Getscreen.me 账号密码登录框，诱导员工输入企业域用户名与口令。
  2. **分支 B —— 网页下载触发的表单覆盖层（Overlay）钓鱼**：在针对 NordLayer VPN、Fortinet FortiClient、BIG-IP Edge Client、SonicWall NetExtender、Ivanti Secure Access 与 WatchGuard VPN 的部分站点中，员工点击网页上的下载按钮后，页面直接弹出覆盖在网页上的仿冒登录表单，要求先输入 VPN 凭据再获取安装包。
  3. **分支 C —— ICO/HTA 多态伪装客户端（2026 年 2 月起主推）**：部分站点（如假 WatchGuard、Sophos Connect 站点）通过 Dropbox、GitHub 或多跳重定向下发 `.zip` 压缩包，内含伪装成对应 VPN 客户端的 `.hta` 文件；受害者双击执行后，`mshta.exe` 携带伪造软件图标运行，并携带自定义 HTTP 请求头向攻击者域动态拉取并渲染出以假乱真的本地 VPN 登录窗口，诱导用户输入 VPN 账密与服务器配置信息（若仿冒站点为 Azure CLI、PingPlotter、Nx Witness 或 Veeam Backup & Replication，则下发修改版 ISO/安装包释放 Bumblebee 加载器）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 针对 RDWeb 与 Getscreen.me 的高仿网站直接充当企业远程登录门户诱导输入账号密码；针对 VPN 下载者的覆盖层钓鱼页则在点击下载链接后弹出提示框，要求用户先输入其 VPN 凭据方可执行后续下载。

#### 阶段 4：假报错掩护凭据外传与勒索软件初始访问变现

* **行为序列与强迫交互**：
  1. 无论是在网页端高仿 RDWeb / Getscreen.me 登录门户，还是在本地 HTA 渲染的假 VPN 登录窗口中，一旦受害者提交企业域或 VPN 用户名密码，凭据与相关配置信息立即被秘密外传至攻击者控制的 C2 服务器。
  2. 为稳住受害者并掩盖凭据已失窃的事实，网页登录门户与 HTA 登录窗均在前端立即回显一条伪造的登录错误提示作为诱饵（decoy）；而在网页覆盖层 VPN 钓鱼分支中，攻击者在窃取凭据后还会同步触发下载正版软件安装程序作为掩护。
  3. 攻击者作为 RaaS 生态中的初始访问代理（IAB），利用盗取的 RDWeb/VPN 企业域有效凭据直接突破企业网络边界，或通过同步投递的 Bumblebee 加载器建立持久化立足点，最终导流至数据窃密勒索或 Akira 等勒索软件加密攻击。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在高仿远程桌面登录门户与 HTA 伪装客户端中，受害者提交凭据后，界面均立即弹出伪造的登录错误提示信息作为掩护（decoy），实则已将所填用户名与密码外传至攻击者域名。

---

### 真实样本静态逆向与代码对抗特征

* **ICO/HTA 多态文件格式与动态 UI 拉取（2026 Q2 样本）**：
  * **多态图标伪装**：攻击者将目标 VPN 客户端的 ICO 图标二进制数据直接前置拼接到 `.hta` 文件头部，并在 HTA 属性中将 `icon` 设为 `"#"`；由于同时符合 ICO 与 HTA 文件格式规范，`mshta.exe` 在渲染窗口时会自动读取内嵌图标，增强本地登录窗体的欺骗性。
  * **动态界面加载与特征头**：HTA 载荷并不在本地硬编码全套钓鱼界面，而是发起 HTTP GET 请求从攻击者控制域动态拉取并渲染高仿 VPN 登录 UI，请求中固定附带自定义 HTTP 头 `X-From-HTA: yes-hta-2025`。
  * **无用函数膨胀**：在 HTA 源码中大量插入冗余的伪造空函数（dummy functions）以人为膨胀文件体积，用以规避安全产品的静态体积/特征检测。
* **黑帽 SEO 斗篷脚本与 AI 助手放行机制**：
  * 自定义斗篷脚本基于访客浏览器类型、操作系统及 HTTP `Referer` 头过滤流量，仅向受支持的搜索引擎引荐流量返回仿冒钓鱼/投毒黑页，并显式将 `ChatGPT` 与 `Copilot` 加入受支持引荐来源列表。
* **DLL 侧加载投递 Bumblebee 加载器（2026 年 8 月 Veeam 样本）**：
  * 篡改版 Veeam Backup & Replication ISO 镜像内修改了原版 `Setup.exe` 导入表使其加载自定义加载器 `veeamstat.dll`，进而通过 `rundll32.exe "<SetupDir>\EnterpriseManager\x64.dll",DllRegisterServer` 执行经 VMProtect 加壳的 Bumblebee 加载器（活动标识 `"1000"`，历史标识 `"grp0003"`、`"grp0004"`）。
* **俄语开发痕迹**：
  * 跨多条攻击链的克隆站点资源文件名（含 `"Без названия"`，俄语“未命名”）、钓鱼网页调试信息及 HTA 感染链代码注释中反复出现俄语字符串，指向俄语区威胁开发生态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Stolen creds and stinging loaders: An initial access campaign via SEO poisoning - WithSecure](https://www.withsecure.com/en/resources-hub/w-labs/initial-access-via-seo-poisoning)
