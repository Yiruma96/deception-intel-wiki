# [sample] Windows 2026-03 MuddyWater 滥用微软可信签名 Amy Cherne 合法签发 WiX MSI 实样（2a09bbb3）

* **攻击类型**：其他用户行为诱骗（合法云端代码签名滥用、虚假报错转移注意与 MSI 自定义动作执行 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-03-02 首次捕获（MalwareBazaar 归档；代码签名证书有效期 `2026-02-13` 至 `2026-02-16` UTC+8） · 面向机构邮箱鱼叉投递目标；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **安装包与内部元信息**：WiX Toolset 构建 MSI（实测体积 `1,096,704` 字节；`ProductName`=`coupon.hub.v1`、`Manufacturer`=`alpha_tool27`、`ProductVersion`=`1.0.0`、`ProductCode`=`{7AB872A0-A38B-4169-83BE-DC650DE4F406}`、`UpgradeCode`=`{FD4026F2-76D2-44D6-9E36-19CB2246D122}`）
  * **微软可信代码签名链（Authenticode 核验 `Valid`）**：签名主体 `CN=Amy Cherne, O=Amy Cherne, L=Stone Mountain, S=Georgia, C=US`（序列号 `330006E15E43401DBD9416E20E00000006E15E`，指纹 `551BDF646DF8E9ABE04483882650A8FFAE43CB55`）；签发 CA `Microsoft ID Verified CS EOC CA 02`（链至 `Microsoft ID Verified Code Signing PCA 2021` / `Microsoft Identity Verification Root Certificate Authority 2020`）；时间戳 `Microsoft Public RSA Time Stamping Authority`（`OU=Microsoft Ireland Operations Limited`，CA `Microsoft Public RSA Timestamping CA 2020`）
  * **释放文件与持久化**：安装至 `%LocalAppData%\coupon.hub.v1\`，含 `Viper_controller36.vbs`（`446` B）、`tango_utility84.ps1`（`3,165` B）、`error.vbs`（`128` B）与 1 MiB 填充组件 `Viper_widget65.dat`（`1,048,576` B，对应 `PumpComponent` / `PumpFile`）；自启项 `Software\Microsoft\Windows\CurrentVersion\Run\Romeo60`
  * **恶意家族与关联域名**：归档家族 `MuddyWater (Signed-MSI)`；原档案关联域名 `serialmenot[.]com`（本地 MSI 明文层未检出该域名）
  * **SHA-256**：`2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5`（ZIP 归档 SHA-256：`d3449ca0674141fc6c8f6fb0835876d6b8fcca527e33e9750aeec6db905bf53a`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater_(Signed-MSI)_2a09bbb3d1dd_2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater_(Signed-MSI)_2a09bbb3d1ddb729.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借短效微软可信签名与机构邮箱投递诱导运行

* **行为序列与强迫交互**：
  1. 依据原样本档案记录，攻击者通过被劫持的合作方/机构邮箱向目标投递该 1.07 MB WiX MSI 安装包。
  2. 安装包携带由微软可信签名（Microsoft Trusted Signing）签发的 3 日短效个人代码签名证书（`Amy Cherne`）及有效时间戳，借此降低 Windows SmartScreen 拦截概率并诱导收件人双击安装。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包内部品牌元信息与代码签名主体（提取自本地实样）】**
> * `ProductName` / `Manufacturer`：`"coupon.hub.v1"` / `"alpha_tool27"`
> * 代码签名主体：`"Amy Cherne"`（`CN=Amy Cherne, O=Amy Cherne, L=Stone Mountain, S=Georgia, C=US`）

#### 阶段 2：用户目录静默解压与膨胀组件落地

* **行为序列与强迫交互**：
  1. 用户双击触发 `msiexec.exe` 后，安装包向非系统路径 `%LocalAppData%\coupon.hub.v1\` 释放 `Viper_controller36.vbs`、`tango_utility84.ps1`、`error.vbs` 及 1 MiB 体积填充文件 `Viper_widget65.dat`（`PumpComponent` / `PumpFile`）。
  2. 同步写入当前用户自启注册表项 `Software\Microsoft\Windows\CurrentVersion\Run\Romeo60`，指向释放目录中的 `Viper_controller36.vbs`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双自定义动作分流——假报错转移注意与后台控制器拉起

* **行为序列与强迫交互**：
  1. `InstallExecuteSequence` 在文件释放完成后依次调度两个自定义动作：`RunVbsLauncher`（经 `wscript.exe` 启动 `[INSTALLFOLDER]Viper_controller36.vbs`）与 `ShowError`（经 `wscript.exe` 运行 `error.vbs`）。
  2. `error.vbs` 用于向受害者呈现虚假报错提示，借“文档/安装出错”的正常故障认知转移注意，掩护后台控制脚本执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录安装动作 `ShowError` 通过 `wscript.exe error.vbs` 弹出假报错对话框稳住受害者，但原档案及本地静态表层未披露该对话框的具体提示文字。

#### 阶段 4：后续远控植入与静态边界

* **行为序列与强迫交互**：
  1. 依据原档案情报，后台控制器脚本进一步部署商业 RMM 或 MuddyWater 远控后门建立持久化通道。
  2. 静态分析边界说明：本地实样核验止于 MSI 数据库表项与 PKCS#7 签名链，内嵌 `#data1.cab` 中的 `.vbs`/`.ps1` 逻辑及外联目标需在隔离环境中进一步提取分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX MSI 数据库表结构与微软可信签名链（提取自本地实样 `2a09bbb3...msi`，非可执行摘要）**：

```text
Container       : OLE2 MSI | 1,096,704 B | WiX Toolset
Property        : ProductName="coupon.hub.v1" | Manufacturer="alpha_tool27" | Version=1.0.0
InstallDir      : %LocalAppData%\coupon.hub.v1\
File Table      : Viper_controller36.vbs (446 B) | tango_utility84.ps1 (3,165 B)
                  error.vbs (128 B) | Viper_widget65.dat (1,048,576 B, PumpComponent)
CustomActions   : RunVbsLauncher -> wscript.exe "[INSTALLFOLDER]Viper_controller36.vbs"
                  ShowError      -> wscript.exe error.vbs
Registry Run    : HKCU\...\Run\Romeo60 = wscript.exe "[INSTALLFOLDER]Viper_controller36.vbs"
Authenticode    : Valid | Subject: Amy Cherne (Georgia, US, 2026-02-13..2026-02-16)
                  Issuer : Microsoft ID Verified CS EOC CA 02
                  TSA    : Microsoft Public RSA Time Stamping Authority (Microsoft Ireland)
```

* **对抗原理与防御缓解**：
  * **对抗原理（Initial Access / Execution / Defense Evasion）**：利用云端短效实名代码签名获取系统信誉豁免，搭配 1 MiB `PumpFile` 体积填充与“假报错 + 后台 VBS 启动”分离执行，规避单纯依赖签名白名单与单层静态规则的网关拦截。
  * **防御缓解**：不可仅凭微软可信签名放行安装包，需结合证书主体（个人名义短效证书）与投递语境、安装目录（`%LocalAppData%`）、`CustomAction` 派生 `wscript.exe` 执行用户目录脚本等结构特征联合阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5/](https://bazaar.abuse.ch/sample/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5/)
  * **完整 SHA-256**：`2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5`（ZIP 归档 SHA-256：`d3449ca0674141fc6c8f6fb0835876d6b8fcca527e33e9750aeec6db905bf53a`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MuddyWater_(Signed-MSI)_2a09bbb3d1dd_2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MuddyWater_(Signed-MSI)_2a09bbb3d1ddb729.msi`
  * **关联本地历史归档路径**：[2a09bbb3...msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2a09bbb3d1ddb729/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.msi)；[2a09bbb3...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2a09bbb3d1ddb729ea7591f197b5955453aa3769c6fb98a5ef60c6e4b7df23a5.zip)
