# [sample] Windows_202612_RemcosRAT_GermanRFQ_WiX7_Lua51_SelfUninstall_MSI_2e7c9d09（2026-12-04 德企询价单 WiX 7.0 MSI：Lua51 侧载与自我卸载清痕实样）

* **攻击类型**：其他用户行为诱骗 · 商业询价单主题 MSI 安装包投递与自定义动作（CustomAction）静默侧载毁迹（Execution / Defense Evasion）
* **活跃时间与地区**：2026-12-04 首次捕获（MalwareBazaar 归档，标签 `msi, RemcosRAT`） · 针对德语区企业采购场景的 Windows 终端（诱饵文件名面向德国机械制造企业）；实际感染规模与涉案金额未披露
* **涉事软件与样本**：
  * **原始交付文件名与体积**：`Walter Maschinenbau GmbH - Preisanfrage und Mengenliste - 21000053.MSI`（Windows OLE 复合文档 / WiX Toolset 7.0.0.0 安装包，魔数 `0xd0cf11e0a1b11ae1`，体积 `1,085,440` 字节）
  * **恶意家族标注**：`RemcosRAT` / `RemcosRAT-WiX-MSI`（注：家族归属与德企询价单文件源自原档案与 MalwareBazaar 标签；静态边界未解压 CAB 内层二进制）
  * **MSI 元数据与释放组件**：`ProductName = AZUKAY`、`ARPSYSTEMCOMPONENT`（隐藏“应用和功能”卸载项）、`ProductCode = {BD2D6F04-89A7-4A7F-832D-EBEB39427D49}`、`UpgradeCode = {A9BB4BAA-E7B4-47E1-B5C5-13EC0490A1AB}`；安装目录 `[INSTALLFOLDER]` 映射至个人文档下的 `hNdwXSZzkS`，包含文件组件 `hNdwXSZzkS.exe`、`SkzZSXwdNh`（`ScriptFile`）及 `lua51.dll`；自定义动作 `CreateYakuzaFile`、`RunApp`、`SelfUninstall`；无 UI 密码框或外链明文 URL
  * **样本 SHA-256**：`2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f`（加密归档 ZIP SHA-256：`ea3d927baff16ae6d94946bb0cc092f7278f33baac8ae8ffc1831dc43ffc2eb3`，体积 `1,059,504` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-WiX-MSI_2e7c9d094310_2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-WiX-MSI_2e7c9d094310e14d.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：德企采购询价单伪装与受信任安装器触发

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将 MSI 安装包命名为 `Walter Maschinenbau GmbH - Preisanfrage und Mengenliste - 21000053.MSI`，冒充德国机械制造企业的报价询价与数量清单诱导采购或商务人员双击打开。
  2. 用户双击后由系统受信任安装引擎 `msiexec.exe` 直接加载解析；静态核验确认该包元数据不含交互式表单或密码输入框。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Walter Maschinenbau GmbH - Preisanfrage und Mengenliste - 21000053.MSI"`（德语：“Walter 机械制造有限公司 - 询价单与数量清单 - 21000053.MSI”）

#### 阶段 2：隐藏系统安装列表与个人文档目录释放 `Lua51` 侧载组

* **行为序列与强迫交互**：
  1. 安装包内配置 `ARPSYSTEMCOMPONENT` 属性（`ProductName = AZUKAY`），使安装记录不在 Windows“应用和功能”列表中显示。
  2. 通过内嵌 `#cab1.cab` 向用户个人文档目录（`PersonalFolder\hNdwXSZzkS`）释放随机命名的可执行程序 `hNdwXSZzkS.exe`、脚本负载 `SkzZSXwdNh`（`ScriptFile`）以及 `lua51.dll`，并在条件满足时通过 `CreateYakuzaFile` 动作写入随机噪声 `.mui` 文件以混淆文件指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：CustomAction 拉起载荷并执行静默自我卸载清痕

* **行为序列与强迫交互**：
  1. `RunApp` 自定义动作调用释放出的宿主程序 `hNdwXSZzkS.EXE` 加载运行脚本文件 `[#ScriptFile]`（借助 `lua51.dll` 解析后续载荷；依据原档案与 MalwareBazaar 标签用于部署 `RemcosRAT`）。
  2. 在载荷启动后，安装序列随即触发 `SelfUninstall` 自定义动作，以静默无重启方式卸载当前 `[ProductCode]`，抹除 Windows Installer 安装注册记录以规避事后审计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX 7.0 MSI 表结构与自定义动作锚点（提取自本地实样 `2e7c9d09...msi`，非可执行摘要）**：
  * 实测 `1,085,440` 字节 OLE 复合文档中包含如下静态表定义摘要：

```text
Builder       : WiX Toolset (7.0.0.0)
Property      : ProductName=AZUKAY | ARPSYSTEMCOMPONENT | ProductCode={BD2D6F04-89A7-4A7F-832D-EBEB39427D49}
Directory     : PersonalFolder -> hNdwXSZzkS (INSTALLFOLDER)
File Table    : hNdwXSZzkS.exe | SkzZSXwdNh (ScriptFile) | lua51.dll
CustomAction  :
  - CreateYakuzaFile : 条件写入随机内容至 hNdwXSZzkS.mui
  - RunApp           : "[INSTALLFOLDER]hNdwXSZzkS.EXE" "[#ScriptFile]"
  - SelfUninstall    : 静默卸载当前 [ProductCode] 清除安装痕迹
```

* **静态对抗机制与防御要点**：
  * **对抗原理（Execution / Defense Evasion）**：借助合法签名系统引擎 `msiexec.exe` 托管执行流程，通过 `ARPSYSTEMCOMPONENT` 隐藏安装条目、利用 `lua51.dll` 侧载脚本脱离裸 PE 启发式特征，并在执行后即刻静默卸载自身消除安装包残留。
  * **防御缓解措施**：网关与终端应在安装前静态解析 MSI 数据库的 `Property` 与 `CustomAction` 表，重点标记同时具备 `ARPSYSTEMCOMPONENT`、向用户文档目录写随机 EXE/DLL 并包含自卸载命令的安装包；运行时阻断 `msiexec.exe` 在非系统程序目录释放脚本宿主或派生异常子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f/](https://bazaar.abuse.ch/sample/2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f/)
  * **完整 SHA-256**：`2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f`（`1,085,440` 字节；加密归档 ZIP SHA-256：`ea3d927baff16ae6d94946bb0cc092f7278f33baac8ae8ffc1831dc43ffc2eb3`，体积 `1,059,504` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-WiX-MSI_2e7c9d094310_2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-WiX-MSI_2e7c9d094310e14d.msi`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7c9d094310e14d\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.msi`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7c9d094310e14d\2e7c9d094310e14df92a78251b5f1b6adac0ccb6831ef94dfc2a9acd06c8e42f.zip`
