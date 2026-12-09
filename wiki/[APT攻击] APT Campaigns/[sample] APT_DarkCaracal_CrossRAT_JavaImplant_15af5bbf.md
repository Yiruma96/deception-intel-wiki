# [sample] Dark Caracal APT 跨平台 Java 远控木马 CrossRAT（hmar6.jar / 15af5bbf）

* **攻击类型**：APT 跨平台定向间谍攻击 / Java 归档远控植入（诱导安装 JRE + 单一 JAR 跨 Windows/macOS/Linux 监控）
* **活跃时间与地区**：活跃时间与具体目标地区分布未在本样本元数据中披露（由 EFF 与 Lookout 联合揭露的国家级跨平台间谍组织 **Dark Caracal** 行动）；涵盖 Windows、macOS 与 Linux 三类桌面平台；未披露具体感染量与涉案金额。
* **涉事软件与样本**：
  * 恶意家族：`CrossRAT-DarkCaracal`
  * 核心载荷：`CrossRat/hmar6.jar`（Java JAR / ZIP 跨平台归档，`222,543` 字节，无原生 Mach-O 或 PE 签名）
  * 运行依赖前提：诱导受害者下载并安装的 Java 运行环境（JRE）
  * 样本哈希：主载荷 SHA-256 `15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649`；归档包 `CrossRAT.zip` SHA-256 `c8fd376437d51e490a22006af6b08bdae32271f30f4d3049e10090ab6afb3353`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/CrossRAT-DarkCaracal_15af5bbf3c8d_CrossRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/CrossRAT-DarkCaracal_15af5bbf3c8d5e5d.jar`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：环境前提诱导与诱饵接触

* **行为序列与强迫交互**：
  1. 据 EFF 与 Lookout 联合披露的行动概述，攻击者向目标投放恶意载体，并诱骗目标用户下载和安装 Java 运行环境（JRE）。
  2. 诱导目标安装 JRE 的目的在于使目标终端具备直接运行跨平台 `.jar` 归档载荷的环境前提。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：跨平台 JAR 载荷落地与执行

* **行为序列与强迫交互**：
  1. 攻击者将体积仅 `222,543` 字节的跨平台 Java 归档文件 `hmar6.jar` 投递至受害终端。
  2. 目标用户或触发脚本通过 Java 运行时启动该 JAR 文件，由于其本身为标准 Java 字节码归档而非平台原生可执行体，因此天然绕过针对原生 Mach-O 或 PE 文件的代码签名检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多平台环境识别与自启持久化

* **行为序列与强迫交互**：
  1. 据原档案概述记载，单份 `CrossRAT` 载荷运行后可自动识别当前宿主机操作系统（Windows、macOS 或 Linux）。
  2. 木马针对不同系统写入对应的开机自启配置项，例如在 macOS 平台上向 `LaunchAgents` 目录写入持久化启动项，以维持长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：屏幕监控、文件窃取与远控通信

* **行为序列与强迫交互**：
  1. 据原档案概述记载，完成驻留后，`CrossRAT` 开启屏幕抓取与本地文件窃取能力。
  2. 木马同时建立远控指令通道以接收攻击者后续操作指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式与容器实测**：本地落盘实体 `hmar6.jar` 实测体积为 `222,543` 字节，文件头魔数为 `504b030414000808`，确认为标准 ZIP/JAR 归档容器，并非原生 Mach-O 或 PE 可执行文件。
* **跨平台封装对抗**：借助单个 `222.5 KB` 的 JAR 归档统一承载面向 Windows、macOS、Linux 三端的木马逻辑，减少多平台独立编译与签名维护成本，并规避针对原生二进制签名链的静态检测路径。
* **静态分析边界说明**：当前本地元数据检验仅确认了 `hmar6.jar` 的容器头魔数、文件大小与 SHA-256 哈希；由于本地检验未进一步解包 JAR 内部 `.class` 文件、`MANIFEST.MF` 主类及明文常量，上述多平台自启写入、屏幕抓取与远控通道特征系基于 EFF/Lookout 公开披露摘要，具体字节码实现需解包反编译后补充确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增网页全文（本档案基于 Objective-See 本地样本归档与 EFF/Lookout 联合披露摘要整理）。
* **真实下载样本**：
  * 主载荷 SHA-256：`15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649`（`CrossRat/hmar6.jar`）
  * 归档包 SHA-256：`c8fd376437d51e490a22006af6b08bdae32271f30f4d3049e10090ab6afb3353`（`CrossRAT.zip`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/CrossRAT-DarkCaracal_15af5bbf3c8d_CrossRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/CrossRAT-DarkCaracal_15af5bbf3c8d5e5d.jar`（另存解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/15af5bbf3c8d5e5d/hmar6.jar`）
