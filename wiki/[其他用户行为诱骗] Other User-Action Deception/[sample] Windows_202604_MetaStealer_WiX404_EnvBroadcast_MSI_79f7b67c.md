# [sample] Windows 2026-04 MetaStealer WiX 4.0.4 安装包实样（内嵌 CAB 流与系统环境广播组件伪装 · 79f7b67c）

* **攻击类型**：其他用户行为诱骗（伪装厂商属性的标准 WiX 安装包投递与内嵌窃密载荷部署 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-04-24（MalwareBazaar 归档首次捕获） · 面向 Windows 桌面端用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `inst24.msi`（OLE2 MSI 安装包，体积 `1,552,384` 字节，`WiX Toolset (4.0.4.0)` 构建，含 1 个内嵌 `MSCF` CAB 压缩流） · 安装包属性元数据：`Manufacturer=Microsoft`（伪造厂商属性）、`ProductVersion=1.0.0.0`、`ProductCode={D14C4CAF-5F04-43F2-B199-F9DBC9FA2449}`、`UpgradeCode={F9E8D7C6-B5A4-3210-FEDC-BA9876543210}` · 内置标准 WiX 组件：`utilca.dll`（携带 `WiX Toolset (.NET Foundation)` / DigiCert 签名链及参考地址 `hxxps://wixtoolset[.]org/`）、`WixBroadcastSettingChange`、`WixBroadcastEnvironmentChange`、`WixCheckRebootRequired` · 情报归属家族：`MetaStealer`（MalwareBazaar 标签：`metastealer, msi`） · 样本 SHA-256：`79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b`（原始加密归档 ZIP SHA-256：`9aa9fb930f4de354ba0a606eb79129c0e368cb2613b6fba950ae7f733a375cb2`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer-WiX4-MSI_79f7b67ce8b3_79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer-WiX4-MSI_79f7b67ce8b39070.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒厂商属性的通用 MSI 安装包分发

* **行为序列与强迫交互**：
  1. 攻击者通过假软件下载站或钓鱼投递渠道分发命名为 `inst24.msi` 的安装程序，在 MSI 属性表中将厂商字段伪填为 `Microsoft`，以提升安装过程中的表面可信度。
* **真实诱骗原话 / 界面文案**：

> **【MSI 属性表伪装厂商标识（提取自本地实样）】**
> * `Manufacturer=Microsoft`（安装包属性表内伪造的厂商字段）

#### 阶段 2：借标准 WiX 4 安装序列释放内嵌载荷

* **行为序列与强迫交互**：
  1. 用户双击运行 `inst24.msi` 后，Windows Installer（`msiexec.exe`）启动标准 `InstallExecuteSequence` 流程，并从包内 `MSCF` CAB 流中解压投放被包裹的二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用 WiX 系统环境广播组件混入正常安装特征

* **行为序列与强迫交互**：
  1. 安装流程集成标准 `WiX Toolset (4.0.4.0)` 工具库 `utilca.dll` 中的 `WixBroadcastSettingChange`、`WixBroadcastEnvironmentChange` 与 `WixCheckRebootRequired` 动作，使安装行为与常规商业 MSI 软件高度相似，降低基于安装器行为画像的检测灵敏度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密体落地与静态分析边界说明

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报归属（`MetaStealer`），释放载荷用于搜集浏览器保存凭据、会话 Cookie 与钱包数据并外传。
  2. 静态分析边界说明：已于容器层核验 `1,552,384` 字节 OLE2 结构、属性表字段、WiX 组件与 `MSCF` CAB 流存在性；样本不含任何自定义密码输入 UI，CAB 内部载荷在未解包状态下属静态不透明范围，具体窃密逻辑需在解包后结合动态执行链路进一步验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX Toolset 标准包装与合法组件混杂架构原理（提取自本地实样 `79f7b67c...msi`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本使用主流开源安装框架 `WiX Toolset 4.0.4.0` 打包，将载荷封装于内嵌 `MSCF` CAB 流中，并保留合法 `.NET Foundation` / DigiCert 签名的 `utilca.dll` 及系统环境广播动作，同时在属性表中填入 `Microsoft` 厂商名进行身份伪装，以此规避单文件静态特征查杀。
* **防御缓解措施**：
  * 校验 MSI 安装包自身的整体数字签名有效性而非仅信任属性表 `Manufacturer` 字段或内置第三方工具库签名；重点监控 `msiexec.exe` 从非可信来源 MSI 释放未签名可执行文件及随后访问浏览器凭据存储目录的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b`）：[https://bazaar.abuse.ch/sample/79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b/](https://bazaar.abuse.ch/sample/79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b/)
  * 样本与归档校验：解包实样 SHA-256 `79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b`（`1,552,384` 字节）；原始加密归档 ZIP SHA-256 `9aa9fb930f4de354ba0a606eb79129c0e368cb2613b6fba950ae7f733a375cb2`（`457,771` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/MetaStealer-WiX4-MSI_79f7b67ce8b3_79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/MetaStealer-WiX4-MSI_79f7b67ce8b39070.msi`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\79f7b67ce8b39070\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.msi`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\79f7b67ce8b39070\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip`
