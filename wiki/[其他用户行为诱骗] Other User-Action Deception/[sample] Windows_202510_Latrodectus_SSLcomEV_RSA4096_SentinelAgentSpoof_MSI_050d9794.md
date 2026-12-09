# [sample] Windows 2025-10 Latrodectus EV 扩展验证代码签名 MSI（SSL.com EV 证书滥用与仿冒 SentinelOne 实样 · 050d9794）

* **攻击类型**：其他用户行为诱骗 · 扩展验证代码签名滥用与安全软件品牌仿冒 MSI（Initial Access / Persistence / Defense Evasion） · 借持有有效企业 EV 代码签名的安装包规避信誉拦截，并在安装流程中仿冒 EDR 品牌释放组件、静默上报宿主标识与写入拼写异常自启项
* **活跃时间与地区**：2025-10-08 首次捕获归档（MalwareBazaar 归档标签：`Latrodectus, msi, signed`；EV 代码签名证书有效期 `2025-04-17` 至 `2026-04-17`） · 面向 Windows 企业终端（原档案另关联 `2025-10-24` `f4d6decc` 与 `2025-11` `b78dbc66` 构成连续跨月 EV 签名滥用样本序列，未披露具体受害机构、感染数量与涉案金额）
* **涉事软件与样本**：
  * **安装包载体**：原始交付文件名 `spear.msi`（Advanced Installer 构建的 Windows Installer OLE2 复合文档，实测 `2,958,848` 字节，魔数 `d0cf11e0a1b11ae1`；`SummaryInformation` 与 `Property` 表填报 `ProductName=sentinelone adapter`、`Manufacturer=Spectral version`、`ProductVersion=5.6`、`LIMITUI=1`、`REBOOT=ReallySuppress`）
  * **EV 代码签名证书链（提取自本地实样 Authenticode 验证）**：Windows 签名校验状态为 `Valid`；签名主体为波兰企业 `ECO BUILD HOUSE SP Z O O`（`C=PL`，`L=Białystok`，`S=Podlaskie Voivodeship`，注册号 `0000603669`，`Private Organization`，序列号 `63A1D220486892587186887E3B99011E`，指纹 `1D30351CB18AE8DF3F3D8DCEF0AE4D7948FFA067`）；签发机构 `SSL.com EV Code Signing Intermediate CA RSA R3`；时间戳机构 `SSL.com Timestamping Unit 2024 E1` / `SSL.com Timestamping Issuing RSA CA R1`
  * **内嵌释放组件与持久化项**：`#disk1.cab`（偏移 `1,192,448` 字节处）配置向用户可写目录 `[AppDataFolder]SentinelOne\` 释放 `SentinelAgentWorker.exe`（`262,904` 字节，版本 `23.4.4.223`）、`vcruntime140.dll`（`110,440` 字节，版本 `14.42.34436.0`）与 `SentinelAgentCore.dll`（`3,436,608` 字节，版本 `2.0.0.42`）；`Registry` 表记录写入用户级 `Run` 自启值 `sentinelsheduler`（表记录键名 `igfxSDK`）
  * **安装期遥测外联动作（已去活）**：`CustomAction` 调用 `DataUploader.dll`（`SendCollectedData`）向 `hxxps://hndmjx[.]com/lase[.]php` 静默上报宿主环境属性（已启用 `HttpPostSuppressSpawnMsgBox=1`）
  * **恶意家族**：`Latrodectus`（MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e`（原始压缩归档 SHA-256：`de86a1528883afefdb8333790ac31297693043058294672077d91f3d086be46e`，体积 `2,350,516` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-EVSigned-MSI_050d979457c9_050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-EVSigned-MSI_050d979457c9adfd.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助企业 EV 代码签名与仿冒安全软件标识投递安装包

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者投递原始命名为 `spear.msi` 的安装程序，并在安装包属性与安装界面标题中仿冒 EDR 品牌 `sentinelone adapter`。
  2. 该 MSI 携带由 `SSL.com EV Code Signing Intermediate CA RSA R3` 签发给波兰商业实体 `ECO BUILD HOUSE SP Z O O` 的有效扩展验证（EV）代码签名及时间戳（本地校验为 `Valid`），以此降低 Windows SmartScreen 声誉告警概率。
* **真实诱骗原话 / 界面文案**：

> **【MSI 属性表与安装向导界面文案（提取自本地实样 Property / Control 表）】**
> * 产品名称与厂商属性：`"sentinelone adapter"` / `"Spectral version"`
> * 扩展验证代码签名主体：`"ECO BUILD HOUSE SP Z O O"`
> * 安装向导欢迎与进度提示：`"Welcome to the sentinelone adapter Setup Wizard"`（英语：“欢迎使用 sentinelone adapter 安装向导”） / `"Please wait while the Setup Wizard installs sentinelone adapter."`（英语：“安装向导正在安装 sentinelone adapter，请稍候。”）

#### 阶段 2：精简交互界面并将仿冒 EDR 组件落盘至用户目录

* **行为序列与强迫交互**：
  1. 受害者双击运行安装包后，内置属性 `LIMITUI=1` 与 `REBOOT=ReallySuppress` 收缩向导交互并抑制系统重启提示。
  2. 安装程序将 `#disk1.cab` 中的 `SentinelAgentWorker.exe`、`vcruntime140.dll` 与 `SentinelAgentCore.dll` 释放至用户可写目录 `[AppDataFolder]SentinelOne\`，规避向系统级 `Program Files` 目录写入时的权限审计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗话术（界面仅展示上述标准安装向导文本）。

#### 阶段 3：静默外传宿主标识并建立拼写异常的持久化项

* **行为序列与强迫交互**：
  1. 安装执行早期调用自定义动作采集 `USERNAME`、`COMPANYNAME`、`DOMAIN_NT_AUTHORITY`、`UserLanguageID` 与 `LogonUser` 等环境信息，并在抑制提示弹窗的情况下上报至外部端点 `hxxps://hndmjx[.]com/lase[.]php`。
  2. 同时在当前用户自启注册表位置写入存在拼写漏字的键值 `sentinelsheduler`，指向用户目录中的 `SentinelAgentWorker.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的对话话术。

#### 阶段 4：安装末期直接调度执行载荷

* **行为序列与强迫交互**：
  1. 安装序列末期（序号 `6401`）直接调度启动已落盘的 `SentinelAgentWorker.exe` 并加载同目录 `SentinelAgentCore.dll`。
  2. 依据原档案及 MalwareBazaar 情报归因，该执行链用于落地 `Latrodectus` 载荷并作为后续勒索软件入口（本地离线核验仅解析 MSI 表结构与签名链，未解包运行 `#disk1.cab` 内部 PE）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **EV 代码签名信誉滥用与品牌仿冒**：使用与安全厂商毫无关联的商业实体（`ECO BUILD HOUSE SP Z O O`）有效 EV 证书签发安装包，同时将产品与组件命名伪装为 `sentinelone adapter` / `SentinelOne`，利用系统与网关对高阶代码签名证书的信任豁免穿透前置拦截。
  * **非特权目录落盘与异常自启掩护**：借正规打包框架将伪装安全代理释放至 `%AppData%` 目录，结合安装期静默宿主信息采集上报与微拼写偏差自启键值（`sentinelsheduler`）实现隐蔽驻留。
* **防御缓解措施**：
  * 取消对有效 EV 代码签名安装包的行为豁免，对签名证书主体（普通外部企业）与安装包宣称的安全软件品牌明显不符的样本实施高危拦截。
  * 在终端侧监控并阻断向 `%AppData%` 释放安全软件同名二进制、安装阶段静默向未知外部 PHP 域名回传环境属性以及写入拼写异常自启键的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e/](https://bazaar.abuse.ch/sample/050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e/)（来源池：`live_malwarebazaar`；首次捕获：`2025-10-08`；原始文件名：`spear.msi`）
  * **完整 SHA-256**：`050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e`（原始压缩归档 SHA-256：`de86a1528883afefdb8333790ac31297693043058294672077d91f3d086be46e`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-EVSigned-MSI_050d979457c9_050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-EVSigned-MSI_050d979457c9adfd.msi`
