# [sample] Windows 2025-11 Latrodectus（SSL.com EV 代码签名与仿冒 SentinelOne 持久化 MSI 实样 · b78dbc66）

* **攻击类型**：其他用户行为诱骗 · 扩展验证代码签名滥用与安全软件品牌仿冒 MSI（Initial Access / Persistence / Defense Evasion） · 借持有真实企业 EV 代码签名的安装包绕过系统信誉告警，安装期间仿冒 EDR 厂商 SentinelOne 名称向 `%AppData%` 释放组件并写入拼写异常的注册表自启项
* **活跃时间与地区**：2025-11-05 首次捕获归档（来源池：`live_malwarebazaar`；签名证书有效期 `2025-04-29` 至 `2026-04-29`） · 面向 Windows 企业终端；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **安装包载体**：原始交付文件名 `temp.tmp`（Advanced Installer 构建的 Windows Installer OLE2 文档，实测 `2,012,160` 字节，魔数 `d0cf11e0a1b11ae1`；`SummaryInformation` 与 `Property` 表填报 `ProductName=sent one adapters`、`Manufacturer=Spectral edition 1`、`ProductVersion=7.9`、`ARPCONTACT=sent`、`ARPCOMMENTS=343`、`LIMITUI=1`、`REBOOT=ReallySuppress`）
  * **EV 代码签名证书链（提取自 MSI Authenticode 签名）**：签名主体 `Digital Tags Finland Oy`（芬兰 `FI`，Tampere / Pirkanmaa，注册号 `3229725-9`，Private Organization，序列号 `4131E58C49BF75E22C521546A2190F13`，指纹 `8A72BD6ADD0E597504C52AAEA9B87790FF5FDAF4`）；签发机构 `SSL.com EV Code Signing Intermediate CA RSA R3`；时间戳机构 `SSL.com Timestamping Unit 2024 E1` / `SSL.com Timestamping Issuing RSA CA R1`
  * **内嵌释放文件与自启项**：`#disk1.cab` 向 `[AppDataFolder]SentinelOne\` 释放 `SentinelAgentWorker.exe`（`262,904` 字节）、`vcruntime140.dll`（`110,440` 字节）与 `SentinelAgentCore.dll`（`1,652,784` 字节）；写入启动项 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler`
  * **信息回传动作与端点（已去活）**：`DataUploader.dll` (`SendCollectedData`) -> `hxxps://wazij[.]com/sel[.]php`
  * **恶意家族**：`Latrodectus`（MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0`（原始归档包 SHA-256：`81636b83a0bab721a8b2630f1369cce167e9ef3ff8f63544bbad1d66fb7c5fbf`，体积 `1,409,753` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus_b78dbc66a99c_b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus_b78dbc66a99cdec4.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助企业 EV 代码签名与仿冒安全软件标识投递安装包

* **行为序列与强迫交互**：
  1. 依据原档案，攻击者常借企业 IT 更新或法务通知等场景诱导终端用户运行伪装安装包（归档记录原始交付名称为 `temp.tmp`）。
  2. 安装包携带由 `SSL.com EV Code Signing Intermediate CA RSA R3` 签发给 `Digital Tags Finland Oy` 的有效扩展验证（EV）代码签名及时间戳，以此降低 Windows SmartScreen 拦截概率；同时将内部产品名称设置为 `sent one adapters` 仿冒企业级 EDR 厂商 SentinelOne。
* **真实诱骗原话 / 界面文案**：

> **【MSI 属性表品牌标识与签名主体（提取自本地实样）】**
> * 安装包产品名称与厂商属性：`"sent one adapters"` / `"Spectral edition 1"`
> * 扩展验证代码签名主体：`"Digital Tags Finland Oy"`

#### 阶段 2：精简界面静默落盘 `%AppData%\SentinelOne` 组件

* **行为序列与强迫交互**：
  1. 用户双击触发安装后，MSI 配置 `LIMITUI=1` 与 `REBOOT=ReallySuppress` 精简交互向导并抑制重启提示。
  2. 安装程序将内嵌机柜 `#disk1.cab` 中的 `SentinelAgentWorker.exe`、`vcruntime140.dll` 与 `SentinelAgentCore.dll` 释放至用户可写目录 `[AppDataFolder]SentinelOne\`（而非系统 `Program Files` 目录）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗弹窗话术。

#### 阶段 3：收集主机标识外传并写入拼写异常的 `Run` 键持久化

* **行为序列与强迫交互**：
  1. 安装过程中调用内置自定义动作 `AI_DATA_SETTER` 与 `SendCollectedData`（`DataUploader.dll`），在抑制提示弹窗（`HttpPostSuppressSpawnMsgBox=1`）的前提下采集 `USERNAME`、`COMPANYNAME`、`DOMAIN_NT_AUTHORITY`、`UserLanguageID` 与 `LogonUser` 并上报至 `hxxps://wazij[.]com/sel[.]php`。
  2. `Registry` 表在 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 下写入带拼写错误的值名 `sentinelsheduler`（漏写字母 `c`），指向 `[AppDataFolder]SentinelOne\SentinelAgentWorker.exe`（表记录键名为 `igfxSDK`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的对话话术（`sentinelsheduler` 与 `SentinelOne` 为后台注册表与目录伪装名称）。

#### 阶段 4：执行 `SentinelAgentWorker.exe` 并建立 `Latrodectus` 驻留

* **行为序列与强迫交互**：
  1. 安装序列最后阶段调度执行已落盘的 `SentinelAgentWorker.exe`（序列号 `6401`），加载同目录下的 `SentinelAgentCore.dll`。
  2. 静态分析边界说明：本轮仅对 OLE2/MSI 表项与 Authenticode 签名进行了离线静态核验，未解压执行 `#disk1.cab` 内部二进制；`Latrodectus` 家族归属与后续主机接管能力依据原档案及 MalwareBazaar 情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2/MSI 表项与 EV 代码签名结构摘要（提取自本地实样 `b78dbc66...msi`，非可执行配置锚点）**：

```text
Container / Builder : OLE2 (d0cf11e0a1b11ae1) | 2,012,160 bytes | Advanced Installer
Property / Metadata : ProductName="sent one adapters" | Manufacturer="Spectral edition 1" | Version=7.9
                      LIMITUI=1 | REBOOT=ReallySuppress | ARPCONTACT="sent" | ARPCOMMENTS="343"
EV Authenticode     : Subject="Digital Tags Finland Oy" (FI, Serial 3229725-9)
                      Issuer="SSL.com EV Code Signing Intermediate CA RSA R3"
                      TSA="SSL.com Timestamping Unit 2024 E1" (Valid 2025-04-29 .. 2026-04-29)
Directory / CAB     : [AppDataFolder]SentinelOne\ <- SentinelAgentWorker.exe, vcruntime140.dll, SentinelAgentCore.dll
Registry Persist    : SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler = [AppDataFolder]SentinelOne\SentinelAgentWorker.exe
CustomAction Post   : DataUploader.dll!SendCollectedData -> hxxps://wazij[.]com/sel[.]php (Silent Host Telemetry)
```

* **对抗原理与防御缓解**：
  * **对抗原理**：将滥用的有效 EV 代码签名（绕过信誉网关）与 EDR 品牌字样仿冒（`sent one adapters` / `SentinelOne`）结合，并借助合法安装器框架将组件落地至用户目录 `%AppData%`，规避传统白名单与权限审计。
  * **防御缓解**：不应因有效 EV 代码签名而豁免安装器行为监控；针对签名主体（如第三方普通商业公司）与声称的安全软件品牌明显不符、将安全代理类文件名释放至 `%AppData%` 目录、并创建拼写异常的自启键值（`sentinelsheduler`）以及静默向未知外部 PHP 端点上报主机环境信息的安装包，应在安装前或注册表落盘前阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0/](https://bazaar.abuse.ch/sample/b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0/)（来源池：`live_malwarebazaar`；捕获日期：`2025-11-05`；原始文件名：`temp.tmp`）
  * **SHA-256**：`b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0`（原始归档包 SHA-256：`81636b83a0bab721a8b2630f1369cce167e9ef3ff8f63544bbad1d66fb7c5fbf`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus_b78dbc66a99c_b78dbc66a99cdec46ca38ee09f7804edf082987e8fd832c612479bf5d8a46df0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus_b78dbc66a99cdec4.msi`
