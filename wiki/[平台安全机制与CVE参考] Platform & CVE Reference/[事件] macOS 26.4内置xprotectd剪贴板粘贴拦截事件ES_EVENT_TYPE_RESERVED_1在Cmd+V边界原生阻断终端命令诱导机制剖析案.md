# [事件] macOS 26.4内置xprotectd剪贴板粘贴拦截事件ES_EVENT_TYPE_RESERVED_1在Cmd+V边界原生阻断终端命令诱导机制剖析案

* **攻击类型**：高危权限诱导与系统原生反制 / macOS 终端命令粘贴诱导（ClickFix 窃密链）及操作系统级粘贴边界拦截机制
* **活跃时间与地区**：2026 年 3 月底—4 月（macOS 26.4 发布并由 Malwarebytes、Objective-See 及 NCSC CTO 周报披露） · 全球升级至 macOS 26.4 的 Mac 终端（原文未披露具体拦截次数或受害者统计）
* **涉事软件与样本**：针对 macOS 的 ClickFix 社会工程投递链（常用于投递 `AMOS`、`MacSync` 等窃密木马，载体为混淆 Shell 管道与 Base64 编码的 `osascript` 单行脚本）；系统原生防御与逆向核心组件为 `macOS 26.4`（`MacOSX26.4.sdk`）、系统守护进程 `xprotectd`、Endpoint Security 框架头 `ESTypes.h`（`es_event_type_t`）中新增的未公开粘贴鉴权事件 `ES_EVENT_TYPE_RESERVED_1`（事件号 `149`，重构结构体 `es_event_paste_t`）以及交互目标应用 `Terminal.app`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪造网页验证诱导复制恶意命令至剪贴板

* **行为序列与强迫交互**：
  1. 攻击者通过伪造人机验证弹窗、页面报错修复提示或假冒浏览器/AI 工具安装指南，诱导 macOS 用户点击页面内的“复制”操作。
  2. 网页脚本借用户点击将混淆后的远程下载执行命令或 Base64 编码的 `osascript` 窃密单行脚本静默写入系统剪贴板（`NSPasteboard`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意网页通过伪造人机验证、报错修复弹窗或假冒浏览器/工具安装指引，诱导用户点击“复制修复命令”并切往终端执行。

#### 阶段 2：跨应用切换终端并在 `⌘+V` 边界触发粘贴请求

* **行为序列与强迫交互**：
  1. 受害者按网页指示打开 macOS 原生 `Terminal.app`（或其他终端模拟器），将焦点置于命令行提示符。
  2. 用户按下 `⌘+V` 执行跨应用剪贴板粘贴操作，意图将来自外部浏览器的恶意脚本粘贴并回车执行，从而在无常规下载安装包落地的情况下绕过传统静态隔离提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`macOS 26.4` 内核触发 `ES_EVENT_TYPE_RESERVED_1` 同步鉴权

* **行为序列与强迫交互**：
  1. 在 `⌘+V` 粘贴动作实际落入终端缓冲区前，`macOS 26.4` 内核 Endpoint Security 子系统同步触发新增的 `149` 号未公开粘贴鉴权（AUTH）事件 `ES_EVENT_TYPE_RESERVED_1`（载荷结构经逆向还原为 `es_event_paste_t`）。
  2. 该同步 AUTH 事件直接派发至系统内置安全守护进程 `xprotectd` 进行裁决，使系统在命令进入 Shell 解释器之前即获得完整上下文观测与阻断窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`xprotectd` 实时拦截粘贴并弹出 ClickFix 风险告警

* **行为序列与强迫交互**：
  1. `xprotectd` 结合剪贴板跨应用来源上下文与待粘贴内容中的高危命令模式，对疑似 ClickFix 诱导载荷做出拒绝（Deny）裁决。
  2. 系统在粘贴边界当场阻断命令落入终端，并向用户弹出原生的 ClickFix 攻击风险警示，从而切断窃密木马（如 `AMOS` / `MacSync`）的“复制—粘贴—执行”攻击闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未公开 Endpoint Security 粘贴鉴权事件**：Objective-See 创始人 Patrick Wardle 对 `macOS 26.4`（`MacOSX26.4.sdk`）的 `xprotectd` 与 `ESTypes.h`（`es_event_type_t`）开展逆向分析，证实苹果首次以占位名 `ES_EVENT_TYPE_RESERVED_*` 引入多类未公开内核安全事件，其中 `ES_EVENT_TYPE_RESERVED_1`（编号 `149`）为同步剪贴板粘贴 AUTH 事件，对应重构结构 `es_event_paste_t`，专用于支持 `xprotectd` 在 `⌘+V` 边界实施原生 ClickFix 拦截与告警。
* **同期扩展的网络边界 ES 事件**：同一系统版本还在 Endpoint Security 中新增未公开的网络连接事件，包括出站连接前同步鉴权事件 `ES_EVENT_TYPE_RESERVED_5`（编号 `153`，支持放行/拒绝，15 秒响应超时，含目标主机名或 IP 及发起进程信息）与连接后通知事件 `ES_EVENT_TYPE_RESERVED_6`（编号 `154`，附带解析后 IP 及如 `com.apple.WebKit.Networking` 等 XPC 解析路径以还原真实发起源）。
* **私有特权门控与第三方生态边界**：尽管逆向研究验证可在实验环境中基于 `es_event_paste_t` 构造功能完整的剪贴板监测原型，但苹果将上述新增未公开 ES 事件严格限定在私有 Entitlements 之后，导致第三方安全产品在保持系统完整性保护（SIP）开启的常规部署条件下无法直接订阅 `149` 号粘贴 AUTH 钩子，仅苹果第一方组件 `xprotectd` 可直接调用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [No Paste for You! Reversing Apple's macOS 26.4 xprotectd ClickFix Protections & ES_EVENT_TYPE_RESERVED_1 (es_event_paste_t) - NCSC CTO Summary / Objective-See](https://ctoatncsc.substack.com/p/cto-at-ncsc-summary-week-ending-april-36d)
  * [MacAdmins Issue 400: Malwarebytes & Objective-See Coverage of macOS 26.4 Native ClickFix Alerts](https://www.macadmins.news/400)
