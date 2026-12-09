# [sample] ClickFix_SVG_ChromeAwSnap_2775c1d2（法院传票 SVG 内嵌假 Chrome「Aw, Snap!」崩溃页诱导手工执行编码 PowerShell 实样）

* **攻击类型**：ClickFix 命令诱导（SVG 附件仿冒浏览器崩溃与命令手工复制执行）
* **活跃时间与地区**：2025-11-13 首次捕获（MalwareBazaar） · 面向 Windows 桌面端邮件与浏览器用户 · 单包体积 `2,153` 字节（单行纯文本 SVG）；原档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与仿冒界面**：`Court-Order.svg`（仿冒法院传票附件，浏览器渲染为 `Google Chrome` `Aw, Snap!` 崩溃提示页）
  * **恶意家族**：`ClickFix-SVGAwSnap`（关联母事件：`[事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate.md`）
  * **外联载荷地址（已去活）**：`hxxp://31[.]57[.]147[.]77:6464/gethta`（下载保存至 `%TEMP%\update.hta` 并经 `mshta.exe` 启动）
  * **SHA-256**：`2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089`
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SVGAwSnap_2775c1d21718_2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip`；`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SVGAwSnap_2775c1d2171875e4.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：司法传票 SVG 附件投递与打开

* **行为序列与强迫交互**：
  1. 攻击者投递命名为 `Court-Order.svg` 的 `2,153` 字节纯文本矢量图附件，借助非可执行扩展名绕过常见邮件附件过滤。
  2. 受害者双击文件后，系统默认在浏览器中打开并渲染高仿崩溃界面。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文，仅通过文件名 `Court-Order.svg` 制造司法紧迫感。

#### 阶段 2：绘制高仿 Google Chrome「Aw, Snap!」崩溃画面

* **行为序列与强迫交互**：
  1. SVG 顶部以 `#4285f4` 蓝色横条仿冒 Chrome 标题栏与「Aw, Snap!」故障标识。
  2. 页面主体谎称内容使用了“高级图形功能”，当前因缺失图形驱动导致浏览器崩溃，以此向受害者施加修复压力。
* **真实诱骗原话 / 界面文案**：

> **【假 Google Chrome 崩溃界面（SVG 矢量文本）文案】**
> * `"Google Chrome"` / `"Aw, Snap!"`（英语：“Google Chrome” / “哦豁，崩溃了！”）
> * `"This webpage uses advanced graphics."` / `"To view this content, install the missing graphics driver."`（英语：“此网页使用了高级图形功能。” / “要查看此内容，请安装缺失的图形驱动程序。”）
> * `"Something went wrong"` / `"Your browser crashed due to missing graphics driver."`（英语：“出了点问题” / “由于缺少图形驱动程序，您的浏览器已崩溃。”）

#### 阶段 3：`<foreignObject>` 渲染高亮命令框诱导 Win+R 执行

* **行为序列与强迫交互**：
  1. 画面中下部给出三步操作指南，诱导受害者按下 `Windows key + R`、输入 `'cmd'` 回车并手工复制执行命令。
  2. 该样本不含任何 `<script>` 代码，而是借助 `<foreignObject>` 内嵌 `#ffff99` 亮黄色横向滚动 XHTML `<div>` 框直接展示 Base64 编码命令文本，诱使用户自行复制粘贴。
* **真实诱骗原话 / 界面文案**：

> **【三步命令行修复诱导文案】**
> * `"To fix this issue:"`（英语：“要解决此问题：”）
> * `"1. Press Windows key + R"`（英语：“1. 按 Windows 键 + R”）
> * `"2. Type 'cmd' and press Enter"`（英语：“2. 输入 ‘cmd’ 并按 Enter”）
> * `"3. Copy and paste the following command:"`（英语：“3. 复制并粘贴以下命令：”）
> * `"This will update your browser and fix the crash."`（英语：“这将更新您的浏览器并修复崩溃。”）

#### 阶段 4：编码命令拉取远端 HTA 载荷与静态边界

* **行为序列与强迫交互**：
  1. 受害者在 `cmd` 窗口粘贴回车后，PowerShell 绕过执行策略解码 UTF-16LE Base64 参数，经 `System.Net.WebClient` 从 `hxxp://31[.]57[.]147[.]77:6464/gethta` 下载文件至 `%TEMP%\update.hta` 并通过 `mshta.exe` 启动。
  2. 静态边界：本地归档仅包含 `2,153` 字节前端 SVG 诱饵，远端 `/gethta` 下发的 HTA 脚本及后续载荷未包含在当前单包实样中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无脚本纯 SVG + `<foreignObject>` 混合诱骗**：整文件零 `<script>` 标签且不调用浏览器剪贴板 API，利用 `<foreignObject>` 内嵌 XHTML 文本区域呈现可复制指令，规避脚本层剪贴板写入特征检测。
* **UTF-16LE Base64 编码掩藏载荷端点**：将裸 IP 下载地址与 `mshta.exe` 启动链封装于 `-EncodedCommand` 参数中，在矢量界面中隐藏明文网络指标。
* **防御缓解要点**：在网关与浏览器层检测含 `<foreignObject>` 及“浏览器崩溃 / `Win+R` / 编码命令”语义的 SVG 附件，并在终端侧阻断 `cmd` 拉起编码 PowerShell 下载临时 HTA 并调用 `mshta.exe` 的异常执行链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于本地 SVG 实样的静态逆向档案；关联母事件见同目录 `[事件] 假MS Word与Chrome编码错误弹窗How to fix诱粘贴命令加载DarkGate.md`）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089`）：[bazaar.abuse.ch/sample/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089/](https://bazaar.abuse.ch/sample/2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089/)
  * 本地样本总库原始归档：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClickFix-SVGAwSnap_2775c1d21718_2775c1d2171875e487766b9da1816c5920049eee782d232b3ee2494c17b56089.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClickFix-SVGAwSnap_2775c1d2171875e4.svg`
