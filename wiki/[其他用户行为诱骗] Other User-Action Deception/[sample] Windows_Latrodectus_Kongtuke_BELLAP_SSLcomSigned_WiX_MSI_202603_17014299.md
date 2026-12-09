# [sample] Windows 2026-03 Latrodectus / Kongtuke（BELLAP LIMITED 商业签名伪装 Updater Wizard WiX MSI 实样 · 17014299）

* **攻击类型**：其他用户行为诱骗 · 伪装通用更新向导与商业代码签名滥用 WiX MSI（Initial Access / Execution / Defense Evasion） · 借持有 SSL.com 商业签名的伪造 `Updater Wizard` 安装包降低用户与网关戒心，通过 WiX 托管进程外自定义动作加载二阶段载荷
* **活跃时间与地区**：2026-03-13 首次捕获归档（来源池：`live_malwarebazaar`；内嵌签名证书有效期 `2023-01-30` 至 `2023-12-18`） · 面向 Windows 终端用户；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **安装包载体**：原始交付文件名 `info_IR-99661418.msi`（`Windows Installer XML Toolset (3.11.2.4516)` 构建的 OLE2 文档，实测 `1,130,496` 字节，魔数 `d0cf11e0a1b11ae1`；`Property` 与 `SummaryInformation` 表填报 `ProductName=Updater Wizard`、`Manufacturer=User`、`ProductVersion=1.0.0.0`、`REBOOT=ReallySuppress`，声明 `#Updater20Wizard.cab` 与 `ProgramFiles64Folder` 下随机目录标识 `ahdhsqhf`）
  * **代码签名证书链（提取自 MSI Authenticode 签名）**：签名主体 `BELLAP LIMITED`（英国 `GB`，Sandhurst / England，序列号 `698FF388ADB50B88AFB832E76B0A0AD1`，指纹 `D1DE8B155C9D45ADB47BA96BDC8670C84BB4390A`，无独立时间戳）；签发机构 `SSL.com Code Signing Intermediate CA RSA R1`（关联 CRL/OCSP 端点 `cert.ssl.com`、`ocsps.ssl.com`、`sslcom.ocsp-certum.com`）
  * **托管自定义动作组件**：`Binary` 表嵌入 `XNPNKL_File` 与 `calc` 流，`CustomAction` 声明动作 `XNPNKL`（含 `SfxCA` / `CustomAction.config` / `zzzzInvokeManagedCustomActionOutOfProcW` 托管执行宿主）
  * **恶意家族**：`Latrodectus (IcedID / Kongtuke)`（MalwareBazaar 归档标签与原档案家族归属）
  * **SHA-256**：`17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f`（原始归档包 SHA-256：`114edf25c509923c425ae5b65beb87da67cf5bfdf6272727a5986a3609262642`，体积 `679,172` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus_(IcedID_Kongtuke)_17014299f399_17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus_(IcedID_Kongtuke)_17014299f399f71d.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助商业代码签名与通用更新向导标识投递 MSI

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者通过版权投诉链接、被入侵站点注入（Kongtuke）或虚假交互引导等渠道投递 `info_IR-99661418.msi`。
  2. 该 MSI 持有 `SSL.com Code Signing Intermediate CA RSA R1` 签发给英国实体 `BELLAP LIMITED` 的代码签名证书，并在安装属性中将产品名设置为泛化的 `Updater Wizard`（同时将发布者属性敷衍填写为 `Manufacturer=User`），借合法签名外观诱导用户双击运行。
* **真实诱骗原话 / 界面文案**：

> **【MSI 交付文件名、产品摘要描述与签名主体（提取自本地实样）】**
> * 原始交付文件名：`"info_IR-99661418.msi"`
> * 安装包产品名与摘要注释：`"Updater Wizard"` / `"This installer database contains the logic and data required to install Updater Wizard."`（英语：“更新向导” / “此安装数据库包含安装 Updater Wizard 所需的逻辑和数据。”）
> * 代码签名主体：`"BELLAP LIMITED"`

#### 阶段 2：无常规文件安装表的空壳化部署与静默属性配置

* **行为序列与强迫交互**：
  1. 静态解析本地 MSI 数据库可见，其 `File` 表为空（0 条文件记录），仅在 `Directory` 表定义随机化标识 `ahdhsqhf|ProgramFiles64Folder` 并配置 `REBOOT=ReallySuppress` 抑制系统重启提示。
  2. 实质载荷不经标准 `InstallFiles` 释放，而是全部封存于 `Binary` 表的自定义二进制流 `XNPNKL_File` 与 `calc` 中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发 WiX 托管进程外自定义动作加载下游载荷

* **行为序列与强迫交互**：
  1. 在 `InstallExecuteSequence` 末端（序号 `6601`，条件恒为 `(1)`），安装器调度执行 `CustomAction` `XNPNKL`（Type `65`），从 `Binary` 表读取 `XNPNKL_File` 并调用 WiX `SfxCA` 托管进程外宿主入口 `zzzzInvokeManagedCustomActionOutOfProcW`（配套 `CustomAction.config`）。
  2. 借由独立的托管宿主进程执行自定义动作，可绕过仅监控 `msiexec.exe` 直接派生 `cmd.exe` 或 `powershell.exe` 的传统父子进程规则。
  3. 静态分析边界说明：本轮仅对 MSI 结构表、证书链与 `Binary` 流关键字进行离线静态提取，未对 `XNPNKL_File` 内的托管程序集进行脱壳执行；`Latrodectus / Kongtuke` 初始访问驻留行为源自原档案与 MalwareBazaar 归档标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX MSI 表项、签名结构与自定义动作宿主摘要（提取自本地实样 `17014299...msi`，非可执行配置锚点）**：

```text
Container / Builder : OLE2 (d0cf11e0a1b11ae1) | 1,130,496 bytes | WiX Toolset 3.11.2.4516
Property / Dir      : ProductName="Updater Wizard" | Manufacturer="User" | REBOOT=ReallySuppress
                      Directory: ProgramFiles64Folder -> ahdhsqhf|ProgramFiles64Folder | File Rows: 0
Code Signature      : Subject="BELLAP LIMITED" (GB, Serial 698FF388ADB50B88AFB832E76B0A0AD1, No TSA)
                      Issuer="SSL.com Code Signing Intermediate CA RSA R1" (Valid 2023-01-30 .. 2023-12-18)
Binary / Action     : Binary Streams={XNPNKL_File, calc} | Media=#Updater20Wizard.cab
                      CustomAction: XNPNKL (Type 65, Sequence 6601, Condition (1))
                      Managed Host Markers: SfxCA / CustomAction.config / zzzzInvokeManagedCustomActionOutOfProcW
```

* **对抗原理与防御缓解**：
  * **对抗原理**：利用空壳商业实体代码签名（`BELLAP LIMITED`）配合泛化工具名（`Updater Wizard`）降低安全告警，同时将恶意逻辑藏于 `Binary` 表并通过 WiX 进程外托管自定义动作激活，避开常规文件落地与直接脚本派生特征。
  * **防御缓解**：对签名主体与 `Manufacturer=User`、`ProductName` 泛化名称不匹配的 MSI 提高风险权重，核验无时间戳且已过期的历史代码签名；针对 `File` 表为空却在 `InstallExecuteSequence` 末尾无条件调用托管 `CustomAction` 的 WiX MSI 安装包及由安装宿主进程发起的异常内存执行/外联行为实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f/](https://bazaar.abuse.ch/sample/17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f/)（来源池：`live_malwarebazaar`；捕获日期：`2026-03-13`；原始文件名：`info_IR-99661418.msi`）
  * **SHA-256**：`17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f`（原始归档包 SHA-256：`114edf25c509923c425ae5b65beb87da67cf5bfdf6272727a5986a3609262642`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus_(IcedID_Kongtuke)_17014299f399_17014299f399f71d1d6bed136b8c624a366b222166e692522d14e2bba70bb79f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus_(IcedID_Kongtuke)_17014299f399f71d.msi`
