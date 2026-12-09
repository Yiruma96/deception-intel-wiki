# [APT] FIN7仿冒IP Scanner与企业软件官网投放恶意MSI包诱骗IT运维安装

* **攻击类型**：搜索引擎投毒与恶意广告（SEO Poisoning / Malvertising）/ 高仿企业软件官网与虚假浏览器更新弹窗 / `ms-appinstaller` 协议滥用与恶意 MSI/MSIX 安装包投递
* **活跃时间与地区**：2013 年起持续活跃；本轮基础设施与安装器波次覆盖 2023 年 9 月（`advanced-ip-sccanner[.]com` 波次）、2023 年 11–12 月（MSIX / `ms-appinstaller` 集中滥用）至 2024 年 7 月及 2025 年 4 月（GrayAlpha 假冒 7-Zip 站点仍活跃） · 美国、欧洲及全球企业（重点针对 IT 运维、零售、酒店、金融、科技、法律、咨询与媒体等行业域控主机）；已知单波次（2023 年 9 月底）即导致 **212 台以上系统**回连 Carbanak C2，Silent Push 累计检出 **4,000+ 个**关联空壳/钓鱼/载荷分发域名与子域名
* **涉事软件与样本**：
  * **被仿冒企业与运维软件**：`Advanced IP Scanner`、`7-Zip`、`AnyDesk`、`PuTTY`、`Notepad++`、`Sublime Text`、`Python`、`Node.js`、`pgAdmin`、`Cisco AnyConnect`、`Zoom`、`Webex`、`Google Meet`、`TeamViewer`、`Tableau`、`SAP Concur`、`LexisNexis`、`Westlaw`、`Bloomberg Terminal`、`QuickBooks`、`Grammarly`、`Airtable`、`Asana`、`Workable`、`Bitwarden`、`ProtectedPDFViewer`、`AIMP`、`AutoDesk`、`SharePoint` / `OneDrive`
  * **恶意家族与加载器**：`Carbanak`、`Gracewire`、`POWERTRASH`、`NetSupport RAT`（又称 NetSupport Manager，`client32.exe` / `MGJFFRT466`）、`PowerNet`、`MaskBat`（FakeBat 定制变体）、`EugenLoader`（Storm-1113 提供）、`BATLOADER`、`DiceLoader`、`Anubis`、`AuKill`（AvNeutralizer）、`SectopRAT`、`DarkGate`；后续勒索投递关联 `Clop` 与 `Black Basta`
  * **代表性伪装域名与基础设施**：`advanced-ip-sccanner[.]com`、`advanced-ip-scanner[.]link`、`advancedipscannerapp[.]com`、`hotnotepad[.]com`、`netepadtee[.]com`、`multyimap[.]com`、`thomsonreuter[.]info`、`thomsonreuter[.]pro`、`westlaw[.]top`、`concur[.]pm` / `concur[.]re` / `concur[.]cfd` / `concur[.]life`、`lexisnexis[.]day` / `lexisnexis[.]pro`、`dr1ve[.]xyz`、`womansvitamin[.]com`、`storageplace[.]pro`、`sun1[.]space`、`cybercloudsec[.]com`（仿冒安全公司）；主要托管于 `Stark Industries Solutions`（AS44477）、`FORTIS-AS`（AS41745 / `hip-hosting`）与 `NOVOSERVE-AS`；流量分发系统 `TAG-124`
  * **代表性安装包哈希与签名伪装**：`LexisNexis.msix`（MD5: `ff25441b7631d64afefdb818cfcceec7`，盗用中国企业 `Cangzhou Chenyue Electronic Technology Co., Ltd.` 证书标识）；Sangria Tempest MSIX 样本 SHA-256: `2ba527fb8e31cb209df8d1890a63cda9cd4433aa0b841ed8b86fa801aff4ccbd`、`06b4aebbc3cd62e0aadd1852102645f9a00cc7eea492c0939675efba7566a6de`；其余仿冒软件 MSIX 样本涵盖 `pgadmin4.msix`（`032d68449a93200aa257943b7e22e619e5ab383f61c7466f7872eeba5ea5b838`）、`ZoomInstaller.msix`（`8a24b6f83761561d8b71429f586248f264139aee2d8349f375ccbba702e4ecb2`）、`npp.Installer.x64.msix`（`50b102938d29cc7f61c67da6981545c69f70c7178d009ec1999ee0ddfe81ebba`）、`anyconnect-win.msix`（`fdfd96f00e9e713cf86e2d32fb0c653b66fccc0e4969eac9f26d5cdcca98ff7d`）、`SAPConcur.msix`（`41c671332b58f92187e32771ed1ba86c1ed256e36f036f74c91cf1aa7db07bc2`）等；Carbanak C2 `166[.]1[.]160[.]118:443`、NetSupport C2 `166[.]88[.]159[.]37:443`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官网建站、动态斗篷与搜索广告引流

* **行为序列与强迫交互**：
  1. **海量域名与空壳变形**：FIN7 及其关联集群（微软追踪为 `Sangria Tempest`，Recorded Future 追踪其重叠分支为 `GrayAlpha`）在防弹主机商批量注册超过 4,000 个高仿域名与子域名，早期先挂设看似正常的小企业/资讯“空壳站点”，随后依据访客地理区域、IP 地址、本地时间、连接类型及浏览器 JS 状态，动态变形为高仿软件下载官网或钓鱼页。
  2. **多渠道精准导流**：当企业 IT 运维人员、法务或财务人员在 Google、Bing 搜索 `Advanced IP Scanner`、`7-Zip`、`AnyDesk`、`Zoom`、`SAP Concur` 或 `LexisNexis` 等工具时，通过恶意搜索广告（Malvertising）或 SEO 投毒被导入高仿下载页；同期生态内协同团伙（如 `Storm-1674`）亦通过外部租户发起的 Microsoft Teams 会议聊天投递仿冒 SharePoint 与网络安全工具页面链接（借助会议聊天规避一对一聊天的接受/拦截提示），并配合 `TAG-124` 流量分发系统导流。
* **真实诱骗原话 / 界面文案**：

> **【高仿下载页与诱导按钮/提示文案】**
> * `"Download Sublime Text"`（直译：“下载 Sublime Text”，出现于 `netepadtee[.]com`）
> * `"Download Node.js"`（直译：“下载 Node.js”，出现于 `multyimap[.]com`）
> * `"The file could not be opened"`（直译：“无法打开该文件”，出现于仿冒 SharePoint 站点 `dr1ve[.]xyz`，引导点击下载按钮）

#### 阶段 2：虚假浏览器扩展/更新弹窗与 `ms-appinstaller` 协议拉起

* **行为序列与强迫交互**：
  1. **页面指纹探测与弹窗强迫交互**：目标访问高仿页面后，页面嵌入的 JS（如 `getIPAddress()` 与 `trackPageOpen()`）先向 `cdn40[.]click` 等 CDN 主题域回传指纹，随后展示逼真的软件下载页、虚假“需要浏览器扩展”提示框（`"Requires Browser Extension!"`）、虚假浏览器更新界面，或仿冒 SharePoint PDF 点击后的假报错弹窗。
  2. **绕过浏览器下载警告**：受害者点击下载按钮或假报错框中的确认键后，页面通过 JavaScript 直接调用 Windows `ms-appinstaller` URI 协议处理器或通过 `/download.php` 分发签名的 `.msix` / `.msi` 安装包，从而绕过浏览器常规可执行文件下载警示与 Microsoft Defender SmartScreen 拦截，直接唤起 Windows 桌面端“应用安装程序（App Installer）”界面。
* **真实诱骗原话 / 界面文案**：

> **【高仿站点弹窗原话】**
> * `"Requires Browser Extension!"`（直译：“需要浏览器扩展！”，出现于 `thomsonreuter[.]info`、`thomsonreuter[.]pro`、`westlaw[.]top` 等站点，诱导点击安装伪装 MSIX 包）
>
> **【原文转述话术】**
> * 微软报告披露仿冒 SharePoint 招聘机会页面的诱导逻辑：当目标用户点击页面中任意 PDF 文档时即弹出虚假错误提示，点击 `"OK"` 便直接调用 `ms-appinstaller` 协议拉起安装包。

#### 阶段 3：伪装企业签名安装包确认与域环境筛选执行

* **行为序列与强迫交互**：
  1. **诱导点击安装按钮**：Windows 桌面端 App Installer 窗口显示伪装的目标软件名称（如 Adobe、Zoom、LexisNexis 等）以及盗用第三方合法企业的签名证书信息（如 `Cangzhou Chenyue Electronic Technology Co., Ltd.`），诱导不知情的运维或办公人员点击 `"Install"`（安装）。
  2. **双轨执行与域控目标筛选**：安装完成后，MSIX/MSI 包在后台无窗口静默运行内置引导脚本（如通过 `PsfRunDll64.exe` 拉起 `fix.ps1`、`PowerNet`、`MaskBat` 或 `EugenLoader`）。以 `LexisNexis.msix` 为例，脚本一面打开真实 `https://www.lexisnexis.com/` 网页充当掩护消除用户疑心，一面查询 `Win32_ComputerSystem` 的 `Domain` 属性：若主机处于独立 `WORKGROUP` 工作组则静默退出，仅针对已加入企业域控的主机展开加密载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 桌面端 App Installer 界面向用户呈现熟悉的软件名称并诱导点击 `"Install"`（安装），但其中显示的发布者（Publisher）并非用户预期的原厂软件商（`"Note the Publisher is not who a user should expect to be publishing this software."`）。

#### 阶段 4：静默远控植入、权限提升与勒索软件移交

* **行为序列与强迫交互**：
  1. **多家族后门落地**：确认目标处于企业域环境后，加载器解压受密码保护的内置归档或运行混淆脚本 `POWERTRASH`，部署静默配置的 `NetSupport RAT`（隐藏系统托盘、禁用聊天与断开菜单，回连 `166[.]88[.]159[.]37:443`）或植入 `Carbanak`、`Gracewire`、`Cobalt Strike` 后门；2023 年 9 月底基于仿冒 `advanced-ip-sccanner[.]com` 的攻击在短时间内即令 212 余台终端接入 Carbanak C2 `166[.]1[.]160[.]118:443`。
  2. **域内横向与勒索变现**：攻击者借助窃取的域内凭据、OpenSSH 与 Impacket 横向移动并提权，配合 EDR 禁用工具 `AuKill` 破坏终端防护，窃取高价值企业数据后实施定向勒索或向合作团伙移交权限部署 `Clop`、`Black Basta` 等勒索软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **协议与签名绕过机制**：2023 年底至 2024 年波次大规模滥用 Windows `ms-appinstaller` URI 协议与签名的 MSIX 应用包（微软随后在 App Installer `1.21.3421.0` 版本中默认禁用了该协议处理器），并盗用与目标软件毫无关联的第三方公司数字签名（例如 `LexisNexis.msix` 清单中 `Publisher` 字段签发给 `Cangzhou Chenyue Electronic Technology Co., Ltd.`）以通过基础签名校验。
* **静态配置与反工作组（沙箱）筛选**：`LexisNexis.msix` 内嵌 JSON 配置将执行入口指向 `VFS\ProgramFilesX64\PsfRunDll64.exe` 并在隐藏窗口模式下以 `RemoteSigned` 策略调用 `fix.ps1`；脚本首先打开真实官网掩护操作，随后通过 WMI 读取机器域信息并明确跳过 `WORKGROUP` 非域环境，仅在企业域主机上调用 `7za.exe` 配合硬编码密码 `1234567890` 解压 `client2.7z` 与 `client1.7z` 并执行 `client32.exe`。
* **远控静默化配置与指纹回传**：释放的 `NetSupport RAT` 配置文件（`client32u.ini`）将 `silent=1`、`SysTray=0`、`DisableChat=1`、`DisableDisconnect=1`、`DisableMessage=1` 及 `DisableRequestHelp=1` 全部开启，彻底剥离客户端可视化托盘与人工干预入口，仅经由 `TCP/443` 网关地址维持长连接。高仿钓鱼站前端普遍复用 `getIPAddress()` 与 `trackPageOpen()` 脚本对访问者进行环境与地理筛选，按访客特征差异化返回合法程序或恶意载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Silent Push: Largest Group of FIN7 Domains Ever Found: 4,000+ IOFA](https://www.silentpush.com/blog/fin7)
  * [Recorded Future: GrayAlpha Uses Diverse Infection Vectors to Deploy PowerNet Loader](https://www.recordedfuture.com/research/grayalpha-uses-diverse-infection-vectors-deploy-powernet-loader-netsupport-rat)
  * [Microsoft Security Blog: Financially motivated threat actors misusing App Installer](https://www.microsoft.com/en-us/security/blog/2023/12/28/financially-motivated-threat-actors-misusing-app-installer)
