# [sample] AgentTesla 工业图纸双扩展名 ISO 映像样本（AC4265_crusher_parts.dwg.iso · .DWG.EXE 伪装 · bdb4c3dc）

* **攻击类型**：其他用户行为诱骗（光盘映像容器绕过来源标记与双扩展名可执行体伪装 · 初始访问 / 执行 / 防御规避） · 针对制造业与工程询价场景，以 `.iso` 光盘映像封装命名伪装为 AutoCAD 工程图纸的双扩展名恶意程序 `AC4265 CRUSHER PARTS.DWG.EXE`，借助系统默认隐藏已知扩展名及 ISO 挂载剥离 Mark-of-the-Web（MotW）机制诱导双击执行
* **活跃时间与地区**：2026-10-28 首次捕获（MalwareBazaar 归档，标签 `AgentTesla`） · 面向制造业与重工采购工程师群体；原始档案未披露具体受害国家、感染数量或涉案金额
* **涉事软件与样本**：
  * **磁盘映像载体**：原档案记录交付文件名 `AC4265_crusher_parts.dwg.iso`（未加密 ISO-9660 光盘映像，体积 `2,254,848` 字节，约 `2.25 MB`，主卷标 `AC4265 crusher parts.dwg`）
  * **映像内嵌载荷**：`AC4265 CRUSHER PARTS.DWG.EXE`（PE 可执行文件，体积 `2,191,604` 字节，内层 PE SHA-256 `6772c041440cf1f4fb5e6590bfd3e5902a6080aa46e4131277f22f33ca702e32`；含 `.NET` 自包含元数据 `peridot.exe` / `peridot.dll`）
  * **恶意家族与归类**：`AgentTesla-CAD-ISO`（MalwareBazaar 与原档案归类为信息窃密木马 `AgentTesla`；静态字符串未显式包含 `AgentTesla` 明文标识与硬编码 C2 域名）
  * **SHA-256（外层 ISO 实样）**：`bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-CAD-ISO_bdb4c3dc4626_bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-CAD-ISO_bdb4c3dc462623f1.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工程机械图纸名义投递 ISO 光盘映像

* **行为序列与强迫交互**：
  1. 攻击者切入机械设备采购与零配件询价业务场景，向目标投递命名为 `AC4265_crusher_parts.dwg.iso`（破碎机零件 CAD 图纸）的映像文件。
  2. 当受害者在 Windows 桌面双击该 `.iso` 文件时，系统自动将其挂载为独立虚拟光驱盘符，其内部嵌套的文件不继承浏览器对外部下载附件附加的 Mark-of-the-Web（MotW）安全警告标记。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与映像卷标】**
> * 原档案记录交付文件名：`"AC4265_crusher_parts.dwg.iso"`（英语，“AC4265 破碎机零件图纸”）
> * ISO 主卷描述符卷标：`"AC4265 crusher parts.dwg"`

#### 阶段 2：利用双扩展名伪装诱导工程师误点击可执行体

* **行为序列与强迫交互**：
  1. 虚拟光驱打开后，根目录仅展示单个伪装成 CAD 图纸的文件 `AC4265 CRUSHER PARTS.DWG.EXE`。
  2. 由于 Windows 资源管理器默认隐藏已知文件扩展名（`.EXE`），受害者界面通常仅显示 `AC4265 CRUSHER PARTS.DWG`，误认为标准 AutoCAD 图纸文件而直接双击运行。
* **真实诱骗原话 / 界面文案**：

> **【映像根目录展示文件名（核验自 ISO 目录项）】**
> * `"AC4265 CRUSHER PARTS.DWG.EXE"`

#### 阶段 3：自包含 .NET 加载器启动与凭据窃密边界

* **行为序列与强迫交互**：
  1. 双击触发该 PE 程序后，内嵌的 `peridot.exe` / `peridot.dll` 自包含运行时结构及 `VirtualAlloc` / `VirtualAllocExNuma` 内存分配接口接管加载流程。
  2. 依据原档案与 MalwareBazaar 情报归类，该通道用于释放 `AgentTesla` 窃密载荷以收割浏览器、邮件客户端及企业工具凭据；静态分析层面，内层 PE 主要可见自包含 .NET 框架及系统 DLL 引用，未直接暴露明文 C2 地址，样本亦不包含任何网页登录框或本地 UI 界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ISO-9660 结构与内层 PE 元数据锚点（核验自实样 `bdb4c3dc...iso`，2,254,848 字节）**：

```text
Container    : ISO-9660 (前部扇区零填充，主卷描述符 CD001 位于偏移 0x8000)
Volume Label : AC4265 crusher parts.dwg
Payload Entry: AC4265 CRUSHER PARTS.DWG.EXE (LBA 30, 2,191,604 bytes, PE/MZ)
Inner SHA256 : 6772c041440cf1f4fb5e6590bfd3e5902a6080aa46e4131277f22f33ca702e32
PE Metadata  : peridot.exe / peridot.dll | .NET SocketsHttpHandler.Http3Support | JsonSerializer
```

* **静态对抗架构与防御缓解**：
  * **架构原理（初始访问 / 防御规避）**：通过 `.iso` 映像包装规避邮件网关策略与 MotW 标记传递，并利用 `.DWG.EXE` 双扩展名与全大写视觉干扰利用系统默认扩展名隐藏习惯诱导用户主动触发可执行体。
  * **防御缓解措施**：限制或审计终端直接挂载外部来源 `.iso` / `.img` 映像文件；策略层面禁止从新挂载虚拟光驱内直接启动含文档/图纸双重扩展名的未签名可执行程序，并开启文件扩展名强制显示或端点安全检查。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `AgentTesla-CAD-ISO_bdb4c3dc462623f1.iso` 映像结构解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5/](https://bazaar.abuse.ch/sample/bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5/)
  * **SHA-256**：`bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-CAD-ISO_bdb4c3dc4626_bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-CAD-ISO_bdb4c3dc462623f1.iso`
  * **本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bdb4c3dc462623f1\bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.iso`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bdb4c3dc462623f11d6dec98842a09dc06ee2440d86162e82a1f08d0fcd540f5.zip`
