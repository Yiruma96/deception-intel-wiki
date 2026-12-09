# [sample] Windows 2025-10 Latrodectus 双扩展名武器化 MSI 16401_.txt.msi（SSL.com EV 代码签名时间戳与仿冒 SentinelOne 持久化实样 · 328a8fb3）

* **攻击类型**：其他用户行为诱骗 · 双扩展名文书伪装、扩展验证（EV）代码签名滥用与安全软件品牌仿冒 MSI（Initial Access / Persistence / Defense Evasion） · 通过在 `.msi` 前拼接 `.txt` 欺骗隐藏文件扩展名的桌面用户误点击，同时利用有效商业 EV 代码签名通过 SmartScreen 校验，在安装阶段仿冒 EDR 品牌 SentinelOne 向 `%AppData%` 释放组件并建立注册表驻留
* **活跃时间与地区**：2025-10-06（MalwareBazaar 首次捕获日期；Authenticode 时间戳机构签发时间为 `2025-10-06 15:12:30 UTC`，签名证书有效期 `2025-10-03 15:01:35Z` 至 `2026-10-03 15:01:35Z`；内嵌 `SentinelAgentCore.dll` 修改时间为 `2025-10-06 08:08:26`） · 面向 Windows 企业终端；原档案未披露具体受害国家、感染数量与涉案金额
* **涉事软件与样本**：
  * **安装包载体**：原始交付文件名 `16401_.txt.msi`（Advanced Installer 构建的 OLE2/CFB MSI 安装包，实测 `2,543,616` 字节，魔数 `d0cf11e0a1b11ae1`；`SummaryInformation` 与 `Property` 表填报 `ProductName=sentinelone adapter`、`Manufacturer=Spectral version`、`ProductVersion=5.6`、`ProductCode={CDB20940-605B-4C39-B9F8-9DE7B2885063}`、`UpgradeCode={2AE71678-7CA8-4C10-933A-EE799EF791A4}`、`LIMITUI=1`、`REBOOT=ReallySuppress`，与 10 月下旬无外层签名变种 `f4d6decc` 共用同一安装器工程 GUID）
  * **EV 代码签名证书链（提取自 `\x05DigitalSignature` 流，`9,788` 字节，系统 `Get-AuthenticodeSignature` 验签状态 `Valid`）**：签名主体 `GENERAL PLASTICS LIMITED`（肯尼亚 `KE`，Nairobi，Private Organization，注册号 `C.15403`，证书序列号 `4BC686E2CD8CBD3B83A75FC82D509D91`，SHA-1 指纹 `77EA92F19B867DFFA05AEF22190BF261B1423A68`）；签发机构 `SSL.com EV Code Signing Intermediate CA RSA R3` -> `SSL.com EV Root Certification Authority RSA R2`；时间戳机构 `SSL.com Timestamping Unit 2024 E1`（签发者 `SSL.com Timestamping Issuing RSA CA R1`，证书序列号 `5A5AACE81A356EB462868D577DE03DC7`，SHA-1 指纹 `F57441AB25FCCD323D52BD3A4B9E50403E47D3B9`，签发时间 `2025-10-06 15:12:30 UTC`）
  * **内嵌释放文件与自启项**：`#disk1.cab`（`1,343,846` 字节，位于偏移 `1,189,376`）向 `[AppDataFolder]SentinelOne\` 释放 `SentinelAgentWorker.exe`（`262,904` 字节，v`23.4.4.223`）、`vcruntime140.dll`（`110,440` 字节，v`14.42.34436.0`）与 `SentinelAgentCore.dll`（`2,769,968` 字节，v`3.1.0.245`）；写入自启键 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler`
  * **信息回传动作与端点（已去活）**：`DataUploader.dll` (`SendCollectedData`) -> `hxxps://dshlj[.]com/ron[.]php`
  * **恶意家族**：`Latrodectus` / `Latrodectus-TxtMSI-SentinelSpoof`
  * **SHA-256**：`328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff`（原始加密归档 ZIP SHA-256：`139bba9ece12141c6e2e1ac02824ce97a8ed7b4c6b313cfaaf4f013d2c411f8f`，`1,937,725` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-TxtMSI-SentinelSpoof_328a8fb3ff41_328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-TxtMSI-SentinelSpoof_328a8fb3ff41093c.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以数字编号 `.txt.msi` 双扩展名与有效 EV 签名绕过用户与信誉防线

* **行为序列与强迫交互**：
  1. 攻击者将安装包命名为数字编号文档样式的 `16401_.txt.msi`；在 Windows 资源管理器默认隐藏已知文件扩展名的环境下，用户界面仅可见类似纯文本文档的 `16401_.txt`，诱导其放松警惕并双击运行。
  2. 该 MSI 文件同时携带由 `SSL.com EV Code Signing Intermediate CA RSA R3` 签发给 `GENERAL PLASTICS LIMITED` 的有效扩展验证（EV）代码签名及 `2025-10-06 15:12:30 UTC` 时间戳，用于绕过 Windows SmartScreen 拦截并降低安全提示告警级别；内部元数据则仿冒企业安全软件标识 `sentinelone adapter`。
* **真实诱骗原话 / 界面文案**：

> **【双扩展名投递文件名、EV 签名主体与 MSI 属性标识（提取自本地实样）】**
> * 原始投递文件名：`"16401_.txt.msi"`
> * 扩展验证代码签名主体：`"GENERAL PLASTICS LIMITED"`
> * 安装包产品名称与厂商属性：`"sentinelone adapter"` / `"Spectral version"`

#### 阶段 2：静默收集主机身份环境信息并向外部 PHP 接口上报

* **行为序列与强迫交互**：
  1. 安装触发后，在执行流前期（序号 `201–202`）通过 `AI_DATA_SETTER` 设定 `HttpPostSuppressSpawnMsgBox=1` 抑制一切提示窗口。
  2. 随即调用内置 `DataUploader.dll` (`SendCollectedData`) 采集当前终端的 `USERNAME`、`COMPANYNAME`、`DOMAIN_NT_AUTHORITY`、`UserLanguageID` 与 `LogonUser`，悄无声息回传至 `hxxps://dshlj[.]com/ron[.]php`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（采集与回传动作均在静默抑制弹窗条件下触发）。

#### 阶段 3：精简向导释放仿冒 EDR 组件至 `%AppData%` 并写入异常自启键

* **行为序列与强迫交互**：
  1. 安装包借助 `LIMITUI=1` 与 `REBOOT=ReallySuppress` 缩减安装确认环节并屏蔽重启提示。
  2. 随后从 `#disk1.cab`（`1,343,846` 字节）将 `SentinelAgentWorker.exe`、`vcruntime140.dll` 及较大体积的核心动态库 `SentinelAgentCore.dll`（`2,769,968` 字节）释放至非特权用户目录 `[AppDataFolder]SentinelOne\`（序号 `4000`）。
  3. `Registry` 表（记录名 `igfxSDK`，序号 `5000`）向 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 写入拼写异常的启动项值名 `sentinelsheduler`，指向 `[AppDataFolder]SentinelOne\SentinelAgentWorker.exe` 建立开机驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向用户展示的附加弹窗话术（`SentinelOne` 目录与 `sentinelsheduler` 键名为后台持久化伪装路径）。

#### 阶段 4：安装结束前调度执行 `SentinelAgentWorker.exe` 驻留主机

* **行为序列与强迫交互**：
  1. 执行序列末尾（序号 `6401`）直接运行已落盘的 `SentinelAgentWorker.exe`，继而加载同目录 `SentinelAgentCore.dll`。
  2. 静态分析边界说明：本轮离线核验完整覆盖 OLE2/MSI 表项、`#disk1.cab` 目录项及 Authenticode 签名链验证，未解压运行 `#disk1.cab` 内部二进制；`Latrodectus` 家族归属与后续控制逻辑依据原档案及 MalwareBazaar 情报记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2/MSI 表项与 EV 代码签名结构摘要（提取自本地实样 `328a8fb3...msi`，纯静态结构元数据）**：

```text
Container / Builder : OLE2 (d0cf11e0a1b11ae1) | 2,543,616 bytes | Advanced Installer
Property / GUIDs    : ProductName="sentinelone adapter" | Manufacturer="Spectral version" | Version=5.6
                      ProductCode={CDB20940-605B-4C39-B9F8-9DE7B2885063} | UpgradeCode={2AE71678-7CA8-4C10-933A-EE799EF791A4}
                      LIMITUI=1 | REBOOT=ReallySuppress
EV Authenticode     : Valid (\x05DigitalSignature 9,788 B) | TSA Time: 2025-10-06 15:12:30 UTC
                      Subject="GENERAL PLASTICS LIMITED" (KE, C.15403, Thumbprint 77EA92F19B867DFFA05AEF22190BF261B1423A68)
                      Issuer="SSL.com EV Code Signing Intermediate CA RSA R3"
                      TSA="SSL.com Timestamping Unit 2024 E1" (Issuer: SSL.com Timestamping Issuing RSA CA R1)
Directory / CAB     : [AppDataFolder]SentinelOne\ <- SentinelAgentWorker.exe (262,904 B),
                                                     vcruntime140.dll (110,440 B), SentinelAgentCore.dll (2,769,968 B)
Registry Persist    : SOFTWARE\Microsoft\Windows\CurrentVersion\Run\sentinelsheduler = [AppDataFolder]SentinelOne\SentinelAgentWorker.exe
CustomAction Post   : DataUploader.dll!SendCollectedData -> hxxps://dshlj[.]com/ron[.]php (Silent Host Telemetry)
```

* **对抗原理与防御缓解**：
  * **对抗原理**：将“`.txt.msi` 双扩展名文书视觉欺骗 + 有效商业实体 EV 代码签名信誉绕过 + 仿冒企业 EDR 命名与 `%AppData%` 非特权路径隐蔽驻留”三层结合，同时突破用户识别警惕性与系统签名信任链。
  * **防御缓解**：在终端侧强制显示已知文件扩展名并对邮件/下载目录中的双扩展名可执行或安装包文件（`*.txt.msi`）触发高危告警；取消对通用企业 EV 代码签名的默认安装放行特权，针对签名组织（制造业/贸易实业公司）与产品宣称品牌（SentinelOne）明显矛盾、向 `%AppData%` 释放安全代理组件及写入异常拼写 `Run` 键值的安装包实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff/](https://bazaar.abuse.ch/sample/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff/)（来源池：`live_malwarebazaar`；原始文件名 `16401_.txt.msi`；捕获日期 `2025-10-06`；家族标签：`Latrodectus`）
  * **SHA-256**：`328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff`（原始加密归档 ZIP SHA-256：`139bba9ece12141c6e2e1ac02824ce97a8ed7b4c6b313cfaaf4f013d2c411f8f`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-TxtMSI-SentinelSpoof_328a8fb3ff41_328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-TxtMSI-SentinelSpoof_328a8fb3ff41093c.msi`
  * **关联本地历史归档路径**：[328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/328a8fb3ff41093c/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi)；[328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip)
