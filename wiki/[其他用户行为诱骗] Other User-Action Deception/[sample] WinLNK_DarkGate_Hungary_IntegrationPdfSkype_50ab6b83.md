# [sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（2024-11-19 技术集成文档诱饵 Integration.pdf www.skype.com.lnk：PDF Viewer 伪装与 AutoIt 加载链实样）

* **攻击类型**：其他用户行为诱骗（双扩展名技术文档 LNK 伪装与 AutoIt 多阶段加载 · Initial Access / Execution） · 借协作通讯场景技术文档主题及 `PDF Viewer` 描述诱导点击，在隐藏终端中下载展示诱饵 PDF 并解压启动 AutoIt 脚本载荷
* **活跃时间与地区**：2024-11-19 首次捕获（MalwareBazaar 归档） · 原档案标注针对匈牙利（`HUN`）企业 IT 集成人员，而本地样本解码脚本注释实际标有 `# PORTUGAL`、`# PORTUGAL FRANCE` 与 `# PORTUGAL BRABUS` 行动标签；具体感染规模与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵载体与 ShellLink 结构**：原始交付文件名 `Integration.pdf www.skype.com.lnk`（Windows 快捷方式，体积 `14,931` 字节；`ShowCommand=7` 最小化非激活窗口、`IconIndex=0`、描述字段 `NameString` 伪装为 `PDF Viewer`、图标路径设为 `.\Document.pdf`、工作目录 `C:\Users\User\Desktop`）
  * **恶意家族与标签**：`DarkGate`（MalwareBazaar 情报归档；实测加载链采用 `AutoIt3.exe` + `script.a3x` 经典形态）
  * **实测远端分发端点（已去活）**：`hxxp://2[.]58[.]56[.]243/vmapi[.]pdf`（诱饵 PDF）与 `hxxp://2[.]58[.]56[.]243/kghtyed[.]zip`（二阶段载荷压缩包）（注：原档案曾记载关联 `154.216.16.83`，经本地字节解码核验，当前样本实际硬编码指向 `2[.]58[.]56[.]243`）
  * **构建机环境痕迹**：ShellLink 追踪块记录主机名 `desktop-voi6bsn` 与 SID `S-1-5-21-77993951-3691879315-3118939856-1001`
  * **SHA-256**：`50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711`（原始加密归档 ZIP SHA-256：`448a02fb291905ccb5365fefdfbfe73e53679e8c60639b48b451e234e691a65a`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_50ab6b830ae0_50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_50ab6b830ae08cd9.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：IM 协作技术文档双扩展投递与 `PDF Viewer` 描述伪装

* **行为序列与强迫交互**：
  1. 攻击者依托企业协作沟通主题投递伪装为技术集成规范的快捷方式 `Integration.pdf www.skype.com.lnk`，文件体量膨胀至 `14.9 KB`，并在 ShellLink 内部填入 `PDF Viewer` 描述与 `.\Document.pdf` 图标路径掩盖 `.lnk` 实质。
  2. 受害者双击快捷方式后，`ShowCommand=7` 与隐藏参数防止前置黑框暴露。
* **真实诱骗原话 / 界面文案**：

> **【ShellLink 快捷方式属性伪装字段（二进制实体实测）】**
> * `"PDF Viewer"`（英语，快捷方式描述文本：“PDF 阅读器”）
> * `".\Document.pdf"`（英语，快捷方式图标引用路径：“当前目录 Document.pdf”）

#### 阶段 2：隐藏窗口解码脚本拉取并展示诱饵 PDF

* **行为序列与强迫交互**：
  1. 快捷方式调用 `cmd.exe` 拉起隐藏窗口 PowerShell，解码内联 Base64 字符串得到 `519` 字节引导脚本（顶部附有 `# PORTUGAL`、`# PORTUGAL FRANCE`、`# PORTUGAL BRABUS` 标识注释）。
  2. 脚本首先从 `hxxp://2[.]58[.]56[.]243/vmapi[.]pdf` 下载诱饵 PDF 至 `%APPDATA%` 并立即调用系统关联程序打开展示，借正常文档预览麻痹研发或 IT 人员。
* **真实诱骗原话 / 界面文案**：原文未披露 `vmapi.pdf` 内文具体展示文案。

#### 阶段 3：压缩包解压并启动 AutoIt 解释器执行远控载荷

* **行为序列与强迫交互**：
  1. 在展示诱饵 PDF 的同时，脚本从同一主机拉取 `kghtyed[.]zip` 压缩包至 `%APPDATA%`，调用 `.NET ZipFile` 接口原地解包。
  2. 随后脚本静默拉起随包释放的合法 `AutoIt3.exe` 解释器加载编译脚本 `script.a3x`，触发下游 `DarkGate` 风格凭据窃密与远程控制植入；因远端压缩包未随本地单 `.lnk` 落盘，静态分析边界覆盖至 AutoIt 加载启动指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行，未包含假登录窗或密码输入框）。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 结构与解码脚本行动特征锚点**：
  * 样本为 `14,931` 字节膨胀 `.lnk`，内部 Base64 解码明文直接暴露活动标签、诱饵 PDF 与 AutoIt 加载架构：
```text
ShellLink 头部指标: ShowCommand=7 (SW_SHOWMINNOACTIVE) | NameString="PDF Viewer" | IconLocation=".\Document.pdf"
解码脚本注释标签 (519 B): # PORTUGAL / # PORTUGAL FRANCE / # PORTUGAL BRABUS
远端分发端点 (已去活): hxxp://2[.]58[.]56[.]243/vmapi[.]pdf (诱饵) | /kghtyed[.]zip -> AutoIt3.exe + script.a3x
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过 `PDF Viewer` 描述伪装与同步打开远端真实 PDF 建立视觉可信度，并以 Base64 内联引导代码结合白利用 `AutoIt3.exe` 解释 `.a3x` 字节码绕过原生 PE 静态查杀。
  * **防御缓解措施**：拦截由 `.lnk` 触发的隐藏窗口 `powershell.exe` 对裸 IP HTTP 文件下载；对 `%APPDATA%` 等用户可写目录释放并执行 `AutoIt3.exe` 加载 `.a3x` 的组合行为实施实时阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本档案与本地归档实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711`）：[https://bazaar.abuse.ch/sample/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711/](https://bazaar.abuse.ch/sample/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_50ab6b830ae0_50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_50ab6b830ae08cd9.lnk`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\50ab6b830ae08cd9\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip`（解压密码 `infected`）
