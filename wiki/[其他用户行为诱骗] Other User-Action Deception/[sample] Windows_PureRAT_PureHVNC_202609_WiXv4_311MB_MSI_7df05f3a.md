# [sample] Windows 2026-09 PureRAT / PureHVNC 3.11 MB WiX v4 MSI 加载器实样（LWXTSWIR.msi · 7df05f3a）

* **攻击类型**：其他用户行为诱骗（WiX v4 安装包载体投递与隐蔽虚拟桌面远控加载 · Execution / Defense Evasion）
* **活跃时间与地区**：2026-09-01 首次捕获（MalwareBazaar 归档） · 面向企业后台及网银办公 Windows 终端；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **安装包与内部元信息**：原始交付文件名 `LWXTSWIR.msi`（OLE2 复合文档，实测体积 `3,190,784` 字节，`WiX Toolset (4.0.0.0)` 构建，无 Authenticode 数字签名）；`Property` 表填报 `ProductName`=`Asyndeton`、`Manufacturer`=`Software Isotron`、`ProductVersion`=`5.1.1.0`、`ProductCode`=`{CE8C791F-5657-43EF-8E75-7E2603B64573}`、`Feature`=`CivilianFeature`
  * **释放目录与内嵌组件**：安装路径 `%LocalAppData%\Backroom\`；`File` 表声明 `8` 个组件，含主启动目标 `PortPo.exe`（`1,142,832` B，自定义动作 `LaunchFile` 触发）、`RnRSDu.dll`（`821,760` B）、`kernellink.sys`（`1,672,714` B）、`fiber.rc`（`21,134` B）及 4 个 VC++/UCRT 运行库；MSI 明文表层未含 URL 或 C2
  * **恶意家族**：归档家族 `PureRAT / PureHVNC`
  * **SHA-256**：`7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff`（ZIP 归档 SHA-256：`0282a2041a90ec1876b7c843cb07264a7b60c26bd1bc03d20b1550097fa536e9`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT_PureHVNC_7df05f3aec6a_7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT_PureHVNC_7df05f3aec6abeac.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MSI 安装包投递与运行触发

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者经钓鱼链接、伪造更新或命令行诱骗等渠道投递随机命名的 `LWXTSWIR.msi`，诱使目标用户双击交由系统 `msiexec.exe` 解析运行。
  2. 安装器刻意将体量控制在 3.19 MB，并采用 `WiX Toolset v4.0` 打包及常规英文产品元信息以规避迷你加载器体积启发式规则。
* **真实诱骗原话 / 界面文案**：

> **【MSI 交付文件名与内部元数据（提取自本地实样）】**
> * `"LWXTSWIR.msi"` / `ProductName`: `"Asyndeton"` / `Manufacturer`: `"Software Isotron"`
> * `SummaryInfo Comments`：`"This installer database contains the logic and data required to install Asyndeton."`（英语：“此安装程序数据库包含安装 Asyndeton 所需的逻辑和数据。”）

#### 阶段 2：`LocalAppData` 释放组件套件并激活自定义动作

* **行为序列与强迫交互**：
  1. 安装序列向用户目录 `%LocalAppData%\Backroom\` 释放 `PortPo.exe`、`RnRSDu.dll`、`kernellink.sys`、`fiber.rc` 及运行库组件。
  2. 在 `InstallFinalize`（序号 `6600`）之后立即触发自定义动作 `LaunchFile`（序号 `6601`），直接拉起落盘的 `PortPo.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`PureHVNC` 隐藏桌面会话接管与分析边界

* **行为序列与强迫交互**：
  1. 依据原档案情报，`PortPo.exe` 等内嵌组件用于部署商业化 `PureHVNC` / `PureRAT`，通过隐藏桌面在受害者无感知状态下直接操作其已登录 Chrome/Edge 会话中的企业后台或网银页面，绕过异地登录风控与 MFA。
  2. 静态分析边界说明：本篇基于本地 MSI 数据库表结构静态核验，内嵌 CAB 中的二进制组件解包及实际 `CreateDesktop` 行为需在隔离沙箱动态执行确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **WiX v4 MSI 表项与执行序列锚点（核验自本地实样 `7df05f3a...msi`，非可执行摘要）**：

```text
Container       : OLE2 MSI | 3,190,784 B | WiX Toolset (4.0.0.0) | NotSigned
Property        : ProductName="Asyndeton" | Manufacturer="Software Isotron" | Version=5.1.1.0
Directory       : %LocalAppData%\Backroom\
File Table (8)  : PortPo.exe (1,142,832 B) | RnRSDu.dll (821,760 B) | kernellink.sys (1,672,714 B)
                  fiber.rc (21,134 B) | msvcp100.dll | msvcp_win.dll | msvcr100.dll | ucrtbase.dll
CustomAction    : LaunchFile (Seq 6601, post-InstallFinalize) -> PortPo.exe
```

* **对抗原理与防御缓解**：
  * **对抗原理（Execution / Defense Evasion）**：使用现代 WiX v4 复合容器封装多文件（EXE + DLL + 运行库）将载荷体量扩充至 3.19 MB，避免直接暴露单文件 PE 与命令行下载特征。
  * **防御缓解**：拦截来源不明的未签名 WiX v4 `.msi` 向 `%LocalAppData%` 释放可执行组件并紧随 `InstallFinalize` 启动子进程；在行为侧重点监控非系统辅助程序创建隐藏桌面及克隆用户浏览器配置目录的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff/](https://bazaar.abuse.ch/sample/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff/)
  * **完整 SHA-256**：`7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff`（ZIP 归档 SHA-256：`0282a2041a90ec1876b7c843cb07264a7b60c26bd1bc03d20b1550097fa536e9`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT_PureHVNC_7df05f3aec6a_7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT_PureHVNC_7df05f3aec6abeac.msi`
  * **关联本地历史归档路径**：[7df05f3a...msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7df05f3aec6abeac/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.msi)；[7df05f3a...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7df05f3aec6abeac060a5874c8ca9d29addef49f6344c81d12feb40bfa7bedff.zip)
