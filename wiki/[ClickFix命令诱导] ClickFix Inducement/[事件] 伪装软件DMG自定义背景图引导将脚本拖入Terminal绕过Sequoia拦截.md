# [事件] 伪装软件DMG自定义背景图引导将脚本拖入Terminal绕过Sequoia拦截

* **攻击类型**：ClickFix 变体（macOS 恶意 DMG 安装器社会工程诱导 / 终端拖拽执行绕过 Gatekeeper）
* **活跃时间与地区**：2024 年 10 月（macOS Sequoia 发布后首次捕获 `Cosmical_setup` 变体）至 2026 年 6 月持续活跃 · 全球 macOS 用户 · 据 Huntress 引用 Objective-See 统计，2025 年新报告的 macOS 恶意软件中超过 65% 为信息窃密木马（Infostealers），其中绝大多数放弃传统持久化转而采用「挂载即诱导安装」的快速收割模式。
* **涉事软件与样本**：
  * **伪装载体**：仿冒知名桌面软件（如 Arc 浏览器、Google Chrome 安装包 `Chrome Setup`）及盗版/破解软件安装镜像（`.dmg`，如标记 `"TNT"`、`CRACKED` 或 `Cosmical_setup` 样本）
  * **恶意家族**：AMOS（Atomic macOS Stealer，含关联样本 `Cosmical_setup`）、Poseidon、Odyssey、MacSync
  * **执行载体与文件特征**：DMG 挂载卷内隐藏目录 `.background` 定制背景图；无签名可执行脚本、伪装为无害文本的 `.txt` 文件（实为恶意 Bash 脚本，调用 `osascript` 执行 AppleScript）、`.scpt` AppleScript 脚本，以及直接以 `"Drag to Terminal"`、`"Open Gatekeeper friendly"` 或故意错拼 `"Terminl"` 命名的恶意文件。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（搜索引擎投毒与破解站伪装下载）

* **行为序列与强迫交互**：
  1. **SEO 投毒与盗版资源引流**：攻击者高度依赖搜索引擎优化投毒（SEO Poisoning）劫持正常软件搜索结果（如仿冒 Arc 浏览器下载页、Chrome 安装页），或在 BT 种子网络与破解软件论坛投放带有 `"TNT"`、`"CRACKED"` 标识的「免费破解版」付费软件链接。
  2. **规避 `.pkg` 严苛签名审查**：相较于需要正式开发者签名且包含安装前后脚本与清单（Bill of Materials）的 `.pkg` 安装包，攻击者普遍选择安全审查阻力更低的 `.dmg` 磁盘镜像作为投递格式。
* **真实诱骗原话 / 界面文案**：

> **【盗版站点 / 伪装下载页话术】**
> * `"TNT"` / `"CRACKED"`（直译：“TNT 破解组” / “已破解版”——用于标识所谓免费破解安装包并合理化后续未公证提示）
>
> **【原文转述话术】**
> * 盗版/破解软件分发渠道向 macOS 用户宣称“破解版应用无法通过苹果公证”（"cracked apps can't be notarized"），以此将后续绕过系统安全拦截的操作塑造成正常安装流程。

#### 阶段 2：挂载 DMG 渲染 `.background` 图文引导或文件名指令

* **行为序列与强迫交互**：
  1. **系统机制倒逼手法升级**：自 macOS Sequoia 发布后，苹果移除了通过 `Control + 单击`（右键点击「打开」）直接覆盖 Gatekeeper 拦截的功能，用户若想运行未签名或未公证软件，必须前往「系统设置 → 隐私与安全性」逐项审阅安全信息。攻击者随即放弃传统的「右键打开」向导，演化出直接绕过 Gatekeeper 弹窗的**终端拖拽诱导**及**系统设置引导**。
  2. **双击挂载 `/Volumes` 与隐藏背景图加载**：受害者双击下载的 `.dmg` 后，macOS 将其作为虚拟磁盘（`es_mount_disposition_t::VIRTUAL`）挂载至 `/Volumes` 目录下。正常的软件安装镜像通常会展示分屏背景图引导用户将应用图标拖入 `/Applications` 快捷方式；而恶意 DMG 则利用卷内隐藏的 `.background` 目录在 Finder 窗口渲染高度逼真的品牌化背景图，内嵌分步图文箭头指引。
  3. **三类典型界面诱导变体（Huntress 归纳）**：
     * **变体一（自定义背景图绕过指引）**：隐藏 `.background` 目录内的背景图直接显示“Drag to Terminal”图文指示（或指引用户打开 System Settings 放行应用）。
     * **变体二（文件名编码指令）**：不依赖复杂背景图，直接将卷内的恶意窃密脚本或无害外观 `.txt` 文件命名为 `"Drag to Terminal"`（甚至故意错拼为 `Terminl` 以规避终端安全规则匹配），或命名为 `"Open Gatekeeper friendly"` 并列于窗口中。
     * **变体三（9to5Mac 披露的 `Cosmical_setup` 样本）**：DMG 卷内包含一个表面无害的 `.txt` 文本文件，实为恶意 Bash 脚本，并附带分步操作说明要求用户将其拖入 Terminal 窗口。
* **真实诱骗原话 / 界面文案**：

> **【DMG 窗口背景图 / 文件名诱骗文案】**
> * `"Drag to Terminal"`（直译：“拖入终端”——既出现于 `.background` 背景图引导文案中，也直接用作恶意文件自身的文件名）
> * `"Open Gatekeeper friendly"`（直译：“Gatekeeper 友好型打开方式”——用于伪装破解软件安全启动器的文件名）
> * `"cracked apps can't be notarized"`（直译：“破解应用无法获得公证”——用于解释软件未签名、诱导用户忽略安全告警的常见说辞）
>
> **【原文转述话术】**
> * 安装器界面通过定制背景图文或文件命名，指示受害者不要直接双击或右键安装，而是打开 macOS「终端（Terminal）」应用并将指定文件（或 `.txt` 文件）直接拖放进终端窗口后按下回车键（Enter）；另有变体在背景图中提供图文步骤，引导用户手动打开「系统设置」点击允许以覆盖 Gatekeeper 拦截。

#### 阶段 3：端内强迫交互（拖拽填充绝对路径并手动回车绕过 Gatekeeper）

* **行为序列与强迫交互**：
  1. **利用终端拖放自动补全特性**：受害者依照 Finder 窗口背景箭头或文件名的指示，手动启动系统自带的 `Terminal.app`，并将挂载卷内的恶意脚本或伪装 `.txt` 文件拖拽入终端窗口。
  2. **用户亲手回车完成高可信执行**：拖拽动作触发 Terminal 自动将 `/Volumes/<卷名>/<恶意文件名>` 的绝对路径填入命令行提示符；受害者随后亲手按下 `Enter`（回车键）确认执行。
  3. **彻底绕过 Gatekeeper 拦截**：由于命令是由用户在 `Terminal.app` 交互式会话中显式触发，而非通过 Finder 双击或 `.app` 捆绑包启动，因此完全绕开了 macOS Sequoia 收紧后的 Gatekeeper 签名校验与「隐私与安全性」二次确认弹窗。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装界面以分步安装向导形式引导用户：打开 Terminal、将目标文件拖入窗口并按 `"Enter"` 键完成安装或验证流程。

#### 阶段 4：无持久化「闪电窃密（Smash-and-Grab）」与 C2 外传

* **行为序列与强迫交互**：
  1. **触发 Bash / `osascript` 窃密载荷**：在 `Cosmical_setup`（AMOS 关联样本）等攻击链中，看似无害的 `.txt` 文件或 `.scpt` 脚本在终端被回车执行后，实际作为 Bash 脚本直接调用系统工具 `osascript` 运行恶意 AppleScript 命令；部分恶意 DMG 载荷则由终端直接拉起内部隐藏的未签名 Mach-O 窃密程序。
  2. **跳过持久化以减少系统痕迹**：Huntress 指出，绝大多数 macOS 窃密木马（AMOS、Poseidon、Odyssey、MacSync）完全放弃在磁盘写入 `LaunchAgents` 或 `LaunchDaemons` 持久化驻留项，采取极速「Smash-and-Grab（砸抢即走）」策略：
     * 提示或直接访问 macOS 钥匙串（Keychain）获取已保存密码；
     * 抓取各类浏览器的 Cookie、登录会话与认证令牌（Authentication Tokens）；
     * 搜索并窃取本地加密货币钱包（Crypto Wallets）数据。
  3. **极速回传结束任务**：全量敏感数据打包后立即外传至攻击者控制的 C2 服务器，整个窃密过程在用户尚未察觉软件并未真正安装前即已完成。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽载荷格式与扩展名伪装**：
  * **`.txt` 伪装可执行脚本**：`Cosmical_setup` 样本利用 `.txt` 文本后缀降低用户对可执行程序的警惕，内部实为调用 `osascript` 执行 AppleScript 窃密逻辑的 Bash 脚本。
  * **`.scpt` 脚本与拼写对抗**：部分恶意 DMG 直接放置 AppleScript（`.scpt`）或使用故意错拼的文件名（例如将 `Terminal` 拼写为 `Terminl`），试图规避基于精确字符串匹配的终端安全规则。
* **虚拟卷挂载与隐藏 `.background` 目录特征**：
  * 恶意 `.dmg` 挂载至 `/Volumes` 时在苹果 Endpoint Security API（ES）中对应 `mount` 事件且 `es_mount_disposition_t` 为 `VIRTUAL`；
  * 卷根目录普遍包含以点号开头的隐藏目录 `.background`，用于存放绑定至 Finder 窗口背景的诱导图像（可通过 macOS Apple Vision 框架 OCR 提取其中的 `"Drag to Terminal"`、系统设置引导文本等关键诱骗短语）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress: Deceptive Installers Targeting macOS Users](https://www.huntress.com/blog/deceptive-installers-macos-infostealers)
  * [9to5Mac: Hackers Directing Users to Terminal to Bypass Sequoia Gatekeeper](https://9to5mac.com/2024/10/17/security-bite-hackers-are-now-directing-users-to-terminal-to-bypass-gatekeeper-in-macos-sequoia)
