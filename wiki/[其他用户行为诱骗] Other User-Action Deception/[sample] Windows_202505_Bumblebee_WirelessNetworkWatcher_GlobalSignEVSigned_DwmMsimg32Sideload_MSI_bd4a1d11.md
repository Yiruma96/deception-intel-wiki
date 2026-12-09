# [sample] Windows 2025-05 Bumblebee 木马化 NirSoft 运维工具 MSI 安装包（GlobalSign EV 签名与 dwm.exe 侧载 msimg32.dll 实样 · bd4a1d11）

* **攻击类型**：其他用户行为诱骗（伪装合法 IT 运维工具投毒、扩展验证代码签名滥用与 DLL 侧载 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2025-05-29（MalwareBazaar 归档首次捕获；安装包代码签名时间戳为 `2025-05-28 09:40:39Z`） · 面向企业 IT 运维与网管人员；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：伪装合法网管工具 `NirSoft Wireless Network Watcher`（原始交付文件名 `Wireless_Network_Watcher.msi`，OLE2/MSI 体积 `2,445,312` 字节，`Windows Installer XML Toolset (3.11.2.4516)` 构建，内含 `cab1.cab` 与组件 `FILE_InstallMeAny` / `FILE_InstallMeDll` / `FILE_InstallMeExe`） · 安装包元数据与组件：`ProductName=Wireless`、`Manufacturer=Test manufac`、`ProductVersion=1.0.0.1`、`ALLUSERS=1`、`ProductCode={DD475EBC-D961-4AF4-BB8A-BE91FA942757}`，包含正版 `WNetWatcher.exe`（`2.4.2.0`）及白加黑载荷 `dwm.exe`（`6.1.7601.17514`）+ `msimg32.dll`（`4.207.242.22055`） · 恶意家族：`Bumblebee`（MalwareBazaar 标签：`BumbleBee`） · 数字签名证书：签名主体 `LLC Vector`（Private Organization，注册号 `1195749008047`，位于 `Oryol Oblast, Oryol, sh Naugorskoye, 19D ofis 71`），签发机构 `GlobalSign GCC R45 EV CodeSigning CA 2020`（根证书 `GlobalSign Code Signing Root R45`，证书有效期 `2025-05-16T13:15:54Z` 至 `2026-05-17T13:15:54Z`，时间戳服务 `Globalsign TSA for CodeSign1 - R6`） · 样本 SHA-256：`bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35`（原始加密归档 ZIP SHA-256：`747d69366b36e6dd910c14cd0bc1db0dabb50930a586b2c966be25457e092936`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bumblebee-GlobalSignEV-MSI_bd4a1d110e65_bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bumblebee-GlobalSignEV-MSI_bd4a1d110e656976.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：运维工具投毒分发与 GlobalSign EV 代码签名信任绕过

* **行为序列与强迫交互**：
  1. 攻击者面向检索或下载常用网管工具 `NirSoft Wireless Network Watcher` 的企业 IT 运维人员，通过搜索引擎投毒等渠道分发木马化安装包 `Wireless_Network_Watcher.msi`。
  2. 该 MSI 携带由 `GlobalSign GCC R45 EV CodeSigning CA 2020` 签发给 `LLC Vector` 的有效扩展验证（EV）代码签名及合法时间戳，借高信誉签名绕过 Windows SmartScreen 拦截与基于签名的软件白名单校验（尽管安装包属性表中的厂商字段仍残留粗糙占位符 `Manufacturer=Test manufac`）。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包伪装产品元数据与代码签名主体（静态提取自安装包属性表与 PKCS#7 签名）】**
> * `"Wireless"`（安装包 `ProductName` 显示名称）
> * `"This installer database contains the logic and data required to install Wireless."`（英语，安装包摘要描述：“此安装程序数据库包含安装 Wireless 所需的逻辑与数据。”）
> * `"LLC Vector"`（扩展验证代码签名证书主体组织名称）

#### 阶段 2：安装过程释放并运行正版软件作视觉掩护

* **行为序列与强迫交互**：
  1. 用户运行 `Wireless_Network_Watcher.msi` 后，安装器以全局安装参数 `ALLUSERS=1` 将文件部署至目标应用目录 `[INSTALLFOLDER]`。
  2. 自定义动作 `RegisterAny` 随即拉起安装目录内的正版 `WNetWatcher.exe`（v`2.4.2.0`，来自 `FILE_InstallMeAny`），令网管人员看到预期的网络扫描工具界面，消除运行疑虑。
* **真实诱骗原话 / 界面文案**：原文未披露安装向导额外对话文案（主要依托正版软件前端界面完成欺骗）。

#### 阶段 3：同目录释放 `dwm.exe` 触发恶意 `msimg32.dll` 侧载

* **行为序列与强迫交互**：
  1. 与正版工具并列，安装器将 Windows 7 版本的合法系统进程 `dwm.exe`（`6.1.7601.17514`，`FILE_InstallMeExe`）及恶意伪造的动态库 `msimg32.dll`（`4.207.242.22055`，`FILE_InstallMeDll`）一并释放至非系统路径 `[INSTALLFOLDER]`。
  2. 自定义动作 `RegisterApp` 启动该副本 `dwm.exe`，利用 Windows DLL 搜索顺序劫持机制优先加载同目录的恶意 `msimg32.dll`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：部署 `Bumblebee` 初始访问加载器与边界说明

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归因（`BumbleBee`），侧载加载的 `msimg32.dll` 用于在企业内网终端植入 `Bumblebee` 加载器，为后续横向移动或勒索软件生态投放提供初始访问入口。
  2. 静态分析边界说明：已于 MSI 容器及 PKCS#7 签名层完整核验 EV 证书、安装表及 `cab1.cab` 内部三文件结构；`FILE_InstallMeDll` 等内部 PE 二进制的具体内存解码及 C2 通信需对解包后 PE 进一步动态分析，样本不包含自定义 UI 密码输入界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **EV 签名证书链、WiX 属性表与白加黑组件锚点（提取自本地实样 `bd4a1d11...msi`）**：
  * 安装包依托有效 EV 代码签名降低入口拦截风险，并在单一 `.msi` 内同时打包正常工具与侧载组件（以下仅展示静态提取元数据锚点）：
```text
Container/Builder : OLE2 (d0cf11e0a1b11ae1) | 2,445,312 bytes | WiX Toolset 3.11.2.4516
MSI Properties    : ProductName=Wireless | Manufacturer=Test manufac | ALLUSERS=1
                    ProductCode={DD475EBC-D961-4AF4-BB8A-BE91FA942757}
cab1.cab Entries  : FILE_InstallMeAny (1,353,216 B) -> [INSTALLFOLDER]WNetWatcher.exe (2.4.2.0)
                    FILE_InstallMeExe (  112,000 B) -> [INSTALLFOLDER]dwm.exe (6.1.7601.17514)
                    FILE_InstallMeDll (2,685,952 B) -> [INSTALLFOLDER]msimg32.dll (4.207.242.22055)
Code Signature    : LLC Vector (Reg 1195749008047, Oryol Oblast)
                    Issuer: GlobalSign GCC R45 EV CodeSigning CA 2020
                    Valid : 2025-05-16T13:15:54Z .. 2026-05-17T13:15:54Z | TSA: 2025-05-28T09:40:39Z
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：结合“高信任度 EV 代码签名包装 + 正常运维软件伴随运行掩护 + 非系统路径拷贝 `dwm.exe` 实施 `msimg32.dll` 侧载”，穿透基于证书声誉与单文件静态查杀的防线。
  * **防御缓解措施**：安全策略不得仅凭有效 EV 代码签名对非常规来源安装包豁免检查；在终端侧重点检测 MSI 安装包同时释放独立软件与系统可执行文件副本（如 `dwm.exe`）的行为，并严控非 `System32` 目录下的 `dwm.exe` 加载本地 `msimg32.dll`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35`）：[https://bazaar.abuse.ch/sample/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35/](https://bazaar.abuse.ch/sample/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35/)
  * 样本与归档校验：解包实样 SHA-256 `bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35`（`2,445,312` 字节）；原始加密归档 ZIP SHA-256 `747d69366b36e6dd910c14cd0bc1db0dabb50930a586b2c966be25457e092936`（`2,416,144` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Bumblebee-GlobalSignEV-MSI_bd4a1d110e65_bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Bumblebee-GlobalSignEV-MSI_bd4a1d110e656976.msi`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bd4a1d110e656976\bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.msi`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip`
