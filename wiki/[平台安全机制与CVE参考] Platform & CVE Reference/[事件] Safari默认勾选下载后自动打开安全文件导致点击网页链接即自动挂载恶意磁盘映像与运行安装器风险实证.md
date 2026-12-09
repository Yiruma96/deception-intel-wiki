# [事件] Safari默认勾选下载后自动打开安全文件导致点击网页链接即自动挂载恶意磁盘映像与运行安装器风险实证

* **攻击类型**：高危权限诱导 · 浏览器默认机制滥用（macOS Safari 自动打开“安全”下载文件引发的自动解包、磁盘映像挂载与安装器前置拉起风险）
* **活跃时间与地区**：长期存在的 macOS Safari 出厂默认风险配置（收录于 CIS MacOS Safari v2.0.0 L1 安全基线；macOS Tahoe 终端配置加固分析发布于 2026 年 6 月 2 日） · 全球 macOS Safari 终端用户
* **涉事软件与样本**：涉事组件为 Apple Safari 浏览器偏好文件 `com.apple.Safari.plist` 中的 `AutoOpenSafeDownloads` 选项（图形界面对应「下载后打开“安全”文件 / Open 'safe' files after downloading」，默认值为 `Enabled`）；涉事投递形态为网页下载的归档包、磁盘映像或安装程序等被浏览器归类为“安全”的文件；原文为安全基线与配置机制实证，未绑定单一恶意家族或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页诱饵触发文件下载

* **行为序列与强迫交互**：
  1. 攻击者在钓鱼页面、伪造更新页或恶意广告落地页中诱导使用 Safari 的 macOS 用户点击下载链接，或触发非预期的文件误下载。
  2. 所投递载荷封装为 Safari 归类为“安全”的文件格式（如归档压缩包或磁盘映像载体），以触发浏览器的自动处理策略。
* **真实诱骗原话 / 界面文案**：原文未披露具体攻击者的逐字诱骗话术（相关权威信源为 CIS Safari 安全基线与 macOS 偏好设置加固分析）。

#### 阶段 2：Safari 默认策略自动触发解包与挂载

* **行为序列与强迫交互**：
  1. 由于 Safari 出厂默认勾选「Open 'safe' files after downloading」（对应 `AutoOpenSafeDownloads` 启用状态），文件落地完成后无需用户手动前往下载目录点击确认，浏览器即自动调用系统关联机制打开该文件。
  2. 这一原本出于使用便利设计的默认行为，使误下载的潜在恶意归档或映像文件在零额外点击条件下自动完成解压、挂载或安装向导拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面诱骗话术（该环节由浏览器默认机制自动触发）。

#### 阶段 3：桌面前台直推交互与授权诱导

* **行为序列与强迫交互**：
  1. 自动展开的磁盘映像窗口或安装器向导直接推送至桌面前台，跳过了用户定位下载文件并独立判断来源合法性的缓冲阶段。
  2. 攻击者借此大幅缩短从“网页误点”到“端内安装/授权确认”的交互链路，降低用户察觉异常的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：基线加固与跨版本配置失效风险

* **行为序列与强迫交互**：
  1. CIS macOS Safari v2.0.0 L1 基线明确将该自动打开特性列为系统与通信保护风险点，要求在 Safari「偏好设置 → 通用」中取消勾选该项，或在 `com.apple.Safari.plist` 中将 `AutoOpenSafeDownloads` 显式配置为禁用。
  2. 针对 macOS Tahoe 等新系统环境的终端配置研究表明，系统偏好键名会随 macOS 迭代发生漂移或失效，沿用过时的命令行加固清单可能导致预期安全策略静默失效，需按目标版本核验生效状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Safari 偏好配置暴露面**：CIS 审计项（`CIS MacOS Safari v2.0.0 L1` 1.1）指出，`com.apple.Safari.plist` 中键名 `AutoOpenSafeDownloads` 默认为启用（`Enabled`），关闭该自动执行面需确保该键紧随 `<false/>` 布尔值。
* **macOS `defaults` 偏好表面漂移**：macOS 绝大多数系统与应用偏好以键值对形式存储在域配置中，部分选项未在系统设置图形界面暴露；随着系统代际更替，Apple 会重命名或弃用旧偏好键，未经验证的旧版加固命令可能沦为静默空操作（no-op）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CIS macOS Safari Benchmark: Disable Open 'Safe' Files After Downloading](https://www.tenable.com/audits/items/CIS_MacOS_Safari_Benchmark_v2.0.0_L1.audit:d6dc9ac5b11bbc6b922187f961d4a245)
  * [macOS Tahoe Security Hardening: Disabling AutoOpenSafeDownloads and Enforcing LSQuarantine](https://medium.com/macoclock/part-7-the-32-terminal-commands-that-shape-macos-tahoe-to-fit-your-hand-62052843ff74)
