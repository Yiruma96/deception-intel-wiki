# [sample] Windows 2026-03 FakeCaptcha 投递 PureHVNC 批处理加载器 inv.bat 实样（7a2cb732）

* **攻击类型**：ClickFix 命令诱导 · 假验证码二阶段重度混淆批处理加载器
* **活跃时间与地区**：首次捕获日期 `2026-03-31`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：Windows 批处理加载器（原始文件名 `inv.bat`，文件大小 `568,158` 字节，UTF-8 BOM 编码）；关联恶意家族 `FakeCaptcha-PureHVNC-BAT`（MalwareBazaar 情报标签归因 `PureHVNC`）；内部伪变量与混淆占位符号特征（英文生僻词未定义环境变量及 `⟀`、`⻉`、`䷥`、`⻮`、`┋` 等 Unicode 干扰符）；SHA-256 `7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e653e_7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e653e.bat`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置假验证码或发票诱饵触发加载器投递

* **行为序列与强迫交互**：
  1. 按关联事件与家族上下文，受害者在前端接触假人机校验（FakeCaptcha）或发票类诱饵后，经由引导运行指令或双击/拉起批处理加载器 `inv.bat`。
  2. 注：本单包实样为端侧批处理脚本实体，内部不包含前端网页诱导 UI 或弹窗交互文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：批处理解释器自动剥离未定义变量与 Unicode 干扰符

* **行为序列与强迫交互**：
  1. `cmd.exe` 解析执行 `inv.bat` 时，会将所有在当前环境中未定义的 `%<英文词>%` 变量占位符折叠为空字符串。
  2. 原先被大量英文生僻词占位符及非 ASCII 符号切割的指令关键字随之在内存中自动拼装还原，完成无外部解码函数的原生去混淆。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：多段编码重组与无窗口 PowerShell 宿主拉起

* **行为序列与强迫交互**：
  1. 脚本切换代码页至 UTF-8（`chcp 65001 >nul`），在变量拼装段内将十六进制编码块与字符串片段还原为二阶段脚本指令。
  2. 随后显式定位 32 位 `SysWOW64` 目录下的 `powershell.exe`，并通过 `conhost.exe --headless` 以隐藏窗口及策略绕过方式派发执行后续代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台植入 PureHVNC 隐藏桌面远控与盗刷风险

* **行为序列与强迫交互**：
  1. 按关联情报标签归因，隐藏 PowerShell 进程落地执行 `PureHVNC` 隐藏虚拟桌面远控木马。
  2. 攻击者借此在受害终端建立隐蔽交互会话，进而实施凭证窃取或金融/网银操作接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未定义环境变量逐字符切割与字典噪声**：
  * 全文共 `355` 行（体积膨胀至 `568,158` 字节，由 `16` 个不重复非空指令结构块重复填充构成），文件首部以 UTF-8 BOM 起始并在关键语句间高频嵌入随机英文生僻词未定义宏（如 `@%anticigarette%e%moons%c%skidded%h%Aranyaka%o%beegerite%` 展开对应 `@echo off`），使传统关键字正则与静态特征匹配失效。
* **多语系 Unicode 符号簇插桩混淆**：
  * 脚本在命令片段间隙反复插入数学符号 `⟀`、康熙部首 `⻉`/`⻮`、易经六十四卦符号 `䷥` 与竖虚线 `┋` 构成的固定干扰簇，结合多阶段十六进制变量拼装与 `SysWOW64` 宿主指定提升静态逆向门槛。
* **静态证据边界核验**：
  * 明文字节未出现网页 URL 或登录表单标识（因核心逻辑被重度环境变量切割及十六进制编码包裹），`PureHVNC` 家族与前端 ClickFix/mshta 投递链归属来自关联档案与 MalwareBazaar 样本标签。
* **防御判定要点**：静态预处理需先模拟 `cmd.exe` 对未定义 `%[^%]+%` 宏做折叠规范化，并对异常高比例宏插桩及生僻 Unicode 符号流直接告警；行为层应重点拦截 `cmd.exe` 经 `conhost.exe --headless` 派生隐藏 `SysWOW64` PowerShell 的异常进程链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于原档案与本地实样的单包逆向分析档案；关联事件脉络参见 `wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马.md`）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5`）：[bazaar.abuse.ch/sample/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5/](https://bazaar.abuse.ch/sample/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5/)
  * 样本总库归档（原始加密归档）：[FakeCaptcha-PureHVNC-BAT_7a2cb732e58e_7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e_7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.zip)
  * 样本总库归档（解包载荷）：[FakeCaptcha-PureHVNC-BAT_7a2cb732e58e653e.bat](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-PureHVNC-BAT_7a2cb732e58e653e.bat)
  * 调研语料本地路径：[7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a2cb732e58e653e/7a2cb732e58e653ebc09553930861bc08d76875cb8d2d1b0c87565282e74eaa5.bat)
