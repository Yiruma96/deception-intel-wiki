# [事件] 跨平台ClickFix假验证页识别Linux并诱导终端执行Bash脚本

* **攻击类型**：ClickFix 命令诱导（跨平台 OS 指纹识别分流：仿冒政府新闻稿诱导 Windows 终端执行 `mshta` + 假人机验证诱导 Linux 桌面按下 `ALT+F2` 运行框执行 Shell 脚本）
* **活跃时间与地区**：2025年5月上旬（Hunt.io 研究人员首次捕获，BleepingComputer 于 2025年5月12日披露，AUSCERT 纳入 2025年5月16日周报） · 印度及南亚关联目标 / 全球跨平台桌面终端（Windows 与 Linux）。定量指标：Hunt.io 观测到首个同时适配 Windows 与 Linux 两大桌面系统的 ClickFix 试验性活动，归因于与巴基斯坦关联的威胁组织 `APT36`（又名 `Transparent Tribe`）；本次事件促使 ClickFix 攻击正式覆盖 Windows、macOS、Linux 全部三大主流桌面操作系统。
* **涉事软件与样本**：
  * **威胁组织与仿冒对象**：`APT36`（`Transparent Tribe`），仿冒印度国防部（India's Ministry of Defence）官方新闻稿页面。
  * **恶意域名与载荷**：载荷托管目录域名 `trade4wealth[.]in`；Linux 端落地脚本 `mapeal.sh`（当前版本拉取并后台打开同目录 JPEG 图片作为链路测试载体）；Windows 端剪贴板注入 `MSHTA` 命令及后续 `.NET` 加载器与诱饵 PDF 文件。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印度国防部新闻稿引流与操作系统指纹分流

* **行为序列与强迫交互**：
  1. **仿冒政府网站诱饵**：`APT36` 搭建高度仿冒印度国防部官方网站的恶意页面，在页面中放置声称指向“官方新闻稿”的链接诱导目标点击。
  2. **平台识别并按 OS 分流**：访客点击新闻稿链接后，后台平台立即对客户端操作系统进行画像识别，并根据系统类型将受害者分别重定向至针对 Windows 或 Linux 的专属 ClickFix 攻击流。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（BleepingComputer 转引 Hunt.io 报告）】**
> * 恶意站点仿冒印度国防部（India's Ministry of Defence）官网，宣称提供一份官方新闻稿链接诱导访客点击进入。

#### 阶段 2：双平台差异化假验证 / 权限警告与剪贴板静默注入

* **行为序列与强迫交互**：
  1. **Windows 访客分支**：页面切换至全屏提示，警告访客当前仅具有“受限的内容使用权限”（limited content usage rights）；当受害者点击页面上的 `'Continue'` 按钮时，JavaScript 脚本静默将一条恶意 `MSHTA` 命令写入系统剪贴板。
  2. **Linux 访客分支**：页面将 Linux 访客重定向至假人机验证（CAPTCHA）页面；当受害者点击 `"I'm not a robot"` 按钮时，后台脚本静默将一条用于下载并执行 Shell 脚本的命令行写入系统剪贴板。
* **真实诱骗原话 / 界面文案**：

> **【分流界面触发按钮原话（BleepingComputer 披露）】**
> * Windows 全屏受限提示页按钮：`'Continue'`（“继续”）
> * Linux 假人机验证页按钮：`"I'm not a robot"`（“我不是机器人”）
>
> **【原文转述话术】**
> * Windows 分支向访客展示全屏页面，警告其存在“受限内容使用权限”（limited content usage rights），点击 `'Continue'` 后触发剪贴板注入；Linux 分支则通过伪造 CAPTCHA 页面在点击验证按钮时向剪贴板写入 Shell 指令。

#### 阶段 3：端内强迫交互（Linux `ALT+F2` 运行框 / Windows 终端粘贴回车）

* **行为序列与强迫交互**：
  1. **Linux 桌面 `ALT+F2` 运行框强迫交互**：页面向 Linux 桌面用户展示定制化图形指引，诱导其按下桌面环境快捷键 `ALT+F2` 呼出 Linux“运行应用程序”对话框，在输入框中粘贴剪贴板内的 Shell 命令并按下 `Enter` 回车执行。
  2. **Windows 终端粘贴执行**：对应地，Windows 访客被页面指示打开 Windows 终端，粘贴剪贴板中的 `MSHTA` 命令并回车运行。
* **真实诱骗原话 / 界面文案**：

> **【Linux 端交互快捷键与按键原话（BleepingComputer 披露）】**
> * 引导用户按 `ALT+F2` 打开 Linux 运行对话框并按下 `Enter` 执行。
>
> **【原文转述话术】**
> * 页面指导 Linux 受害者使用 `ALT+F2` 快捷键打开运行对话框，将已复制的命令粘贴其中并按回车确认；Windows 受害者则被指示在 Windows 终端中粘贴并执行 `MSHTA` 指令。

#### 阶段 4：载荷落地与跨平台链条验证（`mapeal.sh` 实验性投递 vs Windows `.NET` 加载器）

* **行为序列与强迫交互**：
  1. **Linux 端 `mapeal.sh` 链路测试**：受害者按下回车后，终端命令在本地释放 `mapeal.sh` 脚本并执行；根据 Hunt.io 实测分析，该测试阶段版本的 `mapeal.sh` 从攻击者控制的 `trade4wealth[.]in` 同一目录下载一张 JPEG 图片并在后台打开，尚未附带持久化、横向移动或外联 C2 行为——研究机构评估 `APT36` 正在借此验证 Linux ClickFix 感染链的有效性，后续只需将服务器端图片替换为恶意 Shell 脚本即可直接植入远控或窃密载荷。
  2. **Windows 端多阶段加载与诱饵掩护**：`MSHTA` 命令触发后启动一个 `.NET` 编写的恶意加载器回连攻击者控制地址，同时在前端向受害者打开一份诱饵 PDF 文档，使整个流程外观与阅读国防部新闻稿的预期完全一致，掩盖后台入侵行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（Windows 端仅向受害者展示一份诱饵 PDF 文件以消除疑虑）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hackers now testing ClickFix attacks against Linux targets - BleepingComputer (via IIJ IIR Vol.69)](https://www.bleepingcomputer.com/news/security/hackers-now-testing-clickfix-attacks-against-linux-targets)
  * [AUSCERT Week in Review for 16th May 2025](https://auscert.org.au/week-in-review/auscert-week-in-review-for-16th-may-2025)
