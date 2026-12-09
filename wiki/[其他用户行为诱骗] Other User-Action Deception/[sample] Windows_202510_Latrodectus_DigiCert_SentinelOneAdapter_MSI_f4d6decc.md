# [sample] Windows 2025-10 Latrodectus 仿 SentinelOne 杀软适配器 connect.msi（%AppData% 伪装落盘、sentinelsheduler 自启与静默主机回传实样 · f4d6decc）

* **攻击类型**：其他用户行为诱骗 · 冒充企业终端安全软件（EDR）品牌标识的武器化 MSI 安装包（Initial Access / Persistence / Defense Evasion） · 以“接入客户端 `connect.msi`”名义配合 `sentinelone adapter` 安装包元数据诱导用户双击安装，随后静默采集主机身份并向外部 PHP 端点回传，向 `%AppData%` 释放仿冒组件并写入拼写异常的注册表自启项
* **活跃时间与地区**：2025-10-24（MalwareBazaar 首次捕获日期；内嵌 `#disk1.cab` 中 `SentinelAgentCore.dll` 修改时间为 `2025-10-02 04:32:48`） · 面向 Windows 企业与办公终端；原档案未披露具体受害国家、感染数量与涉案金额
* **涉事软件与样本**：
  * **安装包载体**：原始交付文件名 `connect.msi`（Advanced Installer 构建的 OLE2/CFB MSI 安装包，实测 `1,796,608` 字节，魔数 `d0cf11e0a1b11ae1`；`SummaryInformation` 与 `Property` 表填报 `ProductName=sentinelone adapter`、`Manufacturer=Spectral version`、`ProductVersion=5.6`、`ProductCode={CDB20940-605B-4C39-B9F8-9DE7B2885063}`、`UpgradeCode={2AE71678-7CA8-4C10-933A-EE799EF791A4}`、`LIMITUI=1`、`REBOOT=ReallySuppress`）
  * **签名核验事实（本地实测纠偏）**：外层 `connect.msi` 容器本身**无** `\x05DigitalSignature` 流（Authenticode 核验结果为 `NotSigned`）；原档案所称 `DigiCert` 字样实测来自 `Binary` 表内嵌的两个 Advanced Installer 框架辅助组件 `aicustact.dll`（`446,944` 字节）与 `DataUploader.dll`（`364,512` 字节），二者携带合法厂商 `Caphyon SRL`（`thawte SHA256 Code Signing CA`）代码签名及 `DigiCert SHA2 Assured ID Timestamping CA`（`2022-01-20`）时间戳
  * **内嵌释放文件与自启项**：`#disk1.cab`（`612,440` 字节，位于偏移 `1,183,744`）向 `[AppDataFolder]SentinelOne\` 释放 `SentinelAgentWorker.exe`（`262,904` 字节，v`23.4.4.223`）、`vcruntime140.dll`（`110,440` 字节，v`14.42.34436.0`）与 `SentinelAgentCore.dll`（`1,183,232` 字节，v`18.0.11116.177`）；写入自启键 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler`
  * **信息回传动作与端点（已去活）**：`DataUploader.dll` (`SendCollectedData`) -> `hxxps://lubiin[.]com/feru[.]php`
  * **恶意家族**：`Latrodectus` / `Latrodectus-SentinelSpoof-MSI`
  * **SHA-256**：`f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433`（原始加密归档 ZIP SHA-256：`cafda3ddcba9098fa1074668d5355907e2754596ad311393ebc0f2bd44053d25`，`1,198,036` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-SentinelSpoof-MSI_f4d6deccd66f_f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-SentinelSpoof-MSI_f4d6deccd66f5394.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以网络接入客户端名义及 EDR 品牌标识诱导运行安装包

* **行为序列与强迫交互**：
  1. 攻击者以常见企业接入组件名义投递名为 `connect.msi` 的安装包，并在 MSI 数据库摘要与 `Property` 表中将产品名称设为 `sentinelone adapter`（冒充知名终端安全厂商 SentinelOne），而将开发商字段填报为无关名称 `Spectral version`。
  2. 该 MSI 模板在框架内嵌组件中保留了合法签名后的 Advanced Installer 辅助 DLL，外层安装包本身未附带签名；受害者运行安装包时看到精简向导界面的 `sentinelone adapter` 标题，误以为属于企业安全合规配置而继续推进安装。
* **真实诱骗原话 / 界面文案**：

> **【外部投递文件名与 MSI 安装界面属性标识（提取自本地实样）】**
> * 原始投递文件名：`"connect.msi"`
> * 产品名称与厂商标识：`"sentinelone adapter"` / `"Spectral version"`
> * 向导进度提示模板：`"Please wait while the [Wizard] [Progress2] [ProductName]. This may take several minutes."`（“请稍候，向导正在安装 sentinelone adapter，这可能需要几分钟。”）

#### 阶段 2：静默采集主机与登录账号信息并外传至远程端点

* **行为序列与强迫交互**：
  1. 在安装执行序列极早期（序号 `201–202`），安装包通过自定义动作 `AI_DATA_SETTER` 配置 `HttpPostSuppressSpawnMsgBox=1` 屏蔽一切错误或确认弹窗。
  2. 随后调用 `DataUploader.dll` 导出函数 `SendCollectedData`，静默采集受感染主机的 `USERNAME`、`COMPANYNAME`、`DOMAIN_NT_AUTHORITY`、`UserLanguageID` 与 `LogonUser` 字段，并通过 HTTPS POST 提交至 `hxxps://lubiin[.]com/feru[.]php`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（采集与上报过程通过 `HttpPostSuppressSpawnMsgBox=1` 静默抑制提示框）。

#### 阶段 3：精简向导落盘仿冒 EDR 组件至 `%AppData%` 并写入异常自启键

* **行为序列与强迫交互**：
  1. 安装包启用 `LIMITUI=1` 与 `REBOOT=ReallySuppress` 最小化安装交互流程并阻止系统重启提示。
  2. 与正版企业 EDR 部署于受保护系统目录不同，该安装器从 `#disk1.cab` 将 `SentinelAgentWorker.exe`、`vcruntime140.dll` 与 `SentinelAgentCore.dll` 释放至普通用户可写目录 `[AppDataFolder]SentinelOne\`（序号 `4000`）。
  3. 随后 `Registry` 表（记录名 `igfxSDK`，序号 `5000`）向 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 写入带拼写错误的自启键值 `sentinelsheduler`（漏写字母 `c`），指向 `[AppDataFolder]SentinelOne\SentinelAgentWorker.exe`（与 2025-10 初变种 `328a8fb3` 及 2025-11 EV 签名变种 `b78dbc66` 共享同一模板体系）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向用户展示的话术（`SentinelOne` 目录与 `sentinelsheduler` 键名为后台文件系统与注册表伪装命名）。

#### 阶段 4：安装末尾触发 `SentinelAgentWorker.exe` 建立 `Latrodectus` 驻留

* **行为序列与强迫交互**：
  1. 安装执行序列末尾（序号 `6401`）直接调度启动刚刚释放的 `SentinelAgentWorker.exe`，由其侧载或加载同目录下的 `SentinelAgentCore.dll`。
  2. 静态分析边界说明：本轮仅对 OLE2/MSI 数据库表项、Authenticode 签名状态与 `#disk1.cab` 文件头进行了离线静态核验，未解压执行 `#disk1.cab` 内部 PE 载荷；`Latrodectus` 家族归因与后续主机控制能力依据原档案及 MalwareBazaar 情报归档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2/MSI 表项与静态结构核验（提取自本地实样 `f4d6decc...msi`，纯静态结构元数据）**：

```text
Container / Builder : OLE2 (d0cf11e0a1b11ae1) | 1,796,608 bytes | Advanced Installer
Property / GUIDs    : ProductName="sentinelone adapter" | Manufacturer="Spectral version" | Version=5.6
                      ProductCode={CDB20940-605B-4C39-B9F8-9DE7B2885063} | UpgradeCode={2AE71678-7CA8-4C10-933A-EE799EF791A4}
                      LIMITUI=1 | REBOOT=ReallySuppress
Signature Status    : Outer MSI NotSigned (no \x05DigitalSignature stream);
                      Embedded Binary DLLs (aicustact.dll, DataUploader.dll) signed by Caphyon SRL w/ DigiCert TSA
Directory / CAB     : [AppDataFolder]SentinelOne\ <- SentinelAgentWorker.exe (262,904 B),
                                                     vcruntime140.dll (110,440 B), SentinelAgentCore.dll (1,183,232 B)
Registry Persist    : SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler = [AppDataFolder]SentinelOne\SentinelAgentWorker.exe
CustomAction Post   : DataUploader.dll!SendCollectedData -> hxxps://lubiin[.]com/feru[.]php (Silent Host Telemetry)
```

* **对抗原理与防御缓解**：
  * **对抗原理**：直接套用合法商用打包器 Advanced Installer 构建标准安装流程，借用知名安全软件 `SentinelOne` 名称与高相似度文件命名掩盖 `%AppData%` 非特权路径释放及外传行为；同时利用打包器自带已签名助手 DLL 使安装包二进制中天然包含合法时间戳证书字符。
  * **防御缓解**：在安装前核验外层 `.msi` 容器自身的 Authenticode 完整性（不依赖内嵌第三方 DLL 签名字符串）；拦截将安全软件/EDR 命名组件安装至用户可写 `%AppData%` 目录的行为；对 `Run` 键写入拼写异常自启项（如 `sentinelsheduler`）及安装期静默向外部 PHP 接口上报主机环境变量的动作实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433/](https://bazaar.abuse.ch/sample/f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433/)（来源池：`live_malwarebazaar`；原始文件名 `connect.msi`；捕获日期 `2025-10-24`；家族标签：`Latrodectus`）
  * **SHA-256**：`f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433`（原始加密归档 ZIP SHA-256：`cafda3ddcba9098fa1074668d5355907e2754596ad311393ebc0f2bd44053d25`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-SentinelSpoof-MSI_f4d6deccd66f_f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-SentinelSpoof-MSI_f4d6deccd66f5394.msi`
  * **关联本地历史归档路径**：[f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f4d6deccd66f5394/f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.msi)；[f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f4d6deccd66f53945205ff720af0e9cce47afa04834fb0807beb00fcb8506433.zip)
