# [sample] Windows 2026-03 OrcusRAT 伪装 Bonjour 的离屏隐身 HTA 下载器实样（Window.MoveTo 负坐标与 GitHub 载荷拉取 · b4580444）

* **攻击类型**：其他用户行为诱骗（伪装系统组件应用图标、离屏隐身 HTA 窗口及可信代码托管平台下载器投递 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-03-23（MalwareBazaar 归档首次捕获） · 面向 Windows 终端用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：伪装应用名称 `Bonjour`（原始交付文件名 `1093d8a22a7de0ebe6c792af8402689b.hta`，体积 `869` 字节，声明尺寸 `10px × 10px`） · 情报归属家族 `OrcusRAT`（MalwareBazaar 标签：`OrcusRAT`） · 滥用白域名载荷地址（已去活）：`hxxps://github[.]com/om1cr0n-team/Lizardium/raw/refs/heads/main/tr[.]exe` · 样本 SHA-256：`b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc`（原始加密归档 ZIP SHA-256：`668da3191e1710bc3566bbaaf2f458548c788ecbba62818dc555196ae9d95dc4`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/OrcusRAT-Bitsadmin-HTA_b45804444118_b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/OrcusRAT-Bitsadmin-HTA_b4580444411800ce.hta`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装合法应用身份投递轻量 HTA 载体

* **行为序列与强迫交互**：
  1. 攻击者通过邮件附件或链接诱导用户触发打开 `869` 字节的 HTML 应用程序（`.hta`），在应用声明中借用 Apple 局域网服务名 `Bonjour` 作为身份掩护。
  2. 该样本不包含任何交互式弹窗或凭据输入界面，仅依赖用户打开文件后由系统 `mshta.exe` 自动解析执行。
* **真实诱骗原话 / 界面文案**：

> **【HTA 应用声明伪装元数据（提取自本地实样）】**
> * `applicationname="Bonjour"`（伪装合法局域网服务名称）

#### 阶段 2：窗口归零与负坐标离屏隐身

* **行为序列与强迫交互**：
  1. 宿主进程加载后，脚本立即在首屏绘制前将窗口宽高缩至零尺寸，并将窗体坐标移至远低于可见桌面边界的 `(-4000, -4000)` 区域，避免引起用户警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用系统后台传输工具从 GitHub 拉取远端可执行体

* **行为序列与强迫交互**：
  1. 脚本借由脚本宿主对象以隐藏窗口模式调用 Windows 原生文件传输工具 `bitsadmin.exe`，从公共代码托管站点（`github[.]com/om1cr0n-team/Lizardium`）下载远端可执行文件 `tr[.]exe` 至用户临时目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：执行二阶段载荷并关联 `OrcusRAT` 远控窃密（边界说明）

* **行为序列与强迫交互**：
  1. 下载完成后，加载器直接启动临时目录中的二阶段可执行程序并关闭自身窗口。
  2. 静态分析边界说明：本地实样仅覆盖 `869` 字节 HTA 下载器外壳，远端 `tr[.]exe` 二进制及内部远控模块未包含于本样本内，`OrcusRAT` 归属系依据 MalwareBazaar 情报标签记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐身容器与白域名下载架构原理（提取自本地实样 `b4580444...hta`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本采用无正文 UI 的极简 HTA/VBScript 包装，在应用声明中伪装 `Bonjour` 名称；启动后通过“窗口零尺寸化 + 负坐标离屏迁移”隐藏宿主界面，并依托系统原生后台传输组件在隐藏窗口模式下从高信誉托管平台拉取二阶段可执行体，从而降低网络侧域名信誉拦截率与终端侧用户察觉率。
* **防御缓解措施**：
  * 限制或禁用非必要终端上的 `.hta` 文件关联与 `mshta.exe` 执行权限；在终端行为策略中重点监控由脚本宿主或 `mshta.exe` 派生 `bitsadmin.exe` 访问代码托管域名并向临时目录写入可执行文件的异常进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc`）：[https://bazaar.abuse.ch/sample/b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc/](https://bazaar.abuse.ch/sample/b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc/)
  * 样本与归档校验：解包实样 SHA-256 `b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc`（`869` 字节）；原始加密归档 ZIP SHA-256 `668da3191e1710bc3566bbaaf2f458548c788ecbba62818dc555196ae9d95dc4`（`783` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/OrcusRAT-Bitsadmin-HTA_b45804444118_b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/OrcusRAT-Bitsadmin-HTA_b4580444411800ce.hta`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b4580444411800ce\b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc.hta`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b4580444411800cef98b30d7fb599bbf69b230ccba2077710c4048f30b6acbcc.zip`
