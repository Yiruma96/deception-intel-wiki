# [sample] Windows 2025-09 Latrodectus 伪装 Adobe 安装包 3009_.msi（SSL.com EV 签名与 Intel igfxSDK.exe 侧载 wtsapi32.dll 实样 · dd62428e）

* **攻击类型**：其他用户行为诱骗（伪装知名软件安装包投递、扩展验证代码签名滥用与合法程序 DLL 侧载 · Initial Access / Execution / Defense Evasion） · 借看似正常软件安装包 `3009_.msi` 诱导下载并双击运行，同时利用企业实体 EV 代码签名绕过系统信誉拦截，通过重命名合法 Intel 二进制为 `igfx.exe` 侧载恶意 `wtsapi32.dll` 并写入伪装微软网盘的自启注册表项
* **活跃时间与地区**：2025-09-30（MalwareBazaar 归档首次捕获时间；MSI PKCS#7 RFC 3161 签名时间戳为 `2025-09-30 14:56:50+00:00`） · 面向 Windows 企业终端与办公用户；原档案未披露具体受害国家、感染数量与涉案金额
* **涉事软件与样本**：
  * **伪装安装包载体**：`3009_.msi`（Windows Installer OLE2 复合文档，实测体积 `2,257,920` 字节，由 `Advanced Installer` 构建，`SummaryInformation` 与 `Property` 表填报 `ProductName=adobe conceptor`、`Manufacturer=INCOMMMON`、`ProductVersion=1.4`、`ProductCode={AF6ED204-B63E-4AE5-B48E-77A2D496E580}`、`UpgradeCode={1807C2F9-24D7-4E90-8D0A-4622EF2F1891}`、`RevisionNumber={3CF535B4-1CA7-407B-A492-BD1437931418}`、`ARPCONTACT=betas`、`LIMITUI=1`、`REBOOT=ReallySuppress`）
  * **恶意家族**：`Latrodectus` / `Latrodectus-IgfxSideload-MSI`（`IcedID` 继任初始访问加载器）
  * **代码签名证书链（提取自 MSI `\x05DigitalSignature` 流及内置 `wtsapi32.dll`）**：签名主体 `Tietotekniikkapalvelu Risto Kaukua Oy`（芬兰 `FI`，Saarenkylä / Lappi，注册号 `0983913-6`，Private Organization，序列号 `0x3b3a78f49ad75cc43846f465e30b67f1`，有效期 `2025-04-14 08:41:51Z` 至 `2026-04-14 08:41:51Z`）；签发机构 `SSL.com EV Code Signing Intermediate CA RSA R3`（根证书 `SSL.com EV Root Certification Authority RSA R2`）；RFC 3161 时间戳机构 `SSL.com Timestamping Unit 2024 E1` / `SSL.com Timestamping Issuing RSA CA R1`
  * **内嵌机柜 `disk1.cab` 释放组件**：合法 Intel 宿主可执行文件 `igfxSDK.exe`（安装落地重命名为 `%AppData%\instance\igfx.exe`，`996,656` 字节，SHA-256 `b7f8750851e70ec755343d322d7d81ea0fc1b12d4a1ab6a60e7c8605df4cd6a5`，携带 `Intel Corporation` / `Sectigo Public Code Signing CA R36` 有效签名）、恶意侧载 DLL `wtsapi32.dll`（`2,010,696` 字节，SHA-256 `421e1bf0e5f09c53356f09e7a609228743526e8ba30998b68ab693c0a30a1070`，同持 `Tietotekniikkapalvelu Risto Kaukua Oy` EV 签名）、合法微软系统库 `version.dll`（`32,584` 字节，SHA-256 `af45a728552ccfdcd9435c40ace60a9354d7c1b52abf507a2f1cb371dada4fde`，`Microsoft Windows Production PCA 2011` 签名）
  * **持久化注册表项**：`SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 键下写入伪装微软网盘的值项 `onedrive` = `[AppDataFolder]instance\igfx.exe`
  * **SHA-256**：`dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701`（加密归档包 ZIP SHA-256：`0047518d13ab3e326a1f839fbc2ad759b79e3d5e0bdc0568186f381fea43d660`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-IgfxSideload-MSI_dd62428e9979_dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-IgfxSideload-MSI_dd62428e997903e9.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借伪造 Adobe 产品标识与 EV 代码签名投递安装包

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者通过版权投诉邮件或云存储链接等社工场景诱导企业用户下载并打开名为 `3009_.msi` 的 Windows 安装包（2,257,920 字节）。
  2. 安装包将产品名称设置为 `adobe conceptor` 以蹭取 Adobe 品牌信任，同时在 `\x05DigitalSignature` 流携带 `SSL.com EV Code Signing Intermediate CA RSA R3` 签发给芬兰企业 `Tietotekniikkapalvelu Risto Kaukua Oy` 的扩展验证（EV）代码签名与 RFC 3161 时间戳（`2025-09-30 14:56:50+00:00`），借高信誉证书降低 Windows SmartScreen 拦截概率（尽管 `Manufacturer` 字段实际写为 `INCOMMMON`）。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包交付文件名、属性表品牌标识与代码签名主体（静态提取自本地实样）】**
> * 原始交付文件名：`"3009_.msi"`
> * 安装包内部产品名称与厂商属性：`"adobe conceptor"` / `"INCOMMMON"`
> * 扩展验证代码签名主体名称：`"Tietotekniikkapalvelu Risto Kaukua Oy"`

#### 阶段 2：最小化交互界面安装并向用户目录释放白加黑文件组

* **行为序列与强迫交互**：
  1. 用户双击运行 `3009_.msi` 后，安装包预设 `LIMITUI=1` 与 `REBOOT=ReallySuppress` 以精简安装界面并抑制重启提示，直接将内嵌机柜 `disk1.cab` 中的三份文件释放至非系统路径 `%AppData%\instance\`。
  2. 根据 `!File` 与 `!Directory` 表映射，合法 Intel 签名程序 `igfxSDK.exe`（996,656 字节）被重命名落地为 `igfx.exe`，与恶意 `wtsapi32.dll`（2,010,696 字节）及微软正版 `version.dll`（32,584 字节）同置于 `[AppDataFolder]instance\` 目录。
* **真实诱骗原话 / 界面文案**：

> **【MSI 精简向导默认进度提示模板（提取自本地实样字符串池）】**
> * `"Please wait while Windows configures [ProductName]"`（英语：“请等待 Windows 配置 [ProductName]”，运行期解析为 `adobe conceptor`）

#### 阶段 3：写入伪装 `onedrive` 启动项并触发 `igfx.exe` DLL 侧载

* **行为序列与强迫交互**：
  1. 安装过程中，`!Registry` 表向当前配置项 `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` 写入名为 `onedrive` 的自启键值，指向 `[AppDataFolder]instance\igfx.exe`，企图在注册表自启清单中伪装成微软 OneDrive 同步客户端。
  2. 随后 `AI_LaunchApp` / `RUNAPPLICATION` 动作直接启动 `%AppData%\instance\igfx.exe`（Intel 原版签名程序），利用 Windows 动态库搜索顺序优先加载同目录下的恶意 `wtsapi32.dll`（该恶意 DLL 亦携带与外层 MSI 一致的 EV 代码签名）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的附加对话框话术（`onedrive` 为写入注册表项的后台伪装名称）。

#### 阶段 4：`Latrodectus` 初始访问驻留与静态分析边界说明

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 家族标签（`Latrodectus`），`wtsapi32.dll` 作为恶意代理导出 `WTS*` 函数接口并在内存中加载 `Latrodectus` 核心木马逻辑，用于建立初始访问与后续企业内网渗透通道。
  2. 静态分析边界说明：原档案提及的 `GetDomainControllerName` 经本地实样核验位于 Advanced Installer 自带公共辅助库 `Binary.aicustact.dll`（在同批 4 例 Advanced Installer 样本中均原样存在），并非直接出自 `wtsapi32.dll`；而 `wtsapi32.dll` 的具体内存载荷解码与外联 C2 通信需在隔离沙箱中动态执行或进一步反汇编分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2/MSI 表项、CAB 文件映射与双层 EV 签名结构（提取自本地实样 `dd62428e...msi`）**：
  * 安装包同时将外层 `.msi` 容器与内层恶意侧载 DLL `wtsapi32.dll` 均用同一个第三方企业 EV 证书签署，形成“受信任 MSI + 合法 Intel 白文件 + EV 签名恶意侧载库”三层信任掩护（以下仅展示静态提取结构锚点）：
```text
Container/Builder : OLE2 (d0cf11e0a1b11ae1) | 2,257,920 bytes | Advanced Installer
SummaryInfo / Prop: ProductName="adobe conceptor" | Manufacturer="INCOMMMON" | Version=1.4
                    ProductCode={AF6ED204-B63E-4AE5-B48E-77A2D496E580} | LIMITUI=1 | REBOOT=ReallySuppress
Directory / File  : [AppDataFolder]instance\
                    ├─ igfx.exe     (source: igfxSDK.exe, 996,656 B, Intel/Sectigo signed)
                    ├─ wtsapi32.dll (2,010,696 B, malicious proxy DLL, SSL.com EV signed)
                    └─ version.dll  (32,584 B, Microsoft Windows Production PCA 2011 signed)
Registry Persist  : SOFTWARE\Microsoft\Windows\CurrentVersion\Run\onedrive = [AppDataFolder]instance\igfx.exe
EV Code Signature : Subject = Tietotekniikkapalvelu Risto Kaukua Oy (FI, Serial 0983913-6)
                    Issuer  = SSL.com EV Code Signing Intermediate CA RSA R3
                    Valid   = 2025-04-14T08:41:51Z .. 2026-04-14T08:41:51Z
                    TSA     = 2025-09-30T14:56:50Z (SSL.com Timestamping Unit 2024 E1)
```
* **对抗原理与防御缓解**：
  * **对抗原理**：将合法软件品牌的安装表象（`adobe conceptor`）、被盗用或滥用的真实 EV 代码签名（绕过信誉网关）以及白文件侧载（Intel `igfxSDK.exe` 落地至 `%AppData%\instance\igfx.exe` 加载同目录 `wtsapi32.dll`）与伪装系统软件名 `onedrive` 自启项组合，规避基于签名信誉和单一静态特征的传统拦截。
  * **防御缓解**：不应仅因安装包或 DLL 持有有效 EV 代码签名而豁免行为审计；针对将 `ProductName` 填为知名厂商关键字（如 `adobe`）却与签名主体完全无关、将合法系统/驱动工具副本释放在 `%AppData%` 目录并与未受微软/原厂签名的同名系统 DLL（如 `wtsapi32.dll`）并列、以及向 `Run` 键写入指向 `%AppData%` 的 `onedrive` 等高仿名称应实施拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701/](https://bazaar.abuse.ch/sample/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701/)（来源池：`live_malwarebazaar`；原始文件名 `3009_.msi`；捕获日期 `2025-09-30`；家族标签：`Latrodectus`）
  * **SHA-256**：`dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701`（原始加密归档 ZIP SHA-256：`0047518d13ab3e326a1f839fbc2ad759b79e3d5e0bdc0568186f381fea43d660`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Latrodectus-IgfxSideload-MSI_dd62428e9979_dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Latrodectus-IgfxSideload-MSI_dd62428e997903e9.msi`
  * **关联本地历史归档路径**：[dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dd62428e997903e9/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.msi)；[dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dd62428e997903e9d2b8e8319fe3a7a57d4e87599d46894b1f9f6f31f7872701.zip)
